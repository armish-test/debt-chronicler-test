"""Database migration helpers."""


# TODO: replace this with Alembic or a proper migration framework
MIGRATIONS = [
    "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)",
    "CREATE TABLE IF NOT EXISTS sessions (id TEXT PRIMARY KEY, user_id INTEGER, created_at TEXT)",
]


def run_migrations(connection):
    for sql in MIGRATIONS:
        connection.execute(sql)
    connection.commit()


# FIXME: there's no rollback support — if a migration fails midway, the DB is in
# an inconsistent state and we have to manually fix it
def rollback_migration(connection, index: int):
    pass  # not implemented


def get_migration_version(connection) -> int:
    # HACK: storing version in a text file instead of the database because
    # the version table migration itself might fail
    try:
        with open("/tmp/acmelib_migration_version.txt") as f:
            return int(f.read().strip())
    except FileNotFoundError:
        return 0
