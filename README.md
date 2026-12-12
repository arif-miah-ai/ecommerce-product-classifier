# 🛍️ E-Commerce Product Classification System

<p align="center">

  <img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange?style=for-the-badge&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/Frontend-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />

</p>

<p align="center">
  <b>An End-to-End AI-Powered E-Commerce Product Classification Solution</b>
</p>

<p align="center">
  Automatically classify e-commerce products into their respective categories using Machine Learning, NLP, FastAPI, and Streamlit.
</p>

---

## 📌 Project Overview

The **E-Commerce Product Classification System** is an end-to-end Machine Learning application designed to automatically categorize e-commerce products based on their textual descriptions.

Online marketplaces contain thousands of products, and manually categorizing them can be time-consuming, inconsistent, and difficult to scale.

This project addresses that challenge by developing an AI-powered classification pipeline that analyzes product descriptions and predicts their appropriate product categories.

The solution includes a complete workflow:

- Dataset loading and exploration
- Text preprocessing and feature engineering
- Machine Learning model training
- Model evaluation
- Model serialization and loading
- REST API development using FastAPI
- Interactive frontend development using Streamlit
- Single-product and batch-product prediction

The application is designed to demonstrate how a Machine Learning model can be transformed into a practical, usable software solution.

## 🎯 Key Features

- 🤖 **AI-Powered Classification:** Automatically predicts product categories from text descriptions.
- 🔍 **Single Product Prediction:** Classifies individual products instantly.
- 📦 **Batch Prediction:** Classifies multiple products in a single request.
- ⚡ **REST API:** Provides prediction services through FastAPI.
- 🖥️ **Interactive Dashboard:** User-friendly interface built with Streamlit.
- 🔗 **Frontend-Backend Integration:** Connects the Streamlit application with the FastAPI backend.
- 📊 **Model Evaluation:** Supports performance evaluation using classification metrics.
- ♻️ **Reusable Model:** Loads a previously trained model for inference without retraining.

## 🖥️ Application Preview

### Main Dashboard

![E-Commerce Product Classifier Dashboard](docs/images/dashboard.png)

### Single Product Prediction

![Single Product Prediction](docs/images/single-prediction.png)

### Batch Product Prediction

![Batch Product Prediction](docs/images/batch-prediction.png)

> 

## 🏷️ Product Categories

The classification system supports four product categories:

| Category | Description |
|---|---|
| 🏠 Household | Home and household products |
| 📚 Books | Books and educational materials |
| 💻 Electronics | Electronic devices and accessories |
| 👕 Clothing & Accessories | Clothing, fashion and accessories |

## 🗂️ Dataset Information

The project uses an e-commerce product dataset containing product descriptions and category labels.

| Dataset Information | Value |
|---|---|
| Total Records | 50,424 |
| Input Feature | Product Text Description |
| Target Feature | Product Category |
| Number of Classes | 4 |
| Task Type | Multi-class Text Classification |

### Dataset Distribution

- Household: 19,313
- Books: 11,820
- Electronics: 10,621
- Clothing & Accessories: 8,670

## 🧠 Machine Learning Workflow

The project follows a structured Machine Learning development pipeline.

1. **Data Loading:** Load the original e-commerce dataset.
2. **Exploratory Data Analysis:** Analyze data distribution, missing values and duplicates.
3. **Text Preprocessing:** Clean and normalize product descriptions.
4. **Feature Engineering:** Transform textual data into numerical features.
5. **Dataset Preparation:** Prepare training and testing datasets.
6. **Model Training:** Train the selected classification algorithm.
7. **Model Evaluation:** Evaluate model performance using appropriate metrics.
8. **Model Saving:** Save the trained model and preprocessing components.
9. **Model Inference:** Load the saved artifacts for predictions.
10. **API Development:** Expose prediction functionality through FastAPI.
11. **Frontend Development:** Build an interactive Streamlit application.
12. **Integration:** Connect frontend, backend and Machine Learning model.

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Product Description] --> B[Streamlit Frontend]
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
| Frontend | Collects user input and displays predictions |
| FastAPI | Handles HTTP requests and responses |
| Preprocessing | Cleans and transforms input text |
| ML Model | Predicts the product category |
| Model Artifacts | Stores trained model and required components |

## 🛠️ Technology Stack

### Programming Language
- Python 3.12

### Machine Learning & NLP
- Scikit-learn
- Pandas
- NumPy
- NLP Text Preprocessing

### Backend
- FastAPI
- Uvicorn
- Pydantic

### Frontend
- Streamlit

### Development Tools
- Jupyter Notebook
- Visual Studio Code
- Git
- GitHub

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
├── dataset/
│   └── ecommerceDataset.csv
│
├── notebooks/
│   └── ecommerce_classification.ipynb
│
├── models/
│   └── trained model artifacts
│
├── tests/
│   └── test files
│
├── docs/
│   └── images/
│
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/arif-miah-ai/ecommerce-product-classifier.git
```

### 2. Navigate to Project Directory

```bash
cd ecommerce-product-classifier
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Run the Application

The application consists of two main services: FastAPI backend and Streamlit frontend.

### Start Backend Server

Open the first terminal:

```bash
uvicorn api.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Interactive API Documentation:

```text
http://127.0.0.1:8000/docs
```

### Start Frontend Application

Open a second terminal:

```bash
streamlit run frontend/app.py
```

Frontend URL:

```text
http://localhost:8501
```

> Make sure the backend server is running before using the frontend application.

## 🔌 API Documentation

The FastAPI backend provides an interface for interacting with the trained Machine Learning model.

### API Capabilities

- Product category prediction
- Batch product classification
- Structured JSON responses
- Input validation
- HTTP error handling

Explore the interactive API documentation:

`http://127.0.0.1:8000/docs`

## 📊 Model Evaluation

The model evaluation module is designed to assess classification performance.

Evaluation metrics include:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- Classification Report

> Actual model performance metrics will be added after final evaluation.

## 🧪 Testing

The project includes a dedicated `tests/` directory for testing application functionality.

Run tests using:

```bash
pytest
```

## 🔮 Future Improvements

- [ ] Model performance optimization
- [ ] Docker-based deployment
- [ ] Cloud deployment using AWS
- [ ] CI/CD integration
- [ ] Improved logging and monitoring
- [ ] Authentication and API security
- [ ] Model versioning
- [ ] Advanced NLP architectures

## 👨‍💻 About the Developer

**Arif Miah**

AI Engineer | Machine Learning Developer | Deep Learning & NLP Enthusiast

I focus on developing practical AI solutions, building end-to-end Machine Learning applications, and transforming trained models into production-ready software systems.

My interests include:

- Machine Learning
- Deep Learning
- Natural Language Processing
- Computer Vision
- Large Language Models
- Generative AI
- Agentic AI
- AI Model Deployment

## 🤝 Hire Me / Contact

Looking for an AI/ML developer to build intelligent applications for your business?

I can help you with:

- Custom Machine Learning Solutions
- NLP & Text Classification
- AI Model Training and Evaluation
- FastAPI Model Deployment
- Streamlit AI Applications
- End-to-End AI Development

📧 **Email:** YOUR_EMAIL@example.com

📱 **WhatsApp:** YOUR_WHATSAPP_NUMBER

💼 **LinkedIn:** https://www.linkedin.com/in/arif-miahai/

🐙 **GitHub:** https://github.com/Arif-miad

---

## ⭐ Support

If you find this project useful, please consider giving it a ⭐ on GitHub.

Your support and feedback are highly appreciated!

---

<p align="center">
  <b>Built with ❤️ by Arif Miah</b>
</p>
