# 🛍️ E-Commerce Product Classification System

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange?style=for-the-badge&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Developed-success?style=for-the-badge" />
</p>

<p align="center">
  <b>An End-to-End AI-Powered E-Commerce Product Classification Solution</b>
</p>

<p align="center">
  Automatically classify e-commerce products into their respective categories using Machine Learning and Natural Language Processing.
</p>

<p align="center">
  <a href="https://github.com/arif-miah-ai/ecommerce-product-classifier">GitHub Repository</a> •
  <a href="https://www.linkedin.com/in/arif-miahai/">LinkedIn</a> •
  <a href="https://github.com/Arif-miad">Developer Profile</a>
</p>

---

## 📌 Project Overview

The **E-Commerce Product Classification System** is an end-to-end Machine Learning application designed to automatically categorize e-commerce products based on their textual descriptions.

Online marketplaces contain thousands of products, and manually categorizing them can be time-consuming, inconsistent, and difficult to scale.

This project addresses that challenge by developing an AI-powered text classification solution that analyzes product descriptions and predicts their appropriate product categories.

The application integrates a trained Machine Learning model with a FastAPI backend and an interactive Streamlit frontend.

It demonstrates the complete Machine Learning development lifecycle, from data preprocessing and model training to API development and user-facing application integration.

### 🎯 Project Objectives

- Automate e-commerce product categorization.
- Build a reusable Machine Learning prediction pipeline.
- Develop a REST API using FastAPI.
- Create an interactive frontend using Streamlit.
- Support single and batch product predictions.
- Demonstrate an end-to-end AI application architecture.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🤖 AI-Powered Classification | Predicts product categories from textual descriptions. |
| 🔍 Single Prediction | Classifies one product at a time. |
| 📦 Batch Prediction | Processes multiple product descriptions. |
| ⚡ REST API | Provides prediction functionality through FastAPI. |
| 🖥️ Interactive Dashboard | User-friendly Streamlit interface. |
| 🔗 API Integration | Connects frontend and backend services. |
| ♻️ Model Reusability | Loads saved model artifacts for inference. |
| 🧪 Testing Support | Dedicated testing directory. |

---

## 🖥️ Application Screenshots

### 1. Main Application Dashboard

![E-Commerce Product Classifier Dashboard](docs/images/screenshort-1.png)

### 2. Single Product Prediction

![Single Product Prediction](docs/images/screenshort-2.png)

### 3. Batch Product Prediction

![Batch Product Prediction](docs/images/screenshort3.png)

---

## 🏷️ Product Categories

The classification system supports four product categories.

| Category | Description |
|---|---|
| 🏠 Household | Home and household products |
| 📚 Books | Books and educational materials |
| 💻 Electronics | Electronic devices and accessories |
| 👕 Clothing & Accessories | Clothing, fashion and accessories |

---

## 📊 Dataset Information

The project uses an e-commerce product dataset containing product descriptions and category labels.

### Dataset Summary

| Information | Value |
|---|---:|
| Total Records | 50,424 |
| Input Feature | Product Text Description |
| Target Feature | Product Category |
| Number of Classes | 4 |
| Task | Multi-class Text Classification |

### Dataset Distribution

| Category | Number of Products |
|---|---:|
| Household | 19,313 |
| Books | 11,820 |
| Electronics | 10,621 |
| Clothing & Accessories | 8,670 |
| **Total** | **50,424** |

---

## 🧠 Machine Learning Workflow

The project follows a structured Machine Learning pipeline.

1. **Data Loading:** Load the original e-commerce dataset.
2. **Exploratory Data Analysis:** Analyze data distribution, missing values and duplicates.
3. **Text Preprocessing:** Clean and normalize product descriptions.
4. **Feature Engineering:** Convert textual data into numerical features.
5. **Dataset Preparation:** Prepare training and testing datasets.
6. **Model Training:** Train the selected Machine Learning classifier.
7. **Model Evaluation:** Evaluate classification performance.
8. **Model Serialization:** Save the trained model and required preprocessing components.
9. **Model Inference:** Load saved artifacts for prediction.
10. **API Development:** Expose prediction functionality through FastAPI.
11. **Frontend Development:** Build an interactive Streamlit interface.
12. **Integration:** Connect the frontend, backend and Machine Learning model.

---

## 🏗️ System Architecture

The application follows a frontend-backend-machine learning architecture.

```mermaid
flowchart TD
    A[User Input: Product Description]
    A --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[Text Preprocessing]
    D --> E[Trained ML Model]
    E --> F[Category Prediction]
    F --> G[API Response]
    G --> B
    B --> H[Display Prediction Result]
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Frontend | Collects user input and displays prediction results. |
| FastAPI Backend | Handles HTTP requests and responses. |
| Text Preprocessing | Cleans and transforms input text. |
| ML Model | Predicts the appropriate product category. |
| Model Artifacts | Stores the trained model and preprocessing components. |

---

## 🛠️ Technology Stack

### Programming Language
- Python 3.12

### Machine Learning & Data Processing
- Scikit-learn
- Pandas
- NumPy
- Natural Language Processing

### Backend Development
- FastAPI
- Uvicorn
- Pydantic

### Frontend Development
- Streamlit

### Development Tools
- Jupyter Notebook
- Visual Studio Code
- Git
- GitHub

---

## 📁 Project Structure

```text
ecommerce-product-classifier/
│
├── api/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── src/
│   ├── data_loader.py
│   ├── analyze_data.py
│   ├── preprocessing.py
│   ├── prepare_data.py
│   ├── verify_data.py
│   ├── train.py
│   ├── predict.py
│   └── evaluate.py
│
├── tests/
│
├── dataset/
│
├── notebooks/
│   └── ecommerce_classification.ipynb
│
├── models/
│
├── docs/
│   └── images/
│       ├── screenshort-1.png
│       ├── screenshort-2.png
│       └── screenshort3.png
│
├── README.md
├── requirements.txt
├── Docker
