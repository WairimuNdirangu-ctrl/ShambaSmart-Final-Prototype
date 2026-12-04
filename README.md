# ShambaSmart: AI-Powered Potato Disease Detection and Agricultural Advisory Assistant

## Project Overview

ShambaSmart is an AI-powered agricultural support prototype designed to help smallholder potato farmers in Kenya identify common potato leaf diseases and access practical agricultural advice.

The project combines image classification and a conversational advisory assistant to provide accessible, technology-supported agricultural guidance.

It focuses on improving access to preliminary disease identification, practical crop management information, and appropriate referrals to agricultural experts.

## Problem Statement

Potato production is an important source of food and income for many smallholder farmers in Kenya. However, identifying crop diseases at an early stage can be challenging, particularly where access to agricultural extension services and reliable diagnostic information is limited.

ShambaSmart explores how artificial intelligence can support farmers through image-based disease classification and conversational agricultural guidance.

## Project Objectives

1. Develop an image classification model for identifying common potato leaf conditions.
2. Build a conversational assistant that provides practical agricultural information.
3. Support English and Kiswahili interactions.
4. Promote responsible AI use through safety controls and referrals to agricultural experts.
5. Demonstrate an accessible AI-powered agricultural support prototype.

## System Architecture

ShambaSmart consists of two main components:

### 1. Image Classification

The image classification component uses EfficientNet-B0, implemented with PyTorch, to classify potato leaf images into three categories:

- Early Blight
- Late Blight
- Healthy

**Model configuration:**
- Architecture: EfficientNet-B0
- Framework: PyTorch
- Input image size: 224 × 224 pixels
- Number of classes: 3
- Test accuracy: 98.15%
- Test samples: 216

### 2. Conversational Agricultural Assistant

The conversational assistant uses a TF-IDF-based retrieval approach to identify relevant responses from a reviewed agricultural question-and-answer dataset.

It supports:
- English
- Kiswahili
- Bilingual queries

The knowledge base contains 450 reviewed records.

The assistant provides practical crop management guidance, handles low-confidence and out-of-scope questions, and incorporates safety-oriented responses and referrals to agricultural experts.

## Model Evaluation

The image classification model achieved 98.15% accuracy on its held-out test dataset.

| Class | Precision | Recall | Support |
|---|---:|---:|---:|
| Early Blight | 1.00 | 0.98 | 100 |
| Late Blight | 0.96 | 1.00 | 100 |
| Healthy | 1.00 | 0.88 | 16 |

The model achieved a test loss of 0.0436.

These results demonstrate strong performance on the evaluated dataset. However, performance on real-world photographs taken in Kenyan farms requires further independent validation.

## Technology Stack

- Python
- PyTorch
- EfficientNet-B0
- Scikit-learn
- TF-IDF
- Gradio
- Pandas
- NumPy
- Hugging Face Spaces
- Kaggle Notebooks

## Prototype Deployment

The ShambaSmart prototype is deployed through Hugging Face Spaces.

**Live application:** https://huggingface.co/spaces/WairimuNdirangu/shambasmart-potato-assistant

## Repository Contents

- `app.py` – Main application code.
- `shambasmart_model (1).pth` – Trained image classification model.
- `chatbot_bundle.joblib` – Conversational assistant components.
- `__notebook_source__ (1).ipynb` – Notebook source.
- `shambasmart_final_evaluation.csv` – Model evaluation results.
- `shambasmart_confusion_matrix (1).csv` – Confusion matrix data.

Additional documentation, including the data card and model card, will be provided in this repository.

## Responsible AI and Limitations

ShambaSmart is an agricultural decision-support prototype, not a replacement for professional agricultural diagnosis.

The image classifier has been evaluated on a held-out dataset, and its performance in different field conditions, lighting environments, potato varieties and disease stages requires further validation.

The conversational assistant is designed to provide general agricultural guidance. Farmers should consult qualified agricultural extension officers or appropriate experts before making consequential crop-management decisions.

The prototype avoids providing unsupported chemical dosage recommendations and encourages expert consultation where necessary.

## Intended Impact

ShambaSmart aims to demonstrate how accessible AI technologies can contribute to agricultural knowledge access, early disease awareness and informed decision-making among smallholder potato farmers in Kenya.

## Project Information

**Project:** ShambaSmart  
**Domain:** Artificial Intelligence and Agriculture  
**Target context:** Smallholder potato farming in Kenya  
**Application:** Potato disease detection and agricultural advisory  
**Status:** Research and prototype implementation
