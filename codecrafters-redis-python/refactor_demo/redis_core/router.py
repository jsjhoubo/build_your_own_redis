from typing import Dict, List

from redis_core.commands.base import CommandHandler


class CommandRouter:
    def __init__(self, handlers: Dict[str, CommandHandler]):
        self.handlers = handlers

    def dispatch(self, argv: List[str], client_id: int) -> bytes:
        if not argv:
            return b"-ERR empty command\r\n"

        command_name = argv[0].upper()
        handler = self.handlers.get(command_name)
        if handler is None:
            return b"-ERR unknown command\r\n"

        return handler.execute(argv, client_id)
