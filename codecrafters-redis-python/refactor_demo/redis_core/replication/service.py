import secrets


class ReplicationService:
    def __init__(self) -> None:
        self.master_replid = secrets.token_hex(20)
        self.master_repl_offset = 0

    def fullresync_header(self) -> bytes:
        return f"+FULLRESYNC {self.master_replid} {self.master_repl_offset}\r\n".encode()

    def can_continue(self, requested_replid: str, requested_offset: int) -> bool:
        return (
            requested_replid == self.master_replid
            and requested_offset == self.master_repl_offset
        )
