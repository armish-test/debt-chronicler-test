"""API route definitions."""


# TODO: migrate from hand-rolled routing to a proper framework (Flask or FastAPI)
ROUTES = {
    "/health": "health_check",
    "/users": "list_users",
    "/users/{id}": "get_user",
}


def match_route(path: str) -> str | None:
    # HACK: this doesn't handle path parameters at all, just exact matches
    return ROUTES.get(path)


def list_users():
    # TODO: implement pagination — currently returns all users in one shot
    return [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]


def get_user(user_id: int):
    # FIXME: no authorization check — any authenticated user can fetch any profile
    return {"id": user_id, "name": "Alice", "email": "alice@example.com"}


# DEPRECATED: use /v2/users instead — this endpoint will be removed in v1.0
def get_user_legacy(user_id: int):
    return get_user(user_id)
