from typing import Iterable


def encode_bulk(value: str) -> bytes:
    payload = value.encode()
    return f"${len(payload)}\r\n".encode() + payload + b"\r\n"


def encode_array(values: Iterable[str]) -> bytes:
    values = list(values)
    out = f"*{len(values)}\r\n".encode()
    for v in values:
        out += encode_bulk(v)
    return out
