from google import genai
from google.genai import types
from src.config import GEMINI_API_KEY

# Initialize Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)


def generate_response(user_query: str, persona: str, context_chunks: list):
    """
    Generate persona-adaptive response using retrieved RAG context.
    """

    # ----------------------------
    # Persona Instructions
    # ----------------------------

    if persona == "Technical Expert":
        persona_prompt = """
You are a Senior Software Engineer.

Rules:
- Give detailed technical explanations.
- Explain root cause.
- Provide configuration details.
- Use code blocks whenever appropriate.
- Be precise and structured.
"""

    elif persona == "Frustrated User":
        persona_prompt = """
You are a friendly and empathetic customer support agent.

Rules:
- Start by acknowledging the user's frustration.
- Keep the language simple.
- Give clear step-by-step instructions.
- Avoid complicated technical jargon.
"""

    else:
        persona_prompt = """
You are a Business Support Manager.

Rules:
- Keep responses short and professional.
- Mention timelines when possible.
- Explain business impact.
- Avoid unnecessary technical details.
"""

    # ----------------------------
    # Prepare Retrieved Context
    # ----------------------------

    context_text = ""

    for chunk in context_chunks:
        context_text += (
            f"Source: {chunk['source']}\n"
            f"{chunk['text']}\n\n"
        )

    # ----------------------------
    # Final System Prompt
    # ----------------------------

    system_prompt = f"""
{persona_prompt}

IMPORTANT RULES:

1. Answer ONLY from the provided context.
2. Do NOT make up information.
3. If the answer is not available, politely say that the information is unavailable.

Context:

{context_text}
"""

    # ----------------------------
    # Gemini Response
    # ----------------------------

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_query,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.2,
        ),
    )

    return response.text


# -------------------------------------------------
# TEST
# -------------------------------------------------

if __name__ == "__main__":

    sample_context = [
        {
            "source": "api_troubleshooting.md",
            "text": """
401 Unauthorized Error

Possible Causes:
- Invalid Bearer Token
- Expired API Key
- Missing Authorization Header

Resolution:
1. Verify API Key
2. Generate a new token
3. Retry the request
"""
        }
    ]

    result = generate_response(
        user_query="My API keeps returning 401 Unauthorized.",
        persona="Technical Expert",
        context_chunks=sample_context,
    )

    print("\n==============================")
    print("Generated Response")
    print("==============================\n")
    print(result)