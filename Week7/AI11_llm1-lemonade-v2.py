# streamlit run AI11_llm1-lemonade-v2.py
import streamlit as st
import random
from openai import OpenAI

# Configuration constants
LEMONADE_BASE_URL = "http://localhost:8020/api/v1"
LEMONADE_API_KEY = "lemonade"  # required but unused
MODEL_NAME = "Llama-3.2-3B-Instruct-Hybrid" # or "Qwen2.5-0.5B-Instruct-CPU"
STUDENT_ID = "M000000"
STUDENT_NAME = "Lydia"
TEXT_COLORS = ['red', 'blue', 'green', 'orange', 'purple']

def initialize_openai_client():
    """Initialize the OpenAI client configured for Lemonade Server."""
    return OpenAI(
        base_url=LEMONADE_BASE_URL,
        api_key=LEMONADE_API_KEY
    )

def render_colored_text(text):
    """Display text with a random color using markdown."""
    color = random.choice(TEXT_COLORS)
    st.markdown(
        f"<span style='color:{color};'>{text}</span>",
        unsafe_allow_html=True
    )

def get_chat_completion(client, model, user_message):
    """Get chat completion from the LLM model."""
    chat_response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": user_message}]
    )
    return chat_response.choices[0].message.content

def main():
    """Main application logic."""
    client = initialize_openai_client()
    st.title(f"{MODEL_NAME} - 純文字 LLM 應用範例 @ AMD Lemonade")
    render_colored_text(f"Student ID: {STUDENT_ID}, Name: {STUDENT_NAME}")
    user_input = st.text_input("詢問任何問題：", "")

    if st.button("send") or user_input:
        render_colored_text("請稍待片刻，思考中，馬上回答...")
        response_content = get_chat_completion(client, MODEL_NAME, user_input)
        st.write(response_content)
    else:
        st.warning("Please type in your question!")

if __name__ == "__main__":
    main()