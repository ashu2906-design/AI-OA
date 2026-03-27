# Assumptions

1. Platform transactions are recorded immediately at payment/refund time.
2. Bank settlements normally occur with 1-2 day lag.
3. Clean data has one settlement per transaction_id.
4. Reconciliation key is transaction_id.
5. Month-end check compares transaction month against earliest settlement month.
6. Amounts are represented to 2 decimal places.
