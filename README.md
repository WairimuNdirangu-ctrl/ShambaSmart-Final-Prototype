# ShambaSmart 🌱
## AI-Powered Potato Disease Diagnosis and Advisory System for Kenyan Farmers

ShambaSmart is an AI-powered prototype designed to support smallholder potato farmers in Kenya through preliminary crop-health identification and accessible agricultural guidance. It combines image classification with a bilingual conversational assistant to help farmers understand potential potato crop-health problems and identify appropriate next steps.

**Project:** ShambaSmart – Final Prototype  
**Programme:** AI Research Foundations for Higher Education  
**Team:** ShambaSmart  
**Primary users:** Smallholder potato farmers in Kenya  
**Languages:** English and Kiswahili

---

## 1. The Problem

Smallholder potato farmers often experience difficulties identifying crop diseases and accessing timely, reliable agricultural advice. Symptoms associated with diseases, pests, nutrient deficiencies and environmental stress can be difficult to distinguish.

Misdiagnosis can result in delayed intervention, unnecessary expenditure on agricultural inputs and potential crop losses.

ShambaSmart explores how artificial intelligence can help address these challenges by combining image-based crop-health classification with conversational agricultural guidance.

## 2. Project Objectives

The prototype aims to:

- Identify selected potato crop-health conditions from uploaded leaf images.
- Provide accessible agricultural information through a conversational assistant.
- Support English and Kiswahili interactions.
- Communicate uncertainty and encourage responsible agricultural decision-making.
- Direct farmers towards agricultural professionals and appropriate support when necessary.

## 3. System Architecture

ShambaSmart consists of two main AI components.

### A. Potato Image Classification

The image-classification component uses a PyTorch EfficientNet-B0 model developed through transfer learning.

It classifies potato leaf images into three categories:

| Class | Description |
|---|---|
| Early Blight | Potato leaves showing early blight symptoms |
| Late Blight | Potato leaves showing late blight symptoms |
| Healthy | Potato leaves classified as healthy |

The model was trained and evaluated using the PlantVillage potato leaf image dataset.

### B. Conversational Agricultural Assistant

The conversational assistant uses a TF-IDF-based information retrieval approach to identify relevant reviewed responses to farmers' questions.

Its knowledge base contains 450 reviewed records, covering:

- Early blight guidance.
- Late blight guidance.
- Healthy leaf queries.
- Low-confidence predictions.
- Pest and out-of-scope questions.
- Agricultural safety and referral guidance.

The chatbot supports English and Kiswahili, including bilingual content.

It is designed to provide practical, understandable responses while avoiding unsupported pesticide prescriptions and referring farmers to agricultural professionals when appropriate.

## 4. Model Evaluation

The final image-classification model was evaluated using an unseen test set of 216 images.

**Overall test accuracy: 98.15%**

| Metric | Result |
|---|---:|
| Test loss | 0.0436 |
| Test accuracy | 98.15% |
| Early Blight precision | 1.00 |
| Early Blight recall | 0.98 |
| Late Blight precision | 0.96 |
| Late Blight recall | 1.00 |
| Healthy precision | 1.00 |
| Healthy recall | 0.88 |

### Confusion Matrix

| Actual / Predicted | Early Blight | Late Blight | Healthy |
|---|---:|---:|---:|
| Early Blight | 98 | 2 | 0 |
| Late Blight | 0 | 100 | 0 |
| Healthy | 0 | 2 | 14 |

The results demonstrate strong classification performance on the selected test dataset. However, the smaller number of healthy samples means that further evaluation using more diverse field images is necessary.

The evaluation results are available in the repository.

## 5. Prototype Features

- Potato leaf image upload and classification.
- Prediction confidence display.
- Conversational agricultural assistance.
- English and Kiswahili support.
- Reviewed agricultural advisory responses.
- Low-confidence and out-of-scope handling.
- Agricultural safety guidance and professional referrals.

## 6. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Deep learning framework | PyTorch |
| Image classification | EfficientNet-B0 |
| Conversational retrieval | TF-IDF |
| Machine learning utilities | Scikit-learn |
| Application interface | Gradio |
| Model deployment | Hugging Face Spaces |
| Development environment | Kaggle Notebooks |

## 7. Repository Structure

```text
ShambaSmart-Final-Prototype/
│
├── README.md
├── app.py
├── __notebook_source__ (1).ipynb
├── shambasmart_model (1).pth
├── chatbot_bundle.joblib
├── shambasmart_final_evaluation.csv
└── shambasmart_confusion_matrix (1).csv
```

Additional project documentation, including the proposal, data card, model card and class mapping, should be maintained alongside the implementation.

## 8. Access the Prototype

**Live application:** [ShambaSmart on Hugging Face Spaces](https://huggingface.co/spaces/WairimuNdirangu/shambasmart-potato-assistant)

**Source code and project files:** [GitHub – ShambaSmart Final Prototype](https://github.com/WairimuNdirangu-ctrl/ShambaSmart-Final-Prototype)

## 9. Responsible AI, Safety and Limitations

ShambaSmart is an experimental decision-support prototype, not a replacement for agricultural extension officers or qualified crop-health professionals.

Important limitations include:

- The image classifier currently recognises only three potato leaf categories.
- Training and testing on PlantVillage images do not guarantee equivalent performance under real Kenyan field conditions.
- The chatbot retrieves information from a reviewed knowledge base and does not independently verify every agricultural claim.
- Similar symptoms, poor-quality images and unfamiliar crop conditions may lead to incorrect predictions.
- The system does not guarantee diagnoses or independently prescribe pesticide treatments.

The prototype emphasises transparency, uncertainty communication, reviewed guidance, agricultural safety and professional referrals.

Further validation with Kenyan potato farmers and agricultural experts is necessary before wider deployment.

## 10. Future Improvements

Potential areas for further development include:

- Testing with potato leaf images collected under actual Kenyan farming conditions.
- Expanding the dataset to include additional diseases, pests and nutrient deficiencies.
- Improving performance on underrepresented classes.
- Expanding Kiswahili support and exploring additional local languages.
- Conducting structured usability testing with farmers and agricultural extension officers.
- Improving accessibility for users with limited connectivity and digital literacy.

## 11. Acknowledgements

This project was developed as part of the AI Research Foundations for Higher Education programme, with the aim of applying artificial intelligence to a practical agricultural challenge affecting smallholder farmers in Kenya.

---

**ShambaSmart – Supporting informed potato crop-health decisions through accessible AI.** 🌱
