# PostgreSQL Cutover and Recovery Lab

Three short exercises by Douglas Rinkin for teams rehearsing a database cutover. Estimate when a standby can finish replay, then reconcile the restored record set and verify the amounts attached to each order. The exercises use hypothetical inputs and synthetic data.

## Run the lab

Use Python 3.10 or later from the repository directory. It needs only the standard library. The reconciliation drill runs in an in-memory SQLite database.

```sh
python recovery_lab.py
```

## Interpret the output

- **Catch-up.** A standby starts 360 GiB behind and replays 90 GiB per hour. At 30 GiB per hour of new WAL it needs six hours. A complete write freeze gives four hours. If background activity still generates 10 GiB per hour of WAL, catch-up takes four and a half hours. [Watch the 45-second catch-up demonstration](https://douglasrinkin.com/douglas-rinkin-replica-catch-up-demo/). An unchanged backlog means the forecast has no finite completion time at the observed rates.
- **Rollback.** The restored and expected tables show the same two orders and the same total of 19,500 cents. Comparing rows reveals an unexpected order `103` and a missing order `104`. After replaying the two known changes, reconciliation reports zero differences.
- **Restored amounts.** Both tables contain the same three IDs and total 22,500 cents. Comparing each amount by order ID reveals that the restored values on orders `101` and `102` were swapped. [Read the worked example](restored-order-verification.md) or [watch the 45-second demonstration](https://douglasrinkin.com/douglas-rinkin-database-recovery-demo/).

In a real rehearsal, take source and standby measurements from the same replication stream and interval. Verify the intended checkpoint and the application workflow before reopening writes. Use the database engine and transaction records for the workload being recovered.

## Worksheets and references

- [Estimate replication catch-up before a cutover](https://douglasrinkin.com/douglas-rinkin-replication-catch-up/)
- [Cloud cutover rollback worksheet](https://douglasrinkin.com/douglas-rinkin-cloud-cutover-rollback-worksheet/)
- [Time a full disaster recovery drill](https://douglasrinkin.com/douglas-rinkin-disaster-recovery-testing/)
- [PostgreSQL statistics for replication](https://www.postgresql.org/docs/18/monitoring-stats.html#MONITORING-PG-STAT-REPLICATION-VIEW)
