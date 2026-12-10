from datetime import datetime, timedelta, timezone
import sys


def main() -> None:
    if sys.argv[1:] == ["--clock-rollback"]:
        outage_time, verified_time = "2026-11-01T01:30:00-06:00", "2026-11-01T01:15:00-07:00"
    elif len(sys.argv) == 1:
        outage_time, verified_time = "2026-12-01T23:40:00+00:00", "2026-12-02T00:25:30+00:00"
    else:
        sys.exit("Usage: python recovery_window.py [--clock-rollback]")

    outage = datetime.fromisoformat(outage_time).astimezone(timezone.utc)
    verified = datetime.fromisoformat(verified_time).astimezone(timezone.utc)
    target = timedelta(minutes=45)
    elapsed = verified - outage
    meets_target = elapsed <= target

    print(f"Elapsed seconds: {elapsed // timedelta(seconds=1)}")
    print(f"Target seconds: {target // timedelta(seconds=1)}")
    print(f"Meets target: {'yes' if meets_target else 'no'}")


if __name__ == "__main__":
    main()
