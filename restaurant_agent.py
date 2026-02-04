# -------------------------------------------------------
# Load environment variables from .env file
# This is used to securely load the OpenAI API key
# -------------------------------------------------------
from dotenv import load_dotenv
load_dotenv()

# -------------------------------------------------------
# Import required libraries
# pandas  -> data analysis & aggregation
# ChatOpenAI -> OpenAI LLM wrapper from LangChain
# -------------------------------------------------------

import pandas as pd
from langchain_openai import ChatOpenAI

# -------------------------------------------------------
# Load the cleaned restaurant sales dataset
# This dataset is generated from data_cleaning.py
# -------------------------------------------------------

# ---------------- LOAD DATA ----------------
df = pd.read_csv("cleaned_sales_data.csv")
# -------------------------------------------------------
# Normalize text columns for reliable matching
# This avoids issues due to case sensitivity
# -------------------------------------------------------


df["product"] = df["product"].str.lower()
df["city"] = df["city"].str.lower()

# -------------------------------------------------------
# Initialize the OpenAI LLM
# LLM is used ONLY for:
# - Understanding question intent
# - Explaining results in business language
# NOT for numerical calculations
# -------------------------------------------------------

# ---------------- LLM ----------------
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# -------------------------------------------------------
# Function: classify_question
# Purpose:
# Uses LLM to understand the user's question intent
# and classify it into a predefined analytics category
# -------------------------------------------------------

# ---------------- QUESTION ROUTER ----------------
def classify_question(question: str) -> str:
    """
    Uses LLM ONLY to classify the question type.
    """
    prompt = f"""
Classify the following restaurant analytics question
into ONE of these categories only:

- TOP_PRODUCT_SALES
- PRODUCT_REVENUE
- PRODUCT_QUANTITY
- CITY_REVENUE
- COMPARISON
- TREND
- INSIGHT

Question: "{question}"

Return ONLY the category name.
"""
    response = llm.invoke(prompt)
    return response.content.strip()
# -------------------------------------------------------
# Function: process_question
# Purpose:
# Executes deterministic pandas logic based on
# the question category returned by the LLM
# -------------------------------------------------------

# ---------------- BUSINESS LOGIC ----------------
def process_question(question: str):
    category = classify_question(question)

    answer = None

    if category == "TOP_PRODUCT_SALES":
        result = (
            df.groupby("product")["total_sales"]
            .sum()
            .sort_values(ascending=False)
            .head(5)
        )
        answer = result.to_string()

    elif category == "PRODUCT_REVENUE":
        for product in df["product"].unique():
            if product in question.lower():
                value = df[df["product"] == product]["total_sales"].sum()
                answer = f"{product.title()} generated total revenue of {value:.2f}."
                break

    elif category == "PRODUCT_QUANTITY":
        for product in df["product"].unique():
            if product in question.lower():
                qty = df[df["product"] == product]["quantity"].sum()
                answer = f"Total units of {product.title()} sold: {int(qty)}."
                break

    elif category == "CITY_REVENUE":
        result = (
            df.groupby("city")["total_sales"]
            .sum()
            .sort_values(ascending=False)
        )
        answer = result.to_string()

    elif category in ["COMPARISON", "TREND", "INSIGHT"]:
        summary = df.describe().to_string()
        explanation = llm.invoke(
            f"""
You are a restaurant business analyst.
Based on the following sales data summary,
answer this question in business terms.

Question: {question}

Data Summary:
{summary}
"""
        )
        return explanation.content

    return answer

# -------------------------------------------------------
# Main application loop
# Allows the user to interactively ask questions
# -------------------------------------------------------
# ---------------- MAIN LOOP ----------------
print("🍽️ Restaurant AI Assistant")
print("Ask business questions about restaurant sales data.")
print("Type 'exit' to quit.\n")

while True:
    question = input("🧑‍💼 Your question: ").strip()

    if question.lower() in ["exit", "quit"]:
        print("👋 Exiting. Thank you!")
        break

    try:
        result = process_question(question)

        if result is None:
            print(
                "⚠️ I couldn't determine the exact metric.\n"
                "Try asking about revenue, quantity, product, or city.\n"
            )
            continue

        explanation = llm.invoke(
            f"Explain this restaurant sales result in simple business terms:\n{result}"
        )

        print("\n🤖 Answer:")
        print(result)
        print("\n📊 Explanation:")
        print(explanation.content)
        print("-" * 50)

    except Exception as e:
        print("⚠️ Error:", e)
