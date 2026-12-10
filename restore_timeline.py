"""Measure the example recovery timeline using hypothetical UTC timestamps."""

from datetime import datetime, timedelta, timezone


def at_utc(hour, minute):
    return datetime(2026, 1, 1, hour, minute, tzinfo=timezone.utc)


def minutes_between(start, end):
    return (end - start) / timedelta(minutes=1)


def main():
    outage = at_utc(9, 0)
    database_ready = at_utc(9, 42)
    app_verified = at_utc(10, 8)
    last_source_commit = outage
    recovered_through = at_utc(8, 58)
    rto_target = 60
    rpo_target = 5

    database_elapsed = minutes_between(outage, database_ready)
    app_elapsed = minutes_between(outage, app_verified)
    readiness_gap = minutes_between(database_ready, app_verified)
    recovery_point_gap = minutes_between(recovered_through, last_source_commit)
    rto_result = "PASS" if app_elapsed <= rto_target else "MISS"
    rpo_result = "PASS" if recovery_point_gap <= rpo_target else "MISS"

    print(f"Outage: {outage:%H:%M} UTC")
    print(f"Database accepts connections: {database_ready:%H:%M} UTC")
    print(f"Verified application workflow: {app_verified:%H:%M} UTC")
    print(f"Recovered through: {recovered_through:%H:%M} UTC")
    print(f"Database ready: {database_elapsed:g} minutes")
    print(f"Application ready: {app_elapsed:g} minutes")
    print(f"Gap after database readiness: {readiness_gap:g} minutes")
    print(f"RTO: {app_elapsed:g} minutes / {rto_target}-minute target ({rto_result})")
    print(f"RPO: {recovery_point_gap:g} minutes / {rpo_target}-minute target ({rpo_result})")


if __name__ == "__main__":
    main()
