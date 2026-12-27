import json
import re
import ollama
import streamlit as st

MODEL_NAME = "gemma3:4b"


def parse_json_response(raw_text: str):
    """Strip markdown code fences if present and safely parse JSON."""
    cleaned = raw_text.strip()
    match = re.search(r"```(?:json)?\s*(.*?)\s*```", cleaned, re.DOTALL)
    if match:
        cleaned = match.group(1).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return None


def analyze_customer_email(email: str) -> str:
    """Step 1: Analyze and extract key info (intent, order number, sentiment, etc.)"""
    extract_prompt = f"""
    Analyze the following customer email.
    1. Classify the intent (refund request, delivery status, product inquiry, complaint, etc.)
    2. Extract key details such as order number, product, sentiment, urgency.
    3. Return ONLY a valid JSON object with keys: intent, order_number, product, sentiment, urgency, summary.

    Customer Email:
    {email}
    """
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": extract_prompt}],
        options={"num_gpu": 0},
    )
    return response["message"]["content"]


def draft_reply(email: str, analysis: str) -> str:
    """Step 2: Generate support reply with empathy, professionalism, and business alignment"""
    business_context = """
    You are a professional customer support representative at a consumer electronics company.
    Always:
    - Be polite, empathetic, and concise.
    - Acknowledge the customer situation.
    - Include relevant details (order info, delivery timing, etc.) when available.
    - End positively, reassuring the customer that we value them.
    """

    reply_prompt = f"""
    {business_context}

    The customer sent the following email:
    {email}

    Analysis of their message:
    {analysis}

    Draft a polite, appropriate email response:
    """
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": reply_prompt}],
        options={"num_gpu": 0},
    )
    return response["message"]["content"]


# ------------------ UI -------------------------
st.set_page_config(page_title="AI Customer Support Assistant", page_icon="📩")

st.title("📩 AI-Powered Customer Support Assistant")
st.write(
    f"Paste a customer email and let local AI (`{MODEL_NAME}`) analyze it and draft a polite, professional reply."
)

customer_email = st.text_area(
    "Customer Email:",
    height=200,
    placeholder="Paste the customer email here...",
)

if st.button("Generate Reply", type="primary"):
    if customer_email.strip():
        with st.spinner("🔍 Analyzing email..."):
            analysis = analyze_customer_email(customer_email)

        st.subheader("Extracted Understanding")
        parsed_analysis = parse_json_response(analysis)
        if parsed_analysis is not None:
            st.json(parsed_analysis)
        else:
            st.code(analysis, language="json")

        with st.spinner("✍️ Drafting reply..."):
            reply = draft_reply(customer_email, analysis)

        st.subheader("AI Drafted Reply")
        st.write(reply)
    else:
        st.warning("Please paste a customer email first.")