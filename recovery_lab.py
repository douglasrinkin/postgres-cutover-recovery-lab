"""Run hypothetical replay estimates and an in-memory rollback drill."""

from contextlib import closing
from math import isfinite
from pathlib import Path
import sqlite3


def hours_to_clear(backlog_gib, replay_gib_per_hour, generated_gib_per_hour):
    measurements = (backlog_gib, replay_gib_per_hour, generated_gib_per_hour)
    if any(not isfinite(value) or value < 0 for value in measurements):
        raise ValueError("Backlog and rates must be finite and nonnegative.")
    if backlog_gib == 0:
        return 0.0
    net_replay = replay_gib_per_hour - generated_gib_per_hour
    if net_replay <= 0:
        return None
    return backlog_gib / net_replay


def run_sql_drill(filename):
    exercise = Path(__file__).with_name(filename)
    with closing(sqlite3.connect(":memory:", isolation_level=None)) as database:
        statement = ""
        for line in exercise.read_text(encoding="utf-8").splitlines(keepends=True):
            statement += line
            if not sqlite3.complete_statement(statement):
                continue
            result = database.execute(statement)
            statement = ""
            if result.description is not None:
                columns = [column[0] for column in result.description]
                print(" | ".join(columns))
                for row in result:
                    print(" | ".join(str(value) for value in row))
        if statement.strip():
            raise ValueError(f"Incomplete statement in {exercise.name}")


def main():
    print("Summary of standby replay estimates")
    scenarios = (
        ("Writes continue", 90, 30),
        ("Complete write freeze", 90, 0),
        ("Write freeze with residual WAL", 90, 10),
        ("Replay only keeps pace with new WAL", 30, 30),
    )
    for label, replay, generated in scenarios:
        hours = hours_to_clear(360, replay, generated)
        estimate = "backlog does not shrink" if hours is None else f"{hours:g} hours"
        print(f"{label}: {estimate}")

    print("\nRollback reconciliation")
    run_sql_drill("rollback_reconciliation.sql")

    print("\nRestored order amounts")
    run_sql_drill("rollback_amounts.sql")


if __name__ == "__main__":
    main()
