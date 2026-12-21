# Data Analysis and Findings

> **Simulated Engagement & Data Note:** Derived from `online-retail-dataset.csv` (UCI Online Retail dataset, December 2010 to 9 December 2011; 541,909 rows). Business rules align with `Scripts/generate_evidence.py`: cancellations are identified by `InvoiceNo` starting with `"C"`, and non-merchandise adjustment codes (`POST`, `D`, `M`, `BANK CHARGES`, `C2`, `DOT`, `CRUK`, `AMAZONFEE`, `B`, `PADS`, `S`) are excluded from merchandise revenue and product cancellation totals.

---

## 1. Executive Analytical Summary
* **14.8% of all orders are cancelled** (3,836 of 25,900 invoices), representing **£478,724.18** in reversed merchandise value alongside **£10,272,118.87** in valid-sale revenue.
* **Returning customers account for 94.5% of cancelled orders** (3,624 of 3,836) and experience a **17.4%** cancellation rateâ€”significantly higher than guest orders (**4.9%**) and one-order customers (**2.3%**).
* **Cancellation volume is heavily concentrated:** Just **two products** account for **155,489** cancelled units and **£245,949.24** in cancelled merchandise value, while the **top 10 cancelling customers** drive **67.2%** (£318,589.22) of all identified cancelled revenue.
* **Key diagnostic gap:** Because the dataset lacks cancellation reason codes and order-stage timestamps, the business can quantify *where* cancellations concentrate (segments, SKUs, accounts, countries) but must introduce structured reason capture to isolate preventable root causes.

---

## 2. Q1 â€” Headline Cancellation Baseline

| Cancelled Orders | All Orders | Cancellation Rate (%) | Cancelled Revenue (Excl. Adjustments) | Valid-Sale Revenue |
|---:|---:|---:|---:|---:|
| 3,836 | 25,900 | 14.8% | £478,724.18 | £10,272,118.87 |

* **Business Interpretation:** Nearly one in seven invoices results in a cancellation. While £478,724.18 reflects gross reversed merchandise lines rather than guaranteed net profit loss (some orders may be re-entered or restocked without loss), reducing preventable cancellations offers meaningful revenue protection.

---

## 3. Q2 â€” Monthly Cancellation Trend & Seasonality

| Year | Month | Cancelled Orders | All Orders | Cancelled Revenue (£) | Cancellation Rate (%) |
|---:|---:|---:|---:|---:|---:|
| 2010 | 12 | 326 | 2,025 | £17,607.86 | 16.1% |
| 2011 | 1 | 260 | 1,476 | £91,526.30 | 17.6% |
| 2011 | 2 | 219 | 1,393 | £8,375.87 | 15.7% |
| 2011 | 3 | 318 | 1,983 | £10,675.30 | 16.0% |
| 2011 | 4 | 240 | 1,744 | £33,316.91 | 13.8% |
| 2011 | 5 | 314 | 2,162 | £8,948.23 | 14.5% |
| 2011 | 6 | 329 | 2,012 | £13,760.84 | 16.4% |
| 2011 | 7 | 270 | 1,927 | £11,409.21 | 14.0% |
| 2011 | 8 | 278 | 1,737 | £22,929.52 | 16.0% |
| 2011 | 9 | 333 | 2,327 | £17,044.68 | 14.3% |
| 2011 | 10 | 362 | 2,637 | £43,992.16 | 13.7% |
| 2011 | 11 | 441 | 3,462 | £25,010.54 | 12.7% |
| 2011 | 12 | 146 | 1,015 | £174,126.76 | 14.4% |

* **Business Interpretation:**
  * **Volume vs. Rate:** Order cancellations peak in count during **November 2011** (441 cancelled orders), tracking peak Q4 trading, though November's cancellation *rate* (**12.7%**) is actually the lowest of the period.
  * **High-Rate Months:** **January 2011** (**17.6%**) and **June 2011** (**16.4%**) exhibit the highest monthly cancellation rates, showing that cancellation friction persists year-round.
  * **High-Value Reversals:** **December 2011** (partial month through 9 December) and **January 2011** show outsized cancelled revenue (£174,126.76 and £91,526.30, respectively), driven by large wholesale bulk order reversals.

---

## 4. Q3 â€” Cancellations by Customer Type

| Customer Type | Cancelled Orders | All Orders | Cancellation Rate (%) |
|---|---:|---:|---:|
| Returning | 3,624 | 20,877 | 17.4% |
| Guest | 182 | 3,710 | 4.9% |
| One-order customer | 30 | 1,313 | 2.3% |

* **Business Interpretation:** Returning accounts place 80.6% of all orders and generate **94.5% of all cancelled orders** (3,624 of 3,836), cancelling at a **17.4%** rate. In a wholesale-leaning giftware model, repeat buyers frequently amend, split, or re-book bulk ordersâ€”making account-level visibility and friction-free pre-dispatch confirmation essential so commercial relationships are not harmed.

---

## 5. Q4 â€” Top 10 Countries by Cancelled Orders

| Country | Cancelled Orders | All Orders | Cancellation Rate (%) |
|---|---:|---:|---:|
| United Kingdom | 3,372 | 23,494 | 14.4% |
| Germany | 146 | 603 | 24.2% |
| EIRE | 72 | 360 | 20.0% |
| France | 69 | 461 | 15.0% |
| Belgium | 21 | 119 | 17.6% |
| Switzerland | 20 | 74 | 27.0% |
| Italy | 17 | 55 | 30.9% |
| Spain | 15 | 105 | 14.3% |
| Portugal | 13 | 71 | 18.3% |
| Australia | 12 | 69 | 17.4% |

* **Business Interpretation:** The **United Kingdom** drives **87.9%** of cancelled order volume (3,372 orders) due to its dominant share of total business, while major European export marketsâ€”notably **Germany (24.2%)** and **EIRE (20.0%)**â€”experience noticeably higher cancellation rates that warrant reviewing cross-border lead times, shipping terms, and invoicing accuracy.

---

## 6. Q5 â€” Top 10 Products by Cancelled Units

| StockCode | Description | Cancelled Units | Cancelled Revenue (£) |
|---|---|---:|---:|
| 23843 | PAPER CRAFT , LITTLE BIRDIE | 80,995 | £168,469.60 |
| 23166 | MEDIUM CERAMIC TOP STORAGE JAR | 74,494 | £77,479.64 |
| 84347 | ROTATING SILVER ANGELS T-LIGHT HLDR | 9,376 | £321.60 |
| 21108 | FAIRY CAKE FLANNEL ASSORTED COLOUR | 3,150 | £6,591.42 |
| 20971 | PINK BLUE FELT CRAFT TRINKET BOX | 2,617 | £2,778.77 |
| 85123A | WHITE HANGING HEART T-LIGHT HOLDER | 2,578 | £6,624.30 |
| 21175 | GIN + TONIC DIET METAL SIGN | 2,030 | £3,775.33 |
| 22920 | HERB MARKER BASIL | 1,527 | £841.05 |
| 22273 | FELTCRAFT DOLL MOLLY | 1,447 | £3,512.65 |
| 47566B | TEA TIME PARTY BUNTING | 1,424 | £3,692.95 |

* **Business Interpretation:** Operations' hypothesis is strongly supportedâ€”cancellations are heavily skewed toward a tiny number of SKUs. Two items (`23843` and `23166`) represent **£245,949.24** in cancelled merchandise value (**51.4%** of all cancelled merchandise revenue), indicating large bulk order reversals or order-entry/fulfilment anomalies on specific lines.

---

## 7. Q6 â€” Customer Concentration of Cancelled Revenue

| Top 10 Cancelled Revenue (£) | All Identified Cancelled Revenue (£) | Top 10 Share (%) |
|---:|---:|---:|
| £318,589.22 | £474,403.33 | 67.2% |

* **Business Interpretation:** Among identified customers (`CustomerID IS NOT NULL`), **67.2%** of cancelled revenue sits with just **10 accounts** (and £474,403.33 out of £478,724.18â€”or **99.1%**â€”of cancelled merchandise revenue belongs to identified customers rather than guest orders). Account-level outreach and pre-dispatch confirmation on top wholesale accounts can address the majority of financial exposure without slowing down routine orders.

---

## 8. Key Analytical Takeaways for Solution Design
1. **Focus first on returning wholesale accounts and bulk orders:** Because 94.5% of cancelled orders and 99.1% of cancelled merchandise revenue come from identified returning customersâ€”with 67.2% concentrated in the top 10 accountsâ€”pre-dispatch confirmation on high-value/high-quantity orders will yield far higher ROI than adding friction to small guest orders.
2. **Mandate structured cancellation reason codes:** Without reason codes, the business cannot tell whether top-SKU reversals (`23843`, `23166`) stemmed from stock shortages, pricing/quantity entry errors, or customer cancellations.
3. **Separate metric definitions in reporting:** Keep adjustment lines (`POST`, `M`, `BANK CHARGES`, etc.) explicitly separated from merchandise revenue, and distinguish order-count cancellation rate (14.8%) from revenue-value cancellation share (~4.5% of gross merchandise value).

**Next Deliverable:** `04_as_is_and_to_be_gap_analysis.md` (As-Is Process, To-Be Process, and Gap Analysis).