from pathlib import Path
import pandas as pd


def locate_csv() -> Path:
    """Locate online-retail-dataset.csv from either repo root or scripts/."""
    candidates = [
        Path("online-retail-dataset.csv"),
        Path("data/online-retail-dataset.csv"),
        Path(__file__).resolve().parent.parent / "online-retail-dataset.csv",
        Path(__file__).resolve().parent.parent / "data" / "online-retail-dataset.csv",
    ]
    for path in candidates:
        if path.exists():
            return path
    raise FileNotFoundError(
        "Could not find 'online-retail-dataset.csv'. Place it in the project root or data/ folder."
    )


def main() -> None:
    csv_path = locate_csv()
    df = pd.read_csv(csv_path)
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # Business-rule flags aligned with Scripts/generate_evidence.py
    df["is_cancelled"] = df["InvoiceNo"].astype(str).str.startswith("C").astype(int)
    df["line_revenue"] = df["Quantity"] * df["UnitPrice"]

    adjustment_codes = {
        "POST", "D", "M", "BANK CHARGES", "C2", "DOT",
        "CRUK", "AMAZONFEE", "B", "PADS", "S",
    }
    df["is_adjustment_line"] = (
        df["StockCode"].astype(str).str.upper().isin(adjustment_codes).astype(int)
    )
    df["is_valid_sale_line"] = (
        (df["is_cancelled"] == 0)
        & (df["is_adjustment_line"] == 0)
        & (df["Quantity"] > 0)
        & (df["UnitPrice"] > 0)
    ).astype(int)

    # Q1. Headline: cancellation rate, cancelled revenue and valid revenue
    cancelled_orders = df.loc[df["is_cancelled"] == 1, "InvoiceNo"].nunique()
    all_orders = df["InvoiceNo"].nunique()
    q1 = pd.DataFrame([{
        "cancelled_orders": cancelled_orders,
        "all_orders": all_orders,
        "cancellation_rate_pct": round(100.0 * cancelled_orders / all_orders, 1),
        "cancelled_revenue": round(
            float(df.loc[(df["is_cancelled"] == 1) & (df["is_adjustment_line"] == 0), "line_revenue"].abs().sum()),
            2,
        ),
        "valid_revenue": round(
            float(df.loc[df["is_valid_sale_line"] == 1, "line_revenue"].sum()),
            2,
        ),
    }])

    # Q2. Cancellations by month
    df["year"] = df["InvoiceDate"].dt.year
    df["month"] = df["InvoiceDate"].dt.month
    q2 = (
        df.groupby(["year", "month"], as_index=False)
        .agg(
            cancelled_orders=("InvoiceNo", lambda s: s[df.loc[s.index, "is_cancelled"] == 1].nunique()),
            all_orders=("InvoiceNo", "nunique"),
            cancelled_revenue=(
                "line_revenue",
                lambda s: s[(df.loc[s.index, "is_cancelled"] == 1) & (df.loc[s.index, "is_adjustment_line"] == 0)].abs().sum(),
            ),
        )
    )
    q2["cancellation_rate_pct"] = (100.0 * q2["cancelled_orders"] / q2["all_orders"]).round(1)
    q2["cancelled_revenue"] = q2["cancelled_revenue"].round(2)

    # Q3. Cancellations by customer type (Guest, One-order customer, Returning)
    cust_orders = df[df["CustomerID"].notna()].groupby("CustomerID")["InvoiceNo"].nunique()
    returning_customers = set(cust_orders[cust_orders > 1].index)

    order_level = df.groupby("InvoiceNo", as_index=False).agg(
        is_guest=("CustomerID", lambda s: int(s.isna().all())),
        customer_id=("CustomerID", "first"),
        is_cancelled=("is_cancelled", "max"),
    )

    def classify_customer(row: pd.Series) -> str:
        if row["is_guest"] == 1:
            return "Guest"
        if row["customer_id"] in returning_customers:
            return "Returning"
        return "One-order customer"

    order_level["customer_type"] = order_level.apply(classify_customer, axis=1)
    q3 = (
        order_level.groupby("customer_type", as_index=False)
        .agg(
            cancelled_orders=("is_cancelled", lambda s: int((s == 1).sum())),
            all_orders=("is_cancelled", "count"),
        )
    )
    q3["cancellation_rate_pct"] = (100.0 * q3["cancelled_orders"] / q3["all_orders"]).round(1)

    # Q4. Top 10 countries by cancelled orders
    q4 = (
        df.groupby("Country", as_index=False)
        .agg(
            cancelled_orders=("InvoiceNo", lambda s: s[df.loc[s.index, "is_cancelled"] == 1].nunique()),
            all_orders=("InvoiceNo", "nunique"),
        )
    )
    q4["cancellation_rate_pct"] = (100.0 * q4["cancelled_orders"] / q4["all_orders"]).round(1)
    q4 = q4.sort_values("cancelled_orders", ascending=False).head(10)

    # Q5. Top 10 products by cancelled units
    q5 = (
        df[(df["is_cancelled"] == 1) & (df["is_adjustment_line"] == 0)]
        .groupby(["StockCode", "Description"], as_index=False)
        .agg(
            cancelled_units=("Quantity", lambda s: int(s.abs().sum())),
            cancelled_revenue=("line_revenue", lambda s: round(float(s.abs().sum()), 2)),
        )
        .sort_values("cancelled_units", ascending=False)
        .head(10)
    )

    # Q6. Concentration: share of cancelled revenue from top 10 identified customers
    by_cust = (
        df[(df["is_cancelled"] == 1) & (df["is_adjustment_line"] == 0) & (df["CustomerID"].notna())]
        .groupby("CustomerID", as_index=False)["line_revenue"]
        .apply(lambda s: s.abs().sum())
        .rename(columns={"line_revenue": "cancelled_revenue"})
        .sort_values("cancelled_revenue", ascending=False)
        .reset_index(drop=True)
    )
    by_cust["rn"] = by_cust.index + 1
    top10_rev = round(float(by_cust.loc[by_cust["rn"] <= 10, "cancelled_revenue"].sum()), 2)
    all_id_rev = round(float(by_cust["cancelled_revenue"].sum()), 2)
    q6 = pd.DataFrame([{
        "top10_cancelled_revenue": top10_rev,
        "all_identified_cancelled_revenue": all_id_rev,
        "top10_share_pct": round(100.0 * top10_rev / all_id_rev, 1),
    }])

    sections = [
        ("Q1: Headline", q1),
        ("Q2: Monthly", q2),
        ("Q3: Customer Type", q3),
        ("Q4: Top 10 Countries", q4),
        ("Q5: Top 10 Products", q5),
        ("Q6: Top 10 Customer Concentration", q6),
    ]

    output_blocks = []
    for title, table in sections:
        block = f"--- {title} ---\n{table.to_string(index=False)}"
        print(f"\n{block}")
        output_blocks.append(block)

    out_file = Path("q1_to_q6_summary.txt")
    out_file.write_text("\n\n".join(output_blocks) + "\n", encoding="utf-8")
    print(f"\nSaved summary to {out_file.resolve()}")


if __name__ == "__main__":
    main()