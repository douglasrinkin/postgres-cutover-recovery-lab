# PostgreSQL Cutover and Recovery Lab

Two short exercises by Douglas Rinkin for teams rehearsing a database cutover. The catch-up exercise estimates when a standby can finish replay. The rollback drill verifies that the restored data contains the expected records. Both use hypothetical inputs and synthetic data.

## Run the lab

Use Python 3.10 or later from the repository directory. It needs only the standard library. The reconciliation drill runs in an in-memory SQLite database.

```sh
python recovery_lab.py
```

## Interpret the output

- **Catch-up.** A standby starts 360 GiB behind and replays 90 GiB per hour. At 30 GiB per hour of new WAL it needs six hours. A complete write freeze gives four hours. If background activity still generates 10 GiB per hour of WAL, catch-up takes four and a half hours. An unchanged backlog means the forecast has no finite completion time at the observed rates.
- **Rollback.** The restored and expected tables show the same two orders and the same total of 19,500 cents. Comparing rows reveals an unexpected order `103` and a missing order `104`. After replaying the two known changes, reconciliation reports zero differences.

In a real rehearsal, take source and standby measurements from the same replication stream and interval. Verify the intended checkpoint and the application workflow before reopening writes. Use the database engine and transaction records for the workload being recovered.

## Worksheets and references

- [Estimate replication catch-up before a cutover](https://douglasrinkin.com/douglas-rinkin-replication-catch-up/)
- [Cloud cutover rollback worksheet](https://douglasrinkin.com/douglas-rinkin-cloud-cutover-rollback-worksheet/)
- [Time a full disaster recovery drill](https://douglasrinkin.com/douglas-rinkin-disaster-recovery-testing/)
- [PostgreSQL statistics for replication](https://www.postgresql.org/docs/18/monitoring-stats.html#MONITORING-PG-STAT-REPLICATION-VIEW)
