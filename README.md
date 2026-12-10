# PostgreSQL Cutover and Recovery Lab

Worked exercises by Douglas Rinkin for teams rehearsing a database cutover. Estimate standby catch-up, reconcile restored records, time verified application recovery, and test what happens when recovery retries an event. The exercises use hypothetical inputs and synthetic data.

## Run the lab

Use Python 3.10 or later from the repository directory. It needs only the standard library. The reconciliation drill runs in an in-memory SQLite database.

```sh
python recovery_lab.py
python restore_timeline.py
```

## Interpret the output

- **Catch-up.** A standby starts 360 GiB behind and replays 90 GiB per hour. At 30 GiB per hour of new WAL it needs six hours. A complete write freeze gives four hours. If background activity still generates 10 GiB per hour of WAL, catch-up takes four and a half hours. [Watch the 45-second catch-up demonstration](https://douglasrinkin.com/douglas-rinkin-replica-catch-up-demo/). An unchanged backlog means the forecast has no finite completion time at the observed rates.
- **Rollback.** The restored and expected tables show the same two orders and the same total of 19,500 cents. Comparing rows reveals an unexpected order `103` and a missing order `104`. After replaying the two known changes, reconciliation reports zero differences.
- **Restored amounts.** Both tables contain the same three IDs and total 22,500 cents. Comparing each amount by order ID reveals that the restored values on orders `101` and `102` were swapped. [Read the worked example](restored-order-verification.md) or [watch the 45-second demonstration](https://douglasrinkin.com/douglas-rinkin-database-recovery-demo/).

- **Timed restore.** The database accepts connections 42 minutes after the outage. The application completes its first verified transaction after 68 minutes, missing its 60-minute target. The verified recovery point is two minutes behind the last source commit, within the five-minute target.

In a real rehearsal, take source and standby measurements from the same replication stream and interval. Verify the intended checkpoint and the application workflow before reopening writes. Use the database engine and transaction records for the workload being recovered.

## Compare the recovery deadline in Python and Java

The companion example starts an outage before midnight and verifies an application transaction 45 minutes and 30 seconds later. Both implementations keep the extra seconds when comparing the result with a 45-minute target.

```sh
python examples/python-java/recovery_window.py
java examples/python-java/RecoveryWindow.java
```

The Java version uses the Java 21 source-file launcher. [Read the walkthrough by Douglas Rinkin](https://douglasrinkin.com/douglas-rinkin-python-java-recovery-time/).

Use the repeated-hour fixture to see how the UTC offsets affect the measured duration.

```sh
python examples/python-java/recovery_window.py --clock-rollback
java examples/python-java/RecoveryWindow.java --clock-rollback
```

Both versions report 2,700 seconds and meet the 45-minute target exactly. [Watch the repeated-hour example](https://douglasrinkin.com/douglas-rinkin-recovery-clock-rollback-demo/).

## Compare recovery schedules and retry an event

```sh
python examples/recovery_schedule.py
python examples/replay_adjustment.py
```

- **Schedule.** Independent database and identity restores finish in parallel. The verified order finishes at minute 40, compared with minute 58 if the same tasks run sequentially. [Watch the scheduling walkthrough](https://douglasrinkin.com/douglas-rinkin-recovery-critical-path-demo/).
- **Retry.** Both attempts use the same event ID. The first adds 500 cents to order 101. The second leaves the restored total at 10,500 cents. [Watch the replay walkthrough](https://douglasrinkin.com/douglas-rinkin-recovery-replay-demo/).

The retry fixture uses the default Python SQLite transaction handling. If you adapt the code to run in SQLite autocommit mode, put both writes inside one explicit transaction. [Python SQLite transaction control](https://docs.python.org/3/library/sqlite3.html#transaction-control)

## Worksheets and references

- [Estimate replication catch-up before a cutover](https://douglasrinkin.com/douglas-rinkin-replication-catch-up/)
- [Cloud cutover rollback worksheet](https://douglasrinkin.com/douglas-rinkin-cloud-cutover-rollback-worksheet/)
- [Time a full disaster recovery drill](https://douglasrinkin.com/douglas-rinkin-disaster-recovery-testing/)
- [PostgreSQL statistics for replication](https://www.postgresql.org/docs/18/monitoring-stats.html#MONITORING-PG-STAT-REPLICATION-VIEW)
