from abc import ABC, abstractmethod
from typing import List


class CommandHandler(ABC):
    name: str

    @abstractmethod
    def execute(self, argv: List[str], client_id: int) -> bytes:
        raise NotImplementedError
