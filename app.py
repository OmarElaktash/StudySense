
# app.py
import streamlit as st
from studysense.qgen import generate_cloze_questions, extract_key_terms

st.set_page_config(page_title="StudySense", page_icon="📚", layout="wide")

st.title("StudySense – Question Generator from Your Notes")

st.markdown(
    """Paste your lecture notes or upload a text file, and StudySense will pick out
    important terms and build quick fill-in-the-blank questions to revise with."""
)

with st.sidebar:
    st.header("Settings")
    max_qs = st.slider("Number of questions", min_value=5, max_value=30, value=10, step=5)

    source_choice = st.radio(
        "How do you want to add your notes?",
        ["Paste text", "Upload .txt file"],
    )

text = ""

if source_choice == "Paste text":
    text = st.text_area(
        "Paste your notes here",
        height=250,
        placeholder="Paste lecture notes, a textbook extract, or your own summary...",
    )
else:
    uploaded = st.file_uploader("Upload a .txt file with your notes", type=["txt"])
    if uploaded is not None:
        text = uploaded.read().decode("utf-8", errors="ignore")

if st.button("Generate questions"):
    if not text.strip():
        st.info("Add some notes first – paste text or upload a .txt file.")
    else:
        with st.spinner("Thinking about your notes..."):
            questions = generate_cloze_questions(text, max_questions=max_qs)
            key_terms = extract_key_terms(text, max_terms=max_qs)

        if not questions:
            st.warning("I couldn't find enough full sentences to build questions from. Try adding more text.")
        else:
            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Cloze questions")
                st.markdown("Try answering from memory first, then reveal the answers.")
                for i, q in enumerate(questions, start=1):
                    with st.expander(f"Question {i}"):
                        st.write(q.sentence_with_blank)
                        st.markdown(f"**Answer:** `{q.answer}`")

            with col2:
                st.subheader("Detected key terms")
                st.markdown(
                    "These are some of the words that appear frequently in your notes "
                    "and are likely to be worth revising."
                )
                if key_terms:
                    st.write(", ".join(sorted(set(key_terms))))
                else:
                    st.write("No strong key terms detected – try with a bit more text.")
