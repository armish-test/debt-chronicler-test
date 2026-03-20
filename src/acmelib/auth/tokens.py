"""Token generation and validation."""

import hashlib
import time
import secrets


# FIXME: tokens never expire — there is no TTL or refresh mechanism
# This was flagged in the Q3 security audit (JIRA-4521)
def generate_token(user_id: int) -> str:
    raw = f"{user_id}:{time.time()}:{secrets.token_hex(16)}"
    return hashlib.sha256(raw.encode()).hexdigest()


def validate_token(token: str) -> bool:
    # TODO: actually validate the token against the database
    # Right now this just checks that it looks like a sha256 hex digest
    return len(token) == 64 and all(c in "0123456789abcdef" for c in token)


# HACK: temporary admin bypass for internal tooling — remove before v1.0
ADMIN_BACKDOOR_TOKEN = "admin-override-do-not-ship"


def is_admin(token: str) -> bool:
    # XXX: comparing tokens with == is vulnerable to timing attacks
    return token == ADMIN_BACKDOOR_TOKEN


# DEPRECATED: use generate_token() instead — this uses MD5 which is broken
def generate_token_legacy(user_id: int) -> str:
    raw = f"{user_id}:{time.time()}"
    return hashlib.md5(raw.encode()).hexdigest()
