import json
from .models import Image, Message, ResponseTypes


def parse_response(response_text: str) -> Message:
    lines = response_text.strip().split("\n")

    text_content = []
    images = []
    model_used = None

    for line in lines:
        line = line.strip()
        if not line:
            continue

        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            continue

        if "text" in data:
            text = data["text"]
            if text and text.strip() and data.get("type") != ResponseTypes.STATUS:
                text_content.append(text)

        if data.get("type") == ResponseTypes.IMAGE and "image" in data:
            image_url = data["image"]
            prompt = data.get("meta", {}).get("prompt", "")
            images.append(Image(url=image_url, prompt=prompt))

        if "meta" in data and "tokens" in data["meta"]:
            try:
                tokens_data = json.loads(data["meta"]["tokens"])
                if "model" in tokens_data and model_used is None:
                    model_used = tokens_data["model"]
            except (json.JSONDecodeError, TypeError):
                pass

    combined_content = "".join(text_content).strip()

    return Message(
        content=combined_content,
        model_used=model_used or "unknown",
        images=images if images else None,
    )
