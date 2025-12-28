import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()


def summarize_meeting(file_path: str) -> str:
    if not os.path.exists(file_path):
        raise FileNotFoundError("Transcript file not found")

    with open(file_path, "r", encoding="utf-8") as f:
        transcript = f.read()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise EnvironmentError("OPENAI_API_KEY not set")

    client = OpenAI(api_key=api_key)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "Summarize meeting transcripts into concise bullet points."
            },
            {
                "role": "user",
                "content": f"Summarize the following meeting:\n{transcript}"
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content.strip()
