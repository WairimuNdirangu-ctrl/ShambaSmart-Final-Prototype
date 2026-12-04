# ShambaSmart Model Card

## 1. Model Overview

**Model name:** ShambaSmart Potato Leaf Classifier  
**Architecture:** EfficientNet-B0  
**Framework:** PyTorch  
**Task:** Image classification  
**Domain:** Agriculture and plant disease identification  
**Intended users:** Smallholder potato farmers and agricultural support stakeholders in Kenya.

The model forms the image-classification component of ShambaSmart, an AI-powered potato disease diagnosis and agricultural advisory prototype.

It analyses uploaded potato leaf images and predicts one of three classes: Early Blight, Late Blight or Healthy.

## 2. Intended Purpose

The model is designed to provide preliminary identification of selected potato leaf conditions.

Its predictions are intended to support crop-health awareness and inform subsequent interaction with the ShambaSmart conversational assistant.

The model is not intended to replace professional agricultural diagnosis.

## 3. Model Architecture

The image classifier uses EfficientNet-B0, implemented using PyTorch.

EfficientNet-B0 is used as the image feature extraction and classification architecture.

### Technical configuration

| Parameter | Configuration |
|---|---|
| Architecture | EfficientNet-B0 |
| Framework | PyTorch |
| Input channels | 3 (RGB) |
| Input dimensions | 224 × 224 |
| Output classes | 3 |
| Task | Multiclass classification |
| Model artifact | shambasmart_model.pth |

## 4. Classification Labels

The model predicts the following classes:

| Numerical label | Class |
|---|---|
| 0 | Potato Early Blight |
| 1 | Potato Late Blight |
| 2 | Potato Healthy |

## 5. Dataset

The image classifier uses the PlantVillage potato leaf image dataset.

The selected categories correspond to:

- Potato Early Blight
- Potato Late Blight
- Potato Healthy

The dataset is used for model development and evaluation.

The model was evaluated using a held-out test dataset containing 216 images.

## 6. Model Performance

### Overall evaluation

| Metric | Result |
|---|---:|
| Test accuracy | 98.15% |
| Test loss | 0.0436 |
| Test samples | 216 |

### Classification report

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| Early Blight | 1.00 | 0.98 | 0.99 | 100 |
| Late Blight | 0.96 | 1.00 | 0.98 | 100 |
| Healthy | 1.00 | 0.88 | 0.93 | 16 |

### Confusion matrix

Rows represent actual classes and columns represent predicted classes.

| Actual / Predicted | Early Blight | Late Blight | Healthy |
|---|---:|---:|---:|
| Early Blight | 98 | 2 | 0 |
| Late Blight | 0 | 100 | 0 |
| Healthy | 0 | 2 | 14 |

### Interpretation

The model correctly classified:

- 98 out of 100 Early Blight images.
- 100 out of 100 Late Blight images.
- 14 out of 16 Healthy images.

Two Early Blight images were misclassified as Late Blight, while two Healthy images were misclassified as Late Blight.

The results indicate strong performance on the held-out evaluation dataset.

However, the Healthy category has fewer test examples than the disease categories. Its recall should therefore be interpreted with this limitation in mind.

## 7. Evaluation Methodology

The model was assessed using a held-out test dataset.

The evaluation considered:

- Accuracy: overall proportion of correct predictions.
- Precision: proportion of positive predictions that were correct.
- Recall: proportion of actual class examples correctly identified.
- F1-score: balance between precision and recall.
- Confusion matrix: distribution of correct and incorrect predictions.
- Test loss: model prediction loss on the test dataset.

These metrics provide complementary information about classification performance.

## 8. Strengths

1. High overall test accuracy on the evaluated dataset.
2. Strong identification performance for Early Blight and Late Blight.
3. Clear classification into three selected categories.
4. Integration into a conversational agricultural advisory prototype.
5. EfficientNet-B0 provides a practical architecture for image classification.

## 9. Limitations and Risks

The model has several important limitations:

- It only recognises three classes.
- It cannot independently identify bacterial wilt, aphids, cutworms, nutrient deficiencies or other untrained conditions.
- PlantVillage images may differ substantially from photographs taken in real Kenyan farms.
- Similar-looking symptoms may lead to incorrect predictions.
- The test dataset contains relatively few Healthy examples.
- Performance under varying lighting, backgrounds, camera quality and field conditions requires further testing.

The reported 98.15% accuracy should not be interpreted as guaranteed real-world diagnostic accuracy.

## 10. Responsible Use

ShambaSmart is intended to provide preliminary crop-health information.

Users should be informed that predictions are not confirmed diagnoses.

The system should communicate uncertainty and encourage farmers to consult agricultural extension officers or qualified agricultural professionals where symptoms are unclear or serious.

The model should not independently prescribe pesticide products or application dosages.

## 11. Future Improvements

Future development will focus on:

1. Collecting more potato leaf images from Kenyan farms.
2. Increasing the representation of healthy and under-represented classes.
3. Expanding classification to additional potato diseases and pest-related conditions.
4. Conducting external validation under real farming conditions.
5. Improving uncertainty handling.
6. Obtaining feedback from agricultural experts and farmers.
7. Monitoring model performance across different environments.

## 12. Model Artifact

**Model file:** `shambasmart_model.pth`

**Framework:** PyTorch

The trained model weights are included in the ShambaSmart GitHub repository.

## 13. Project Information

**Project:** ShambaSmart  
**Application:** AI-Powered Potato Disease Diagnosis and Advisory System for Kenyan Farmers  
**Model:** EfficientNet-B0  
**Classification categories:** Early Blight, Late Blight and Healthy  
**Overall test accuracy:** 98.15%  
**Test dataset size:** 216 images  
**Project status:** Research and prototype implementation
