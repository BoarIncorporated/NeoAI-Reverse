import time
import base64
import binascii

from typing import Optional

from .constants import DEFAULT_DELIMITER


def _crc32(data: str) -> int:
    return binascii.crc32(data.encode("utf-8")) & 0xFFFFFFFF


def sign_payload(payload: str, delimiter: Optional[str] = None) -> str:
    delimiter = delimiter or DEFAULT_DELIMITER
    crc_value = _crc32(payload)
    timestamp = int(time.time())
    return base64.b64encode(
        f"{crc_value}{delimiter}{timestamp}".encode("utf-8")
    ).decode("utf-8")
