from contextlib import closing
import sqlite3


def setup(db):
    db.executescript(
        """
        CREATE TABLE orders (id INTEGER PRIMARY KEY, total_cents INTEGER NOT NULL);
        CREATE TABLE replayed_events (
            event_id TEXT PRIMARY KEY NOT NULL,
            order_id INTEGER NOT NULL,
            delta_cents INTEGER NOT NULL
        );
        INSERT INTO orders VALUES (101, 10000);
        """
    )


def replay_adjustment(db, event_id, order_id, delta_cents):
    with db:
        inserted = db.execute(
            """
            INSERT INTO replayed_events VALUES (?, ?, ?)
            ON CONFLICT (event_id) DO NOTHING
            """,
            (event_id, order_id, delta_cents),
        )
        if inserted.rowcount == 0:
            previous = db.execute(
                "SELECT order_id, delta_cents FROM replayed_events WHERE event_id = ?",
                (event_id,),
            ).fetchone()
            if tuple(previous) != (order_id, delta_cents):
                raise ValueError("Replay key already belongs to a different adjustment.")
            return False

        adjusted = db.execute(
            "UPDATE orders SET total_cents = total_cents + ? WHERE id = ?",
            (delta_cents, order_id),
        )
        if adjusted.rowcount != 1:
            raise ValueError("The restored order is missing.")
    return True


def main():
    with closing(sqlite3.connect(":memory:")) as db:
        setup(db)
        adjustment = ("source-event-17", 101, 500)
        for attempt in ("First delivery", "Retry"):
            applied = replay_adjustment(db, *adjustment)
            total = db.execute("SELECT total_cents FROM orders WHERE id = 101").fetchone()[0]
            action = "applied" if applied else "already applied"
            print(f"{attempt}: {action}. Order 101 total: {total} cents.")


if __name__ == "__main__":
    main()
