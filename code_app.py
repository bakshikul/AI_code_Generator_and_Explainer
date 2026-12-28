import re

import streamlit as st
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline

st.set_page_config(page_title="Code Generator & Explainer", layout="wide")


@st.cache_resource(show_spinner="Loading TinyLlama (first run takes a while)...")
def load_chains():
    """Load the model once and reuse it across reruns."""
    llm = HuggingFacePipeline.from_model_id(
        model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
        task="text-generation",
        pipeline_kwargs=dict(
            max_new_tokens=512,
            do_sample=False,
            repetition_penalty=1.03,
            return_full_text=False,  # don't echo the prompt in the output
        ),
    )
    model = ChatHuggingFace(llm=llm)
    parser = StrOutputParser()

    code_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a code generator"),
        ("human", "{topic}"),
    ])
    explain_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant who explains code in simple terms"),
        ("human", "Explain this code in simple words -\n{code}"),
    ])

    return code_prompt | model | parser, explain_prompt | model | parser


def extract_code(text):
    """Return only the fenced code if present, otherwise the whole reply."""
    blocks = re.findall(r"```[\w+-]*[ \t]*\n(.*?)(?:```|\Z)", text, re.DOTALL)
    return "\n\n".join(b.strip() for b in blocks) if blocks else text.strip()


st.title("Code Generator & Explainer")

# A form lets the user submit with the Enter key or the button
with st.form("question_form"):
    question = st.text_input(
        "Enter your question",
        placeholder="Write a Python code to check palindrome",
    )
    submitted = st.form_submit_button("Generate", type="primary")

code_col, explain_col = st.columns(2, gap="large")

with code_col:
    with st.container(border=True):
        st.subheader("Code")
        code_box = st.empty()

with explain_col:
    with st.container(border=True):
        st.subheader("Explanation")
        explain_box = st.empty()

if submitted:
    if not question.strip():
        st.warning("Please enter a question first.")
    else:
        st.session_state.pop("result", None)
        try:
            code_chain, explain_chain = load_chains()

            with code_box, st.spinner("Writing code..."):
                raw = code_chain.invoke({"topic": question})
            code = extract_code(raw)
            code_box.code(code, language="python")

            with explain_box, st.spinner("Explaining code..."):
                explanation = explain_chain.invoke({"code": code})

            st.session_state["result"] = (code, explanation)
        except Exception as e:
            st.error(f"Generation failed: {e}")

# Keep the last answer on screen across reruns
if "result" in st.session_state:
    code, explanation = st.session_state["result"]
    code_box.code(code, language="python")
    explain_box.markdown(explanation)
else:
    if not submitted:
        code_box.caption("Generated code will appear here.")
        explain_box.caption("The explanation will appear here.")