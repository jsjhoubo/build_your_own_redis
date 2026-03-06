from dataclasses import dataclass, field
from typing import Dict, Optional, Set


@dataclass
class RuntimeContext:
    # Simplified shared state for demo purposes.
    storage: Dict[str, str] = field(default_factory=dict)
    user_password_hash: Optional[str] = None
    authenticated_users: Dict[int, Optional[str]] = field(default_factory=dict)
    replica_connections: Set[int] = field(default_factory=set)
    master_replid: str = "<generated-at-startup>"
    master_repl_offset: int = 0
