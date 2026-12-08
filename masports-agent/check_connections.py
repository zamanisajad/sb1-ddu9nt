import os
import requests
from openai import OpenAI

def main():
    failures = []
    try:
        OpenAI().models.list()
        print("OpenAI authentication: OK")
    except Exception as exc:
        print("OpenAI authentication: FAILED", type(exc).__name__)
        failures.append("OpenAI")
    try:
        res = requests.get("https://masports.ir/wp-json/wp/v2/users/me", auth=(os.environ["WP_USER"], os.environ["WP_APP_PASSWORD"]), timeout=30, allow_redirects=False)
        res.raise_for_status()
        if res.status_code != 200 or not res.json().get("id"):
            raise ValueError("Unexpected response")
        print("WordPress authentication: OK")
    except Exception as exc:
        print("WordPress authentication: FAILED", type(exc).__name__)
        failures.append("WordPress")
    if failures:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
