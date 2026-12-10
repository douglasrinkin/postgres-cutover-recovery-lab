# Verify Order Amounts After a Database Restore

Douglas Rinkin

A restored order table can have the right total, the right number of rows, and the right IDs while individual customers still see the wrong amounts. Check the values attached to each business key before reopening writes.

## Reproduce the mismatch

Run this from the repository directory with Python 3.10 or later. The last section runs the [SQLite fixture](rollback_amounts.sql) against synthetic orders.

```sh
python recovery_lab.py
```

| Order | Expected cents | Restored cents |
| --- | ---: | ---: |
| 101 | 12,000 | 7,500 |
| 102 | 7,500 | 12,000 |
| 103 | 3,000 | 3,000 |

Both snapshots contain three orders and total 22,500 cents. The query joins the two snapshots on `order_id` and compares `amount_cents`. Orders 101 and 102 appear in the output. Order 103 serves as an unchanged control.

[Watch the 45-second demonstration and read the transcript](https://douglasrinkin.com/douglas-rinkin-database-recovery-demo/).

## Include the check in a rehearsal

Take the expected snapshot at the same cutoff you use for the restore. Check for missing or unexpected IDs before comparing the values on matching rows. The inner join in this example only sees IDs present in both snapshots. If your application supports multiple currencies, include currency in the comparison and group totals by currency.

Keep the mismatched IDs and both values in the recovery evidence. After replaying the verified changes, rerun both checks before testing a complete application transaction.

Claude assisted with the synthetic fixture design. The SQL and command output were tested locally.
