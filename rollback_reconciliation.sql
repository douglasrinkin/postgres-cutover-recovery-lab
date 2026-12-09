-- SQLite exercise with synthetic data. Run against an in-memory database.
-- The expected rows represent the target's committed state at the agreed cutoff.
CREATE TABLE restored_orders (
    order_id INTEGER PRIMARY KEY,
    amount_cents INTEGER NOT NULL
);

CREATE TABLE expected_orders (
    order_id INTEGER PRIMARY KEY,
    amount_cents INTEGER NOT NULL
);

INSERT INTO restored_orders VALUES (101, 12000), (103, 7500);
INSERT INTO expected_orders SELECT order_id, amount_cents FROM restored_orders;

BEGIN;
DELETE FROM expected_orders WHERE order_id = 103;
INSERT INTO expected_orders VALUES (104, 7500);
COMMIT;

-- Both copies show two orders and 19,500 cents.
SELECT 'restored' AS snapshot, COUNT(*) AS orders, SUM(amount_cents) AS total_cents
FROM restored_orders
UNION ALL
SELECT 'expected', COUNT(*), SUM(amount_cents) FROM expected_orders;

CREATE TEMP VIEW reconciliation_differences AS
WITH missing AS (
    SELECT order_id, amount_cents FROM expected_orders
    EXCEPT
    SELECT order_id, amount_cents FROM restored_orders
),
unexpected AS (
    SELECT order_id, amount_cents FROM restored_orders
    EXCEPT
    SELECT order_id, amount_cents FROM expected_orders
)
SELECT 'missing from restore' AS mismatch, order_id, amount_cents FROM missing
UNION ALL
SELECT 'unexpected in restore', order_id, amount_cents FROM unexpected;

-- The incorrect restore unexpectedly contains 103 and is missing 104.
SELECT mismatch, order_id, amount_cents
FROM reconciliation_differences
ORDER BY order_id;

-- Replay the two known committed changes in this disposable exercise.
BEGIN;
DELETE FROM restored_orders WHERE order_id = 103;
INSERT INTO restored_orders VALUES (104, 7500);
COMMIT;

SELECT COUNT(*) AS differences_after_replay FROM reconciliation_differences;
