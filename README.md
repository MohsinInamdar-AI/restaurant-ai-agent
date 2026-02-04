# 🍽️ Restaurant F&B AI Agent

An AI-powered restaurant analytics assistant that allows users to ask **natural language business questions** about restaurant sales data and receive **accurate, data-backed answers with business insights**.

This project combines **deterministic data analysis (Pandas)** with **LLM-based reasoning (OpenAI via LangChain)** to ensure correctness, explainability, and flexibility.

---

## 🚀 Features

- Ask questions in plain English (no SQL required)
- Accurate sales and revenue calculations using Pandas
- LLM-powered question understanding and explanation
- Business-friendly insights and recommendations
- Secure API key handling using environment variables
- Clean, modular, and interview-ready project structure

---

## 🧠 How the System Works (Architecture)

This project follows a **hybrid AI design**, commonly used in production systems:

### 1️⃣ Deterministic Layer (Python + Pandas)
- Performs all numerical calculations
- Handles aggregation, filtering, and grouping
- Guarantees **accuracy** (no hallucinations)

### 2️⃣ AI Layer (LLM)
- Understands user intent from natural language
- Classifies questions into analytics categories
- Explains results in clear business language
- Generates insights and recommendations

👉 **LLM is NOT used for calculations** — only for reasoning and explanation.

---

## 📂 Project Structure

```
restaurant-ai-agent/
│
├── .env                     # API key (not committed)
├── .gitignore               # Protects secrets & venv
├── .venv/                   # Virtual environment
│
├── Sales-Data-Analysis.csv  # Raw sales dataset
├── cleaned_sales_data.csv   # Cleaned dataset
│
├── data_cleaning.py         # Data preprocessing script
├── restaurant_agent.py      # Main AI application
│
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

---

## 🧹 Data Cleaning

The `data_cleaning.py` script:
- Loads raw sales data
- Converts date formats
- Removes missing values
- Calculates total sales per transaction
- Outputs a clean, analysis-ready CSV

Run once before starting the AI agent.

---

## 💬 Example Questions You Can Ask

### Sales & Revenue
- Which product generated the highest total sales?
- How much revenue did pizza generate?
- What are the top 3 selling products?

### Quantity / Demand
- How many units of pizza were sold?
- Which product has the lowest sales volume?

### Comparison
- Compare pizza and burger sales
- Which city generated more revenue?

### Insights (LLM-powered)
- Why is pizza the top-selling product?
- What factors could explain lower sales on some days?
- What recommendations would you give to increase sales?

---

## ▶️ How to Run the Project

### 1️⃣ Create Virtual Environment
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Set Environment Variables
Create a `.env` file:
```env
OPENAI_API_KEY=sk-***************
```

> ⚠️ Never commit your real API key.

### 4️⃣ Clean the Data
```bash
python data_cleaning.py
```

### 5️⃣ Run the AI Agent
```bash
python restaurant_agent.py
```

---

## 🔐 Security & Best Practices

- API keys are stored securely in `.env`
- `.env` is excluded via `.gitignore`
- No secrets are hard-coded
- Clean separation between data logic and AI logic

---

## 🎯 Why This Design?

- Prevents LLM hallucinations
- Ensures accurate business metrics
- Reduces API cost
- Scales easily to dashboards, forecasting, or chat UIs

This design mirrors **real-world AI analytics systems**.

---

## 📌 Tech Stack

- Python
- Pandas
- LangChain
- OpenAI API
- python-dotenv

---

## 👨‍💻 Author

**Mohsin Inamdar**  
 

---


