# ShambaSmart Data Card

## 1. Project Overview

ShambaSmart is an AI-powered potato disease diagnosis and agricultural advisory prototype designed for smallholder farmers in Kenya.

The project combines image classification and a conversational assistant to provide preliminary crop-health identification and accessible agricultural guidance.

## 2. Data Modalities

The system uses two main forms of data:

- Image data for potato leaf classification.
- Text data for conversational agricultural question-answering and advisory retrieval.

## 3. Image Dataset

### Source

The image classification component uses the PlantVillage potato leaf image dataset.

### Classification categories

The final model recognises three categories:

1. Potato Early Blight
2. Potato Late Blight
3. Potato Healthy

### Data processing

The images are prepared for EfficientNet-B0 classification using:

- Image resizing to 224 × 224 pixels.
- Tensor conversion.
- Model-appropriate image preprocessing.
- Label encoding into three numerical classes.

### Intended use

The image dataset is used to train and evaluate a model for preliminary identification of selected potato leaf conditions.

### Limitations

PlantVillage images do not fully represent the variety of conditions encountered in Kenyan farms. Differences in lighting, backgrounds, camera quality, potato varieties and disease severity may affect model performance.

The dataset does not establish that the model can identify every potato disease, pest or nutrient deficiency.

## 4. Conversational Dataset

### Dataset description

The conversational component uses a reviewed dataset containing 450 question-and-answer records.

The records support agricultural question-answering, disease-related guidance, uncertainty handling and safety-oriented responses.

### Language distribution

| Language | Records |
|---|---:|
| English | 211 |
| Kiswahili | 190 |
| Bilingual | 49 |
| **Total** | **450** |

### Content categories

The dataset includes:

- Early blight guidance.
- Late blight guidance.
- Healthy leaf questions.
- Low-confidence responses.
- Out-of-scope questions, including bacterial wilt and pest-related queries.
- Safety-related responses and referrals.

### Processing

The chatbot uses a TF-IDF-based retrieval approach to identify relevant reviewed responses.

The knowledge base is used to provide practical guidance rather than independently establish a confirmed agricultural diagnosis.

## 5. Data Selection and Preparation

The project uses existing image data and a reviewed conversational question-and-answer dataset.

Data preparation includes image resizing, numerical label encoding, text processing and the organisation of conversational records into relevant categories.

The image classifier is evaluated using a held-out test set.

## 6. Intended Users

The intended users are smallholder potato farmers in Kenya, particularly those who experience difficulties accessing timely crop-health information and agricultural extension services.

Other stakeholders include agricultural extension officers, agrovet suppliers, agricultural researchers and AI developers.

## 7. Representation and Bias Considerations

The image dataset may under-represent:

- Kenyan field conditions.
- Different potato varieties.
- Early-stage disease symptoms.
- Images captured using different mobile phone cameras.
- Variations in lighting and environmental conditions.

The conversational dataset may not fully represent the language preferences, agricultural knowledge and experiences of all Kenyan farming communities.

English and Kiswahili are supported in the reviewed records, with potential future support for additional local languages.

## 8. Privacy and Consent

The project uses existing image data and a reviewed conversational dataset.

The project proposal records that data licensing and consent were confirmed. However, individual dataset licence details should be documented alongside the relevant dataset source before redistribution.

The system should avoid collecting unnecessary personal information from farmers.

## 9. Ethical and Responsible Use

ShambaSmart is a preliminary agricultural decision-support tool.

It should not replace professional agricultural diagnosis or independently prescribe pesticides.

The chatbot incorporates safety responses and referrals to appropriate agricultural professionals where necessary.

Farmers should be encouraged to consult agricultural extension officers when symptoms are uncertain or potentially serious.

## 10. Known Limitations

1. Image classification is restricted to three categories.
2. Performance on real-world Kenyan farm images requires further validation.
3. The chatbot's responses depend on the coverage and quality of its reviewed knowledge base.
4. Some diseases and pest-related conditions fall outside the image classifier's scope.
5. The system should not be treated as a substitute for expert agricultural advice.

## 11. Future Improvements

- Collect and annotate potato leaf images from Kenyan farms.
- Expand coverage to additional potato diseases and pests.
- Increase representation of local agricultural languages.
- Obtain additional agricultural expert review.
- Conduct farmer usability testing.
- Evaluate performance under real-world field conditions.

## 12. Project Information

**Project:** ShambaSmart  
**Domain:** Artificial Intelligence and Agriculture  
**Country context:** Kenya  
**Image model:** EfficientNet-B0  
**Conversational approach:** TF-IDF retrieval  
**Primary purpose:** Preliminary potato crop-health identification and agricultural advisory support
