# 💳 Synthetic Data Generation — Finance Domain

[![Python](https://img.shields.io/badge/Python-3.11-blue.svg?style=for-the-badge&logo=python)]
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas)]
[![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-blue?style=for-the-badge)]
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge)]
[![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20Plots-green?style=for-the-badge)]
[![License](https://img.shields.io/badge/License-MIT-black?style=for-the-badge)]

---

## 📌 Project Overview

This project focuses on generating **realistic synthetic financial data** for testing and analysis purposes.

The dataset simulates real-world financial behavior, including:

- Customer profiles  
- Transactions  
- Credit risk indicators  

Instead of using purely random values, the data is generated using **advanced statistical distributions and dependencies between variables**, ensuring realism.

---

## 🏗 Generation Workflow

User Configuration (rows)  
↓  
Synthetic Data Generator  
↓  
Statistical Distributions (Log-normal, Gamma, Poisson, Beta)  
↓  
Feature Dependencies (Income → Expenses, Risk → Fraud)  
↓  
Dataset Creation  
↓  
Visualization & Validation  

---

## 🧠 Core Components

### 1️⃣ Data Generation

- Unique ID generation (UUID)
- Variable number of rows
- 30 financial features per record

### 2️⃣ Statistical Modeling

The dataset uses multiple distributions:

- **Normal distribution** → Age  
- **Log-normal distribution with outliers** → Income  
- **Gamma distribution** → Transaction amounts  
- **Poisson distribution** → Number of transactions  
- **Beta distribution** → Debt, savings, and expenses  

### 3️⃣ Feature Dependencies

The dataset includes realistic relationships:

- Income influences expenses, savings, and credit limits  
- Credit utilization impacts credit score  
- Risk score depends on financial behavior  
- Fraud probability depends on transaction size, risk score, and user behavior  
 - User activity influences recency of transactions  

### 4️⃣ Data Validation

- Correlation analysis  
- Distribution visualization  
- Expert validation (simulated domain expert)  

---

## 🚀 Getting Started

### 📦 Prerequisites

- Python 3.11  
- pip  

---

## ⚙️ Installation

```bash
git clone https://github.com/ALDA-JEISSON-SEBAS/Synthetic-Data-Generation.git
cd Synthetic-Data-Generation
# Crear entorno virtual
python -m venv .venv
# Activar entorno
# Windows
.venv\Scripts\activate
# Linux / Mac
source .venv/bin/activate
# Instalar dependencias
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Open the Jupyter notebook:

```bash
jupyter notebook analysis.ipynb
```

Run all cells to generate and analyze the dataset.

---

## 📁 Project Structure

```
├── synthetic_data.py
├── analysis.ipynb
├── requirements.txt
├── finance_data.csv
└── README.md
```

---

## 📊 Key Features

- ~30 columns with realistic financial attributes  
- Variable dataset size  
- Unique identifiers (UUID)  
- Complex statistical distributions  
- Real-world variable dependencies  
- Fraud and risk simulation  

---

## 📈 Key Insights

- Income follows a log-normal distribution with realistic outliers  
- Transaction amounts are right-skewed (many small, few large)  
- Moderate correlations reflecting realistic financial behavior   
- Financial behavior reflects real-world variability  

---

## 🤖 Expert Validation

**Expert:** Senior Data Scientist in Finance  

The dataset demonstrates realistic financial patterns:

- Proper income distribution  
- Logical dependencies between variables  
- Risk-based fraud behavior  
- Coherent financial relationships  

---

## 📚 Use Cases

- Testing financial systems  
- Training machine learning models  
- Simulating user behavior  
- Data analysis practice  

---

## 👨‍💻 Authors

[![GitHub](https://img.shields.io/badge/GitHub-JeissonS02-181717?style=for-the-badge&logo=github)](https://github.com/JeissonS02)  
[![GitHub](https://img.shields.io/badge/GitHub-SebastianAlbarracinSilva-181717?style=for-the-badge&logo=github)](https://github.com/SebastianAlbarracinSilva)
