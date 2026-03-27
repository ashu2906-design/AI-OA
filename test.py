import pandas as pd
from payments_settlement_simulation import (
    simulate_payments_and_settlements,
    reconcile_transactions_and_settlements,
)


def test_full_system():
    tx, st = simulate_payments_and_settlements()
    summary, details = reconcile_transactions_and_settlements(tx, st)

    assert summary["duplicate_settlement_count"] >= 1, "Duplicate not detected"
    assert summary["orphan_settlement_count"] >= 1, "Orphan not detected"
    assert summary["cross_month_settlement_count"] >= 1, "Delayed settlement not detected"
    assert summary["amount_mismatch_count"] >= 1, "Amount mismatch not detected"

    print("✅ Full system test passed")


def test_duplicate_detection():
    tx = pd.DataFrame([
        {"transaction_id": "TXN1", "amount": 100, "timestamp": "2025-01-01", "type": "payment"}
    ])

    st = pd.DataFrame([
        {"settlement_id": "S1", "transaction_id": "TXN1", "settled_amount": 100, "settlement_date": "2025-01-02"},
        {"settlement_id": "S2", "transaction_id": "TXN1", "settled_amount": 100, "settlement_date": "2025-01-02"},
    ])

    summary, _ = reconcile_transactions_and_settlements(tx, st)

    assert summary["duplicate_settlement_count"] == 1
    print("✅ Duplicate test passed")


def test_orphan_detection():
    tx = pd.DataFrame(columns=["transaction_id", "amount", "timestamp", "type"])

    st = pd.DataFrame([
        {"settlement_id": "S1", "transaction_id": "TXN999", "settled_amount": 50, "settlement_date": "2025-01-02"}
    ])

    summary, _ = reconcile_transactions_and_settlements(tx, st)

    assert summary["orphan_settlement_count"] == 1
    print("✅ Orphan test passed")


def test_rounding_detection():
    tx = pd.DataFrame([
        {"transaction_id": "TXN1", "amount": 100.00, "timestamp": "2025-01-01", "type": "payment"}
    ])

    st = pd.DataFrame([
        {"settlement_id": "S1", "transaction_id": "TXN1", "settled_amount": 100.01, "settlement_date": "2025-01-02"}
    ])

    summary, _ = reconcile_transactions_and_settlements(tx, st)

    assert summary["amount_mismatch_count"] == 1
    print("✅ Rounding test passed")


if __name__ == "__main__":
    test_full_system()
    test_duplicate_detection()
    test_orphan_detection()
    test_rounding_detection()