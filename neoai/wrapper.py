import json
import hashlib
from typing import Optional, List
from curl_cffi import requests, CurlMime
from typing import Union
import random

from . import helpers


class NeoAi:
    def __init__(
        self, proxies: Optional[List[str]] = None, base_url: Optional[str] = None
    ):
        self.proxies = proxies
        self.base_url = base_url or helpers.constants.BASE_URL

    def upload_image(self, image: Union[str, bytes]) -> str:
        if isinstance(image, str):
            with open(image, "rb") as f:
                data = f.read()
        else:
            data = image
        sha256_hash = hashlib.sha256(data).hexdigest()

        headers = {
            "x-neo-signature": helpers.crypto.sign_payload(sha256_hash),
        }
        mp = CurlMime()
        mp.addpart(
            name="Input", filename="image.png", content_type="image/png", data=data
        )

        response = requests.post(
            f"{self.base_url}/file-chat",
            headers=headers,
            multipart=mp,
            impersonate="chrome136",
            proxy=f"http://{random.choice(self.proxies)}" if self.proxies else None,
        )
        return response.json()["fileHash"]

    def send_message(
        self, message: str, attachments: Optional[List[str]] = None
    ) -> helpers.models.Message:
        attachments = attachments or []
        payload = {
            "messages": [{"role": "user", "content": message}],
            "attachments": attachments,
            "contents": [],
        }
        json_payload = json.dumps(payload, ensure_ascii=False)
        headers = {
            "content-type": "application/json",
            "x-neo-signature": helpers.crypto.sign_payload(json_payload),
        }
        r = requests.post(
            f"{self.base_url}/chat",
            impersonate="chrome136",
            headers=headers,
            data=json_payload,
            proxy=f"http://{random.choice(self.proxies)}" if self.proxies else None,
        )
        return helpers.parser.parse_response(r.text)
