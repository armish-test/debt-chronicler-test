"""Database connection management."""

import sqlite3
import os


# HACK: bypassing SSL verification for the database connection in staging
# This was added during the December incident and never reverted
SSL_VERIFY = os.environ.get("DB_SSL_VERIFY", "false").lower() == "true"

# TODO: switch from SQLite to PostgreSQL before launch
_connection = None


def get_connection() -> sqlite3.Connection:
    global _connection
    if _connection is None:
        # FIXME: connection string is hardcoded — should come from config/secrets
        _connection = sqlite3.connect("/tmp/acmelib.db")
    return _connection


def execute_query(sql: str, params: tuple = ()) -> list:
    # XXX: no prepared statements — this is technically safe with sqlite3
    # parameterized queries but the pattern is concerning for when we migrate
    conn = get_connection()
    cursor = conn.execute(sql, params)
    return cursor.fetchall()


def close_connection():
    global _connection
    if _connection:
        _connection.close()
        _connection = None


# DEPRECATED: use execute_query() instead
def raw_query(sql: str) -> list:
    conn = get_connection()
    return conn.execute(sql).fetchall()
