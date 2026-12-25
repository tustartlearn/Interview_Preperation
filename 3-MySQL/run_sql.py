"""Run SQL statements from a .sql file using Python's built-in sqlite3."""

import sqlite3
import sys
from pathlib import Path


def split_sql_statements(sql_text: str) -> list[str]:
    """Split a SQL script into individual statements using sqlite3.complete_statement."""
    statements: list[str] = []
    buffer = ""
    for line in sql_text.splitlines(keepends=True):
        buffer += line
        if sqlite3.complete_statement(buffer):
            stripped = buffer.strip()
            if stripped:
                statements.append(stripped)
            buffer = ""
    if buffer.strip():
        statements.append(buffer.strip())
    return statements


def format_table(headers: list[str], rows: list[tuple]) -> str:
    """Format query results as an ASCII table."""
    str_rows = [[str(cell) if cell is not None else "NULL" for cell in row] for row in rows]
    widths = [len(h) for h in headers]
    for row in str_rows:
        for i, cell in enumerate(row):
            widths[i] = max(widths[i], len(cell))

    sep = "+-" + "-+-".join("-" * w for w in widths) + "-+"
    header_line = "| " + " | ".join(h.ljust(widths[i]) for i, h in enumerate(headers)) + " |"
    lines = [sep, header_line, sep]
    for row in str_rows:
        lines.append("| " + " | ".join(row[i].ljust(widths[i]) for i in range(len(headers))) + " |")
    lines.append(sep)
    return "\n".join(lines)


def run_sql_file(sql_path: Path, db_path: Path) -> None:
    """Execute every SQL statement in sql_path against db_path and print results."""
    if not sql_path.exists():
        print(f"Error: SQL file not found: {sql_path}")
        sys.exit(1)

    sql_text = sql_path.read_text(encoding="utf-8")
    statements = split_sql_statements(sql_text)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    query_num = 0
    try:
        for stmt in statements:
            # Skip comment-only blocks
            non_comment_lines = [
                ln for ln in stmt.splitlines() if ln.strip() and not ln.strip().startswith("--")
            ]
            if not non_comment_lines:
                continue

            cursor.execute(stmt)
            if cursor.description is not None:
                query_num += 1
                headers = [col[0] for col in cursor.description]
                rows = cursor.fetchall()
                preview = non_comment_lines[0].strip()
                print(f"\n--- Result #{query_num}: {preview} ---")
                if rows:
                    print(format_table(headers, rows))
                else:
                    print("(0 rows returned)")
        conn.commit()
    except sqlite3.Error as exc:
        print(f"\nSQL Error: {exc}")
        sys.exit(1)
    finally:
        conn.close()


if __name__ == "__main__":
    base_dir = Path(__file__).parent
    target_sql = Path(sys.argv[1]) if len(sys.argv) > 1 else base_dir / "practice.sql"
    db_file = base_dir / "practice.db"
    run_sql_file(target_sql, db_file)
