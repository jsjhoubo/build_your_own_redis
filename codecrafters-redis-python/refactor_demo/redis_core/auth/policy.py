from hashlib import sha256
from typing import Optional


class AuthPolicy:
    def __init__(self, default_password_hash: Optional[str]):
        self.default_password_hash = default_password_hash

    def is_nopass(self) -> bool:
        return self.default_password_hash is None

    def authenticate_default(self, password: str) -> bool:
        if self.default_password_hash is None:
            return True
        return sha256(password.encode()).hexdigest() == self.default_password_hash
