import os
import streamlit as st

from src.classifier import classify_customer_persona
from src.rag_pipeline import RAGPipeline
from src.generator import generate_response
from src.escalator import should_escalate, generate_handoff

st.set_page_config(page_title="Persona Support Agent", layout="wide")

st.title("🤖 Persona Adaptive Customer Support Agent")


# Load RAG once
@st.cache_resource
def load_rag():
    return RAGPipeline()

rag = load_rag()


# Load documents once
if "loaded" not in st.session_state:

    if os.path.exists("data"):
        for file in os.listdir("data"):
            rag.ingest_file(os.path.join("data", file))

    st.session_state.loaded = True


# Input box
query = st.text_area("Ask your question")

# Button
if st.button("Generate Response"):

    if not query.strip():
        st.warning("Please enter a question")
        st.stop()

    # 1. Persona detection
    persona = classify_customer_persona(query)["persona"]

    st.subheader("Detected Persona")
    st.success(persona)

    # 2. Retrieval
    context, scores = rag.retrieve(query)

    st.subheader("Retrieved Context")

    if context:
        for i, c in enumerate(context):
            st.markdown(f"### Source {i+1}: {c['source']}")
            st.write(c["text"])
            st.markdown("---")
    else:
        st.warning("No relevant context found")

    max_score = max(scores) if scores else 0

    # 3. Escalation check
    if should_escalate(query, context, max_score):

        st.error("🚨 Escalation Triggered")

        handoff = generate_handoff(query, persona, context, scores)

        st.subheader("Handoff JSON")
        st.json(handoff)

    else:

        # 4. Response generation
        response = generate_response(query, persona, context)

        st.subheader("Response")
        st.write(response)