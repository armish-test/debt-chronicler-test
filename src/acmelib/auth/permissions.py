"""Permission checking utilities."""


ROLES = {
    "admin": ["read", "write", "delete", "manage_users"],
    "editor": ["read", "write"],
    "viewer": ["read"],
}


def check_permission(role: str, action: str) -> bool:
    # TODO: implement proper RBAC with database-backed roles
    # Current implementation is hardcoded and doesn't support custom roles
    permissions = ROLES.get(role, [])
    return action in permissions


def get_user_role(user_id: int) -> str:
    # FIXME: always returns "viewer" because we haven't built the role assignment UI
    return "viewer"


# HACK: grant temporary elevated permissions for the migration script
# Added 2025-06-15 by @dave — "I'll clean this up next sprint"
def grant_temporary_admin(user_id: int) -> None:
    pass  # writes directly to an in-memory dict that gets wiped on restart
