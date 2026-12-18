"""Export the SQLite schema and public space rows for the course submission."""

from argparse import ArgumentParser
from contextlib import closing
from pathlib import Path
import sqlite3


PUBLIC_TABLES = ("spaces_floor", "spaces_room")
SCHEMA_ORDER = {"table": 0, "index": 1, "view": 2, "trigger": 3}


def export_database(database: Path, output: Path) -> None:
    if not database.is_file():
        raise ValueError(f"找不到資料庫：{database}")
    if database.resolve() == output.resolve():
        raise ValueError("請選擇與來源資料庫不同的輸出檔案。")

    with closing(sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True)) as source:
        source.execute("BEGIN")
        schema = source.execute(
            """
            SELECT type, name, sql
            FROM sqlite_schema
            WHERE type IN ('table', 'index', 'view', 'trigger')
              AND name NOT LIKE 'sqlite_%' AND sql IS NOT NULL
            """
        ).fetchall()
        tables = {name for kind, name, _ in schema if kind == "table"}
        missing = set(PUBLIC_TABLES) - tables
        if missing:
            raise ValueError(f"資料庫缺少管院資料表：{', '.join(sorted(missing))}")

        with closing(sqlite3.connect(":memory:")) as export:
            ordered = sorted(schema, key=lambda item: SCHEMA_ORDER[item[0]])
            for kind, _, statement in ordered:
                if kind == "table":
                    export.execute(statement)

            for table in PUBLIC_TABLES:
                # Table names come from the fixed allowlist above.
                rows = source.execute(f'SELECT * FROM "{table}" ORDER BY rowid')
                placeholders = ", ".join("?" for _ in rows.description)
                export.executemany(f'INSERT INTO "{table}" VALUES ({placeholders})', rows)

            for kind, _, statement in ordered:
                if kind != "table":
                    export.execute(statement)
            export.commit()

            with output.open("x", encoding="utf-8", newline="\n") as file:
                file.write("-- NCNU Space: database schema and classroom/floor records only.\n")
                for statement in export.iterdump():
                    file.write(statement)
                    file.write("\n")


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, default=Path("db.sqlite3"))
    parser.add_argument("--output", type=Path, default=Path("ncnu-space.sql"))
    args = parser.parse_args()
    try:
        export_database(args.database, args.output)
    except (OSError, ValueError, sqlite3.Error) as error:
        parser.exit(1, f"匯出失敗：{error}\n")
    print(f"SQL 已匯出：{args.output.resolve()}")


if __name__ == "__main__":
    main()
