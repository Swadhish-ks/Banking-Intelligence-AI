
def get_transaction_summary(df):

    total = len(df)
    fraud_count = int((df["Class"] == 1).sum())
    normal_count = int((df["Class"] == 0).sum())

    fraud_rate = fraud_count / total * 100 if total else 0

    return {
        "total_transactions": total,
        "fraud_transactions": fraud_count,
        "normal_transactions": normal_count,
        "fraud_rate_percent": round(fraud_rate, 4),
        "total_transaction_amount": round(
            float(df["Amount"].sum()), 2
        ),
        "average_transaction_amount": round(
            float(df["Amount"].mean()), 2
        ),
        "average_fraud_amount": round(
            float(df.loc[df["Class"] == 1, "Amount"].mean())
            if fraud_count else 0, 2
        )
    }


def get_largest_fraud_transactions(df, limit=10):

    fraud_df = df[df["Class"] == 1]

    return fraud_df.nlargest(limit, "Amount")[
        ["Time", "Amount", "Class"]
    ]
