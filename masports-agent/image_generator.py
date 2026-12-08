import base64
from pathlib import Path

def generate_cover(client, title, topic, background, output, reference):
    with open(reference, "rb") as mascot:
        result = client.images.edit(model="gpt-image-1", image=mascot, prompt=f"Create a sports editorial cover, preserve mascot identity from reference. Topic: {topic}. Background: {background}. Exact Persian headline: {title}. Premium design. Landscape.", size="1536x1024")
    Path(output).write_bytes(base64.b64decode(result.data[0].b64_json))
    return output
