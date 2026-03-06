# Redis Refactor Demo (Architecture Blueprint)

This folder is a teaching/demo scaffold. It does **not** replace your current implementation.

## Goal
Split a large `main.py` into composable modules with clear responsibilities and testable boundaries.

## Recommended Design Patterns
- Command Pattern: Map Redis commands to isolated handler classes.
- Strategy Pattern: Authentication policy and replication behavior variants.
- State Pattern: Connection auth state (authenticated / unauthenticated).
- Factory Pattern: Build command handlers and shared services.
- Repository Pattern: Encapsulate storage access and type checks.
- Observer Pattern: Pub/Sub notifications and replication propagation hooks.

## Suggested Target Structure
```text
redis_core/
  app.py                  # Application composition root
  context.py              # Shared runtime dependencies
  router.py               # Command routing + dispatch
  commands/
    base.py               # Command interface
    ping.py               # PING
    auth.py               # AUTH
    acl.py                # ACL subcommands
    set_get.py            # SET/GET
  auth/
    state.py              # Connection auth state
    policy.py             # Authentication strategy
  protocol/
    resp_parser.py        # RESP decoding
    resp_encoder.py       # RESP encoding
  replication/
    service.py            # PSYNC/FULLRESYNC/offset tracking
```

## High-level Responsibilities
- `app.py`: socket event loop only.
- `router.py`: validate auth, pick handler, execute command.
- `commands/*`: business logic per command group.
- `auth/*`: who is logged in, who can execute what.
- `protocol/*`: protocol details only, no business logic.
- `replication/*`: replication state + propagation logic.

## Migration Strategy (Incremental)
1. Extract RESP parser/encoder first.
2. Extract command router with command registry.
3. Move stateless commands (`PING`, `ECHO`) into handlers.
4. Move auth and ACL into `auth/` + dedicated handlers.
5. Move replication into service object.
6. Keep running `codecrafters test` after each step.

## Why this works
- Easier unit testing per module.
- Lower risk when adding new stages.
- Clear boundaries reduce accidental regressions.
