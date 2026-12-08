# MA Sports content agent
Independent draft-stage implementation. Existing project files are untouched.
Set environment variables WP_USER, WP_APP_PASSWORD and OPENAI_API_KEY through secrets. Set OPENAI_MODEL to a model available to your API account.
Run python -m pip install -r masports-agent/requirements.txt then python masports-agent/agent.py to generate a local editorial draft. No automatic publishing. Source verification, original banner, cover generation and Rank Math integration are pending. This repository is public; do not commit secrets or private assets.