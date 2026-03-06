from typing import List, Tuple


def parse_resp_array(buffer: bytes) -> Tuple[List[str], bytes]:
    # Demo only: intentionally incomplete parser shape.
    # Real parser should support partial buffers and robust validation.
    _ = buffer
    raise NotImplementedError
