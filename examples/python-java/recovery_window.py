from datetime import datetime, timedelta, timezone


def main() -> None:
    outage = datetime.fromisoformat("2026-12-01T23:40:00+00:00").astimezone(timezone.utc)
    verified = datetime.fromisoformat("2026-12-02T00:25:30+00:00").astimezone(timezone.utc)
    target = timedelta(minutes=45)
    elapsed = verified - outage
    meets_target = elapsed <= target

    print(f"Elapsed seconds: {elapsed // timedelta(seconds=1)}")
    print(f"Target seconds: {target // timedelta(seconds=1)}")
    print(f"Meets target: {'yes' if meets_target else 'no'}")


if __name__ == "__main__":
    main()
