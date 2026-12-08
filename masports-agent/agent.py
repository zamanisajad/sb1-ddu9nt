import os
import json
from pathlib import Path
from openai import OpenAI

def main():
    skill = Path(__file__).with_name("SKILL.md").read_text(encoding="utf-8")
    client = OpenAI()
    result = client.responses.create(
        model=os.environ["OPENAI_MODEL"],
        instructions=skill,
        input="Prepare a Persian editorial draft on sports business. Mark unverified claims and sources for review. Do not invent URLs. Return title, article, excerpt, slug, focus keyword and meta description."
    )
    print(result.output_text)

if __name__ == "__main__":
    main()
