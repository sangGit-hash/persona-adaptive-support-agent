import json
import time
import random
from google import genai
from google.genai import types
from google.genai.errors import ServerError
from src.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

system_prompt = """
You are a customer persona classifier.

Classify the user into ONLY one of these:
1. Technical Expert
2. Frustrated User
3. Business Executive

Return ONLY JSON:
{
  "persona": "",
  "confidence": 0.0,
  "reasoning": ""
}
"""

schema = {
    "type": "OBJECT",
    "properties": {
        "persona": {
            "type": "STRING",
            "enum": [
                "Technical Expert",
                "Frustrated User",
                "Business Executive"
            ]
        },
        "confidence": {
            "type": "NUMBER"
        },
        "reasoning": {
            "type": "STRING"
        }
    },
    "required": ["persona", "confidence", "reasoning"]
}


def classify_customer_persona(user_message):

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_message,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    response_mime_type="application/json",
                    response_schema=schema,
                    temperature=0.1
                )
            )

            return json.loads(response.text)

        except ServerError as e:
            print(f"⚠️ Gemini overloaded (attempt {attempt+1}/3): {e}")

            # ✅ improved retry delay (THIS is the change)
            time.sleep(2 + random.random() * 2)

        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            break

    return {
        "persona": "Unknown",
        "confidence": 0.0,
        "reasoning": "Model unavailable after retries"
    }


if __name__ == "__main__":
    message = "My API keeps returning 401 Unauthorized error."
    result = classify_customer_persona(message)
    print(result)