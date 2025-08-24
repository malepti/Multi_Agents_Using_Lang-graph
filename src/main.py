# streamlit_app.py
import streamlit as st
import pandas as pd
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
import os

# --- Set API key ---
os.environ["GOOGLE_API_KEY"] = "AIzaSyD0pMUMtzJCToX0DxQmi2lug6ni5_a52vs"

# --- Load CSV data ---
production_df = pd.read_csv(r"D:\demo projects\multi_Agents\data\manufacturing_data.csv")
projects_df = pd.read_csv(r"D:\demo projects\multi_Agents\data\investment_data.csv")      # Project/Finance CSV
finance_df = pd.read_csv(r"D:\demo projects\multi_Agents\data\financial_data.csv")        # Monthly Finance CSV

# --- Define state schema ---
class AgentState(dict):
    question: str
    manufacturing: str
    logistics: str
    finance: str
    final_output: str

# --- LLM ---
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

# --- Node functions with CSV integration ---
def manufacturing_node(state: AgentState):
    # Calculate total production cost
    total_prod_cost = finance_df["Production_Cost"].sum()
    avg_prod_speed = production_df["Production_Speed_CarsPerHour"].mean()
    failures = production_df["Failure"].sum()
    
    state["manufacturing"] = (
        f"Total production cost: {total_prod_cost}, "
        f"Average production speed: {avg_prod_speed:.2f} cars/hour, "
        f"Failures: {failures}"
    )
    return state

def logistics_node(state: AgentState):
    # Estimate logistics cost from projects CSV (example: sum of medium/high risk projects)
    logistics_cost = projects_df[projects_df["Risk_Level"].isin(["Medium", "High"])]["Estimated_Cost"].sum()
    
    state["logistics"] = f"Estimated logistics/delivery cost: {logistics_cost}"
    return state

def finance_node(state: AgentState):
    # Calculate total maintenance cost and profit
    total_maintenance = finance_df["Maintenance_Cost"].sum()
    total_profit = finance_df["Profit"].sum()
    
    state["finance"] = (
        f"Total maintenance cost: {total_maintenance}, "
        f"Total profit: {total_profit}"
    )
    return state

def summary_node(state: AgentState):
    question = state["question"]
    manu = state.get("manufacturing", "")
    logi = state.get("logistics", "")
    fin  = state.get("finance", "")

    prompt = f"""
    User question: "{question}"

    Manufacturing insights: {manu}
    Logistics insights: {logi}
    Finance insights: {fin}

    Write ONE concise sentence (<= 25 words), no bullet points, plain text, using these numbers to answer the question directly.
    """

    response = llm.invoke(prompt)
    state["final_output"] = response.content.strip().replace("\n", " ")
    return state

# --- Build LangGraph ---
workflow = StateGraph(AgentState)
workflow.add_node("manufacturing_node", manufacturing_node)
workflow.add_node("logistics_node", logistics_node)
workflow.add_node("finance_node", finance_node)
workflow.add_node("summary_node", summary_node)

workflow.set_entry_point("manufacturing_node")
workflow.add_edge("manufacturing_node", "logistics_node")
workflow.add_edge("logistics_node", "finance_node")
workflow.add_edge("finance_node", "summary_node")
workflow.add_edge("summary_node", END)

app = workflow.compile()

# --- Streamlit UI ---
st.title("Multi-Agent Q&A System")
st.write("Ask a question about Manufacturing, Logistics, and Finance, and get a concise answer.")

question_input = st.text_input("Enter your question here:")

if st.button("Get Answer") and question_input.strip() != "":
    with st.spinner("Processing..."):
        final_state = app.invoke({"question": question_input})
    st.subheader("Final Answer:")
    st.write(final_state["final_output"])
