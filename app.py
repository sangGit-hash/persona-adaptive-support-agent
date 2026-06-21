import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Persona Adaptive Support Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Persona Adaptive Customer Support Agent")

try:
    from src.classifier import classify_customer_persona
    from src.rag_pipeline import RAGPipeline
    from src.generator import generate_response
    from src.escalator import should_escalate, generate_handoff

    st.success("✅ All modules imported successfully.")

except Exception as e:
    st.error(f"Import Error:\n\n{e}")
    st.stop()

try:
    rag = RAGPipeline()
    st.success("✅ RAG Pipeline initialized.")

except Exception as e:
    st.error(f"RAG Initialization Error:\n\n{e}")
    st.stop()

try:

    if "documents_loaded" not in st.session_state:

        if os.path.exists("data"):

            for file in os.listdir("data"):

                path = os.path.join("data", file)

                try:
                    rag.ingest_file(path)

                except Exception as ex:
                    st.warning(f"Skipped {file}: {ex}")

        st.session_state.documents_loaded = True

except Exception as e:
    st.error(f"Document Loading Error:\n\n{e}")

user_query = st.text_area("Ask your question")

if st.button("Generate Response"):

    if user_query.strip() == "":
        st.warning("Please enter a question.")
        st.stop()

    try:

        persona_result = classify_customer_persona(user_query)

        persona = persona_result["persona"]

        st.subheader("Detected Persona")
        st.success(persona)

        context = rag.retrieve(user_query)

        st.subheader("Retrieved Sources")

        st.json(context)

        if should_escalate(user_query, context):

            st.error("Escalation Required")

            handoff = generate_handoff(
                user_query,
                persona,
                context
            )

            st.code(handoff)

        else:

            response = generate_response(
                user_query,
                persona,
                context
            )

            st.subheader("Response")

            st.write(response)

    except Exception as e:

        st.error(f"Runtime Error:\n\n{e}")