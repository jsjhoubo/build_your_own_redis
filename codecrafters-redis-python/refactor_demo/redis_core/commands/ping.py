from typing import List

from redis_core.commands.base import CommandHandler


class PingHandler(CommandHandler):
    name = "PING"

    def execute(self, argv: List[str], client_id: int) -> bytes:
        _ = client_id
        if len(argv) != 1:
            return b"-ERR wrong number of arguments for 'ping' command\r\n"
        return b"+PONG\r\n"
