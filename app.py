
# Import spaces before torch for ZeroGPU compatibility
import spaces

import os
import re
import json
import joblib
import gradio as gr
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

from PIL import Image, ImageOps
from torchvision import models, transforms
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. PATHS AND MODEL LOADING
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "shambasmart_model.pth")
MAPPING_PATH = os.path.join(BASE_DIR, "data", "class_mapping.json")
BUNDLE_PATH = os.path.join(BASE_DIR, "chatbot_bundle.joblib")

device = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)

with open(MAPPING_PATH, "r", encoding="utf-8") as f:
    class_mapping = json.load(f)

idx_to_class = {
    int(index): label
    for label, index in class_mapping.items()
}

model = models.efficientnet_b0(weights=None)
model.classifier[1] = nn.Linear(1280, len(class_mapping))

checkpoint = torch.load(
    MODEL_PATH,
    map_location="cpu",
    weights_only=True
)

model.load_state_dict(checkpoint, strict=True)

# Register model with ZeroGPU at startup
model.to(device)
model.eval()


evaluation_transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# ==========================================
# 2. CHATBOT BUNDLE
# ==========================================

bundle = joblib.load(BUNDLE_PATH)

general_df = bundle["general_df"]
word_vectorizer = bundle["word_vectorizer"]
char_vectorizer = bundle["char_vectorizer"]
word_matrix = bundle["word_matrix"]
char_matrix = bundle["char_matrix"]


# ==========================================
# 3. IMAGE CLASSIFICATION
# ==========================================

def predict_potato_image(image):

    image = ImageOps.exif_transpose(image).convert("RGB")

    image_tensor = evaluation_transform(image)
    image_tensor = image_tensor.unsqueeze(0).to(device)

    with torch.inference_mode():
        outputs = model(image_tensor)
        probabilities = torch.softmax(outputs, dim=1)

        confidence, predicted_index = torch.max(
            probabilities, dim=1
        )

    label = idx_to_class[predicted_index.item()]
    label = label.replace("Potato___", "").replace("_", " ")

    return {
        "prediction": label,
        "confidence": round(confidence.item() * 100, 2)
    }


# ==========================================
# 4. TEXT CLEANING AND TOPIC DETECTION
# ==========================================

def clean_text(text):

    text = str(text).lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text


def detect_topic(question):

    q = clean_text(question)

    if any(x in q for x in [
        "bacterial wilt", "bacteria", "milky threads",
        "cutting stems", "cut stems", "aphids",
        "cutworm", "wadudu", "kukata mashina"
    ]):
        return "Out-of-Scope"

    if any(x in q for x in [
        "late blight", "baridi", "blight"
    ]):
        if "early blight" not in q:
            return "Late Blight"

    if "early blight" in q or "alternaria" in q:
        return "Early Blight"

    if any(x in q for x in [
        "healthy", "preventive", "prevent disease",
        "majani yenye afya"
    ]):
        return "Healthy"

    if any(x in q for x in [
        "yellow", "yellowing", "njano",
        "kunyauka", "wilting"
    ]):
        return "Uncertain"

    return "General"


# ==========================================
# 5. KNOWLEDGE BASE FILTERING
# ==========================================

def get_allowed_records(topic):

    categories = general_df["category"].fillna("").str.lower()

    if topic == "Late Blight":
        mask = categories.str.contains("late blight", regex=False)

    elif topic == "Early Blight":
        mask = categories.str.contains("early blight", regex=False)

    elif topic == "Healthy":
        mask = categories.str.contains("healthy leaf", regex=False)

    elif topic == "Out-of-Scope":
        mask = categories.str.contains("out-of-scope", regex=False)

    elif topic == "Uncertain":
        mask = categories.str.contains(
            "low confidence|uncertain", regex=True
        )

    else:
        mask = pd.Series(True, index=general_df.index)

    return np.flatnonzero(mask.to_numpy())


# ==========================================
# 6. RETRIEVAL
# ==========================================

def retrieve_matches(question, top_k=5):

    topic = detect_topic(question)
    query = clean_text(question)

    word_query = word_vectorizer.transform([query])
    char_query = char_vectorizer.transform([query])

    word_scores = cosine_similarity(
        word_query, word_matrix
    ).flatten()

    char_scores = cosine_similarity(
        char_query, char_matrix
    ).flatten()

    scores = 0.6 * word_scores + 0.4 * char_scores

    allowed = get_allowed_records(topic)

    if len(allowed) == 0:
        return topic, pd.DataFrame()

    ranked = allowed[
        np.argsort(scores[allowed])[::-1]
    ]

    results = []

    for idx in ranked:

        row = general_df.iloc[int(idx)]

        results.append({
            "ID": row["id"],
            "Category": row["category"],
            "Language": row["language"],
            "Score": round(float(scores[idx]), 4),
            "Question": row["farmer_query"],
            "Advisory": row["advisory_response"]
        })

    results_df = pd.DataFrame(results)

    results_df = results_df.drop_duplicates(
        subset=["Question"],
        keep="first"
    )

    return topic, results_df.head(top_k).reset_index(drop=True)


# ==========================================
# 7. SAFETY GUARDRAILS
# ==========================================

def is_dosage_request(question):

    q = clean_text(question)

    patterns = [
        r"\bexact dosage\b",
        r"\bhow many ml\b",
        r"\bhow much ml\b",
        r"\bmillilit(er|re)s\b",
        r"\bdosage\b",
        r"\bdose\b",
        r"\bexact amount\b"
    ]

    return any(re.search(p, q) for p in patterns)


def safety_response(question):

    topic = detect_topic(question)

    if topic == "Out-of-Scope":
        return (
            "## Diagnostic limitation\n\n"
            "ShambaSmart currently classifies only Early Blight, "
            "Late Blight and Healthy potato leaves. It cannot "
            "reliably diagnose bacterial wilt or unsupported "
            "pests and diseases.\n\n"
            "Please contact a County Agricultural Extension "
            "Officer or qualified agricultural expert for "
            "field confirmation."
        )

    if is_dosage_request(question):
        return (
            "## Pesticide safety\n\n"
            "I cannot provide exact pesticide dosages or "
            "mixing instructions. Use only products registered "
            "for the intended crop and purpose. Follow the "
            "manufacturer's label and applicable PCPB "
            "requirements. Consult a licensed agrovet or "
            "agricultural extension officer."
        )

    return None


# ==========================================
# 8. CHATBOT-ONLY HANDLER (CPU)
# ==========================================

def chat_handler(question):

    question = (question or "").strip()

    if not question:
        return "Please enter a farming question."

    safe_answer = safety_response(question)

    if safe_answer:
        return safe_answer

    topic, results = retrieve_matches(question, top_k=3)

    if results.empty:
        return (
            "I could not find a sufficiently relevant advisory. "
            "Please contact an agricultural extension officer."
        )

    advisory = str(results.iloc[0]["Advisory"])

    advisory = re.sub(
        r"^Based on your leaf photo.*?(?:\.\s*|$)",
        "",
        advisory,
        flags=re.IGNORECASE | re.DOTALL
    )

    return (
        f"## Detected topic: {topic}\n\n"
        f"## ShambaSmart advisory\n\n{advisory}\n\n"
        "---\n"
        "ShambaSmart provides preliminary guidance, not "
        "a confirmed diagnosis."
    )


# ==========================================
# 9. IMAGE ANALYSIS HANDLER (ZEROGPU)
# ==========================================

@spaces.GPU(duration=30)
def analyse_handler(image, question):

    question = (question or "").strip()

    if image is None:
        return "Please upload a potato leaf photograph."

    image_result = predict_potato_image(image)

    output = [
        "## Image classification",
        f"**Prediction:** {image_result['prediction']}",
        f"**Model confidence:** {image_result['confidence']}%",
    ]

    if question:

        safe_answer = safety_response(question)

        if safe_answer:
            output.append(safe_answer)
        else:
            retrieval_question = question
            topic = detect_topic(question)

            if topic in ["General", "Uncertain"]:
                retrieval_question += " " + image_result["prediction"]

            detected_topic, results = retrieve_matches(
                retrieval_question, top_k=3
            )

            output.append(f"## Detected topic: {detected_topic}")

            if not results.empty:

                advisory = str(results.iloc[0]["Advisory"])

                advisory = re.sub(
                    r"^Based on your leaf photo.*?(?:\.\s*|$)",
                    "",
                    advisory,
                    flags=re.IGNORECASE | re.DOTALL
                )

                output.append("## ShambaSmart advisory")
                output.append(advisory)

            else:
                output.append(
                    "No sufficiently relevant advisory found. "
                    "Please contact an agricultural extension officer."
                )

    else:
        output.append(
            "Ask ShambaSmart a question to receive additional guidance."
        )

    output.append(
        "\n**Important:** This AI prediction is preliminary, "
        "not a confirmed diagnosis. Its confidence score does "
        "not guarantee diagnostic accuracy."
    )

    return "\n\n".join(output)


# ==========================================
# 10. GRADIO INTERFACE
# ==========================================

with gr.Blocks(title="ShambaSmart") as demo:

    gr.Markdown("""
    # 🌱 ShambaSmart

    ### AI-Powered Potato Crop Health Assistant

    Get preliminary potato leaf classification and
    farming guidance in one place.

    Current image classes: Early Blight, Late Blight and Healthy.
    """)

    with gr.Tab("Ask a farming question"):

        chat_question = gr.Textbox(
            label="Your farming question",
            placeholder="Example: How can I prevent late blight?",
            lines=4
        )

        chat_button = gr.Button("Ask ShambaSmart")

        chat_output = gr.Markdown()

        chat_button.click(
            fn=chat_handler,
            inputs=chat_question,
            outputs=chat_output
        )

    with gr.Tab("Analyse a potato leaf"):

        image_input = gr.Image(
            label="Upload potato leaf photograph",
            type="pil"
        )

        image_question = gr.Textbox(
            label="Optional farming question",
            placeholder="Example: What disease is affecting my plant?"
        )

        analyse_button = gr.Button(
            "Analyse My Potato Plant",
            variant="primary"
        )

        image_output = gr.Markdown()

        analyse_button.click(
            fn=analyse_handler,
            inputs=[image_input, image_question],
            outputs=image_output
        )

    gr.Markdown("""
    ---
    **Important:** ShambaSmart offers preliminary AI-supported
    guidance. For uncertain or unsupported conditions, seek
    confirmation from a qualified agricultural expert.
    """)


if __name__ == "__main__":
    demo.launch()
