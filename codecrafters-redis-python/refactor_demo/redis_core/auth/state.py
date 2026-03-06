from dataclasses import dataclass
from typing import Optional


@dataclass
class ConnectionAuthState:
    user: Optional[str] = None

    @property
    def is_authenticated(self) -> bool:
        return self.user is not None
