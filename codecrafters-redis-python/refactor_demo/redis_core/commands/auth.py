from hashlib import sha256
from typing import List

from redis_core.commands.base import CommandHandler
from redis_core.context import RuntimeContext


class AuthHandler(CommandHandler):
    name = "AUTH"

    def __init__(self, ctx: RuntimeContext):
        self.ctx = ctx

    def execute(self, argv: List[str], client_id: int) -> bytes:
        if len(argv) not in {2, 3}:
            return b"-ERR wrong number of arguments for 'auth' command\r\n"

        user = "default" if len(argv) == 2 else argv[1]
        password = argv[1] if len(argv) == 2 else argv[2]

        if user != "default" or self.ctx.user_password_hash is None:
            return b"-WRONGPASS invalid username-password pair or user is disabled.\r\n"

        if sha256(password.encode()).hexdigest() != self.ctx.user_password_hash:
            return b"-WRONGPASS invalid username-password pair or user is disabled.\r\n"

        self.ctx.authenticated_users[client_id] = "default"
        return b"+OK\r\n"
