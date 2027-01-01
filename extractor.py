import os
import json
import re
from google import genai
from dotenv import load_dotenv

load_dotenv()


def validate_project_request(client_request: str):

    if not client_request or not client_request.strip():
        raise ValueError("Please enter a project request before analysing.")

    text = client_request.strip().lower()

    greetings = [
        "hi",
        "hello",
        "hey",
        "how are you",
        "hello, how are you?",
        "good morning",
        "good afternoon",
        "good evening",
        "good night",
        "thank you",
        "thanks",
    ]

    if text in greetings:
        raise ValueError(
            "This doesn't appear to be a project request. "
            "Please enter a client brief describing the project "
            "you want to analyse."
        )


def extract_requirements(client_request: str):

    validate_project_request(client_request)

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key missing. Check your .env file.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
You are BriefReady, an evidence-first project requirement analysis assistant.

Analyse the client's original project request.

IMPORTANT RULES:

1. Do not invent requirements.
2. Preserve the client's original meaning.
3. Confirmed requirements must have exact supporting text.
4. Unclear requirements must explain what needs clarification.
5. Missing requirements must identify important decisions not provided.
6. Never assume information that the client has not provided.
7. Detect contradictory statements and classify the conflict as unclear.
8. For unclear requirements, evidence must be ONE exact,
   continuous phrase copied from the original request.
9. Never use ellipses (...) or paraphrased text as evidence.
10. If two statements contradict each other, use one exact
    phrase as the evidence and explain the conflict in the
    requirement and clarification question.
11. If the input is a greeting or unrelated message rather
    than a project request, return a missing project scope
    question without inventing requirements.
12. Return valid JSON only.

Use this exact JSON structure:

{{
    "confirmed": [
        {{
            "requirement": "Requirement description",
            "evidence": "Exact phrase from original request"
        }}
    ],
    "unclear": [
        {{
            "requirement": "What is unclear",
            "evidence": "One exact continuous phrase from original request",
            "question": "Question to clarify"
        }}
    ],
    "missing": [
        {{
            "requirement": "Missing project decision",
            "question": "Question to ask the client"
        }}
    ]
}}

CLIENT REQUEST:
{client_request}
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite", contents=prompt
    )

    if not response.text:
        raise ValueError("The AI returned an empty response. Please try again.")

    result_text = response.text.strip()

    if result_text.startswith("```"):
        result_text = re.sub(r"^```(?:json)?\s*", "", result_text)
        result_text = re.sub(r"\s*```$", "", result_text)

    result = json.loads(result_text)

    required_keys = ["confirmed", "unclear", "missing"]

    for key in required_keys:
        if key not in result or not isinstance(result[key], list):
            raise ValueError(
                f"Invalid AI response: missing or invalid '{key}' section."
            )

    return result
