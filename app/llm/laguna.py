import json
import os

from dotenv import load_dotenv
from openai import OpenAI, RateLimitError

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
)


def generate_test_cases(context: str):

    prompt = f"""
You are a Senior QA Engineer.

Generate exactly 5 software test cases.

Return ONLY valid JSON.

Format:

[
    {{
        "title": "",
        "steps": "",
        "expected_result": ""
    }}
]

Manual:

{context}
"""

    try:

        response = client.chat.completions.create(
            model="poolside/laguna-xs-2.1:free",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=0.2,
        )

        text = response.choices[0].message.content.strip()

        # Remove markdown if present
        if text.startswith("```json"):
            text = text.replace("```json", "").replace("```", "").strip()
        elif text.startswith("```"):
            text = text.replace("```", "").strip()

        # Extract JSON array
        start = text.find("[")
        end = text.rfind("]")

        if start == -1 or end == -1:
            return {
                "error": "Model did not return valid JSON.",
                "raw_response": text,
            }

        return json.loads(text[start:end + 1])

    except RateLimitError as e:
        return {
            "error": "OpenRouter rate limit exceeded. Please retry in a few seconds.",
            "details": str(e),
        }

    except Exception as e:
        return {
            "error": str(e),
        }