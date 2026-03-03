import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_nvidia_ai_endpoints import ChatNVIDIA
import os

os.environ["NVIDIA_API_KEY"] = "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"

llm = ChatNVIDIA(model="meta/llama-3.1-8b-instruct")

st.set_page_config(
    page_title="Pink Translator",
    page_icon="🌸",
    layout="centered"
)

# 🎨 Style rose clair
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffe6f0, #fff0f5);
    }

    .main-title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #d63384;
    }

    .subtitle {
        text-align: center;
        color: #a61e4d;
        margin-bottom: 30px;
    }

    .stTextInput>div>div>input,
    .stTextArea textarea {
        background-color: white;
        border-radius: 10px;
        border: 2px solid #f8cdda;
    }

    .stButton button {
        background: linear-gradient(90deg, #ff85a2, #ff4d6d);
        color: white;
        border-radius: 12px;
        height: 3em;
        font-weight: bold;
        border: none;
    }

    .result-box {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #ffc2d1;
        font-size: 18px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">AI Language Translator</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    from_language = st.selectbox(
        "From Language",
        ["English", "French", "Spanish", "German", "Arabic"]
    )

with col2:
    to_language = st.selectbox(
        "To Language",
        ["French", "English", "Spanish", "German", "Arabic"]
    )

text_to_translate = st.text_area(
    "Text to Translate",
    height=150,
    placeholder="Type your text here..."
)

if st.button("Translate"):

    if text_to_translate.strip() == "":
        st.warning("Please enter text to translate.")
    else:
        prompt = ChatPromptTemplate.from_template(
            """Translate the following from {from_language} to {to_language}.
            Provide only the translated text:
            {text}"""
        )

        chain = prompt | llm

        st.subheader("Translation")

        output_area = st.empty()
        full_response = ""

        with st.spinner("Translating..."):
            for chunk in chain.stream({
                "from_language": from_language,
                "to_language": to_language,
                "text": text_to_translate
            }):
                full_response += chunk.content
                output_area.markdown(
                    f"<div class='result-box'>{full_response}</div>",
                    unsafe_allow_html=True
                )