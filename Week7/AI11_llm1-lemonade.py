# streamlit run AI11_llm1-lemonade.py
import streamlit as st
import random
from openai import OpenAI

# Initialize the client to use Lemonade Server
client = OpenAI(
    base_url="http://localhost:8020/api/v1",
    api_key="lemonade"  # required but unused
)
model = "Llama-3.2-3B-Instruct-Hybrid",

st.title( model + " -純文字 LLM 應用範例 @ AMD Lemonade")
colors = ['red', 'blue', 'green', 'orange', 'purple']
user_input = st.text_input("詢問任何問題：", "")

st.markdown(f"<span style='color:{random.choice(colors)};'>Student ID: M000000, Name: Lydia</span>",
                unsafe_allow_html=True)

if st.button("send") or user_input:
    st.markdown(f"<span style='color:{random.choice(colors)};'>請稍待片刻，思考中，馬上回答...</span>",
                unsafe_allow_html=True)
    #response = ollama.chat(model='gemma3:1b', messages=[{'role': 'user', 'content': user_input}])
    # Create a chat completion
    response = client.chat.completions.create(
        model= model,
        messages = [
            {"role": "user", "content":user_input}]
        )
    #response = ollama.chat(model='gpt-oss:20b', messages=[{'role': 'user', 'content': user_input}])
    st.write(response.choices[0].message.content)
else:
    st.warning("Please type in your question!")