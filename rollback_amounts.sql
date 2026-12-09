-- The expected rows describe committed data at the recovery point.
CREATE TABLE expected_orders (
    order_id INTEGER PRIMARY KEY,
    amount_cents INTEGER NOT NULL
);

CREATE TABLE restored_orders (
    order_id INTEGER PRIMARY KEY,
    amount_cents INTEGER NOT NULL
);

INSERT INTO expected_orders VALUES (101, 12000), (102, 7500), (103, 3000);
INSERT INTO restored_orders VALUES (101, 7500), (102, 12000), (103, 3000);

SELECT 'restored' AS snapshot, COUNT(*) AS orders, SUM(amount_cents) AS total_cents
FROM restored_orders
UNION ALL
SELECT 'expected', COUNT(*), SUM(amount_cents) FROM expected_orders;

-- Run the missing and unexpected order checks from the first drill as well.
SELECT expected.order_id,
       expected.amount_cents AS expected_cents,
       restored.amount_cents AS restored_cents
FROM expected_orders AS expected
JOIN restored_orders AS restored ON restored.order_id = expected.order_id
WHERE expected.amount_cents <> restored.amount_cents
ORDER BY expected.order_id;
