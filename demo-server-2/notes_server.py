import sqlite3
from pathlib import Path

from mcp.server import MCPServer

mcp = MCPServer("notes")

DB = Path(__file__).parent / "notes.db"


def run_sql(sql: str, values: tuple = ()) -> list:
    db = sqlite3.connect(DB)                        # open the database
    try:
        rows = db.execute(sql, values).fetchall()   # run one command
        db.commit()                                 # save any changes
        return rows
    finally:
        db.close()                                  # always close it


run_sql("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, text TEXT)")


@mcp.tool()
def query_notes(sql: str) -> list[str]:
    """Run a SQL query on the notes table (columns: id, text)."""
    return [str(row) for row in run_sql(sql)]


@mcp.tool()
def add_note(text: str) -> str:
    """Save a new note."""
    run_sql("INSERT INTO notes (text) VALUES (?)", (text,))
    return f"Saved note: {text}"


if __name__ == "__main__":
    mcp.run()