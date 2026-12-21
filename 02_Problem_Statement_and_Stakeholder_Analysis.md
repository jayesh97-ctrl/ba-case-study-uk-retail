# Problem Statement and Stakeholder Analysis

> **Simulated Engagement:** This case study uses the public UCI Online Retail dataset (December 2010 to 9 December 2011). Stakeholder roles, interview notes, and target KPIs are illustrative for Business Analysis practice. Baseline metrics come from the dataset and the companion Power BI report in [sql-powerbi-retail-pipeline](https://github.com/jayesh97-ctrl/sql-powerbi-retail-pipeline).

---

## 1. Business Context
A UK-based online retailer sells all-occasion giftware, primarily to wholesale and repeat trade buyers. Roughly 85% of revenue originates in the United Kingdom, sales volume peaks in November ahead of the holiday season, and returning customers generate the majority of revenue.

---

## 2. Problem Statement
**14.8% of all orders are cancelled**, yet current reporting only shows *that* cancellations occurred and not *why* they happened or *at which stage* of the order lifecycle they occurred. 

Two structural data gaps prevent the business from taking targeted corrective action:
1. **No cancellation reason codes:** Cancellation records carry no structured reason field, leaving Operations, Customer Service, and Finance unable to distinguish preventable errors (e.g., fulfilment delays, stock discrepancies, order-entry mistakes) from customer-driven changes of mind.
2. **Incomplete customer traceability:** Approximately **14.3% of orders** (representing **14.8% of revenue**) are guest transactions with no linked Customer ID, preventing account teams from tracking whether cancellations affect repeat buyers or one-off shoppers.

**Core Business Need:** Reduce preventable revenue lost to cancellations without adding friction for high-value returning customers, while establishing standardized data capture and reporting to monitor cancellation drivers.

---

## 3. Baseline Evidence Summary
The table below consolidates existing metrics from the companion reporting pipeline alongside queries defined in `Scripts/generate_evidence.py`:

| Metric / Dimension | Baseline Value | Data Source |
|---|---|---|
| **Valid-Sale Revenue** | £10,258,969.74 | Power BI Overview (`Q1`) |
| **Total Orders** | ~20,000 | Power BI Overview (`Q1`) |
| **Average Order Value (AOV)** | £518.81 | Power BI Overview |
| **Overall Order Cancellation Rate** | 14.8% | Power BI Overview (`Q1`) |
| **Guest Orders (No Customer ID)** | 14.3% of orders (14.8% of revenue) | Power BI Customers |
| **Returning-Customer Revenue** | £8,302,520.65 | Power BI Customers |
| **Total Cancelled Revenue (Excl. Adjustments)** | £478,724.18 | `Scripts/generate_evidence.py` (`Q1`) |
| **Monthly Cancellation Peak / Seasonality** | Highest volume in Nov 2011 (441 orders, 12.7%); highest rate in Jan 2011 (17.6%); highest cancelled revenue in Dec 2011 (£174,126.76, partial month) | `Scripts/generate_evidence.py` (`Q2`) |
| **Cancellation Rate by Customer Type** | Returning: 17.4% (3,624 / 20,877); Guest: 4.9% (182 / 3,710); One-order customer: 2.3% (30 / 1,313) | `Scripts/generate_evidence.py` (`Q3`) |
| **Top Regions & Countries by Cancellations** | United Kingdom (3,372; 14.4%), Germany (146; 24.2%), EIRE (72; 20.0%), France (69; 15.0%) | `Scripts/generate_evidence.py` (`Q4`) |
| **Top 10 Cancelled Products (Units & Value)** | `23843` (80,995 units / £168,469.60) and `23166` (74,494 units / £77,479.64) lead by a wide margin | `Scripts/generate_evidence.py` (`Q5`) |
| **Top 10 Cancelling Customers Share** | 67.2% (£318,589.22 of £474,403.33 identified cancelled merchandise revenue) | `Scripts/generate_evidence.py` (`Q6`) |

---

## 4. Objectives and Proposed Success Metrics
The targets below are proposed baselines to be validated with business and finance stakeholders:

| Business Objective | KPI / Metric | Current Baseline | Proposed Target |
|---|---|---|---|
| **Reduce overall order cancellations** | Order Cancellation Rate (`Cancelled Orders / All Orders`) | 14.8% | â‰¤ 10.0% within 12 months |
| **Recover preventable lost revenue** | Cancelled Revenue (excluding postage/fee adjustments) | *[Q1 baseline]* | Reduce by 25% |
| **Diagnose root causes of cancellations** | Reason-Code Capture Rate (`Cancellations with Valid Reason / Total Cancellations`) | 0% (not captured) | â‰¥ 95% |
| **Protect repeat wholesale/retail accounts** | Returning-Customer Cancellation Rate | *[Q3 baseline]* | At or below overall cancellation rate |
| **Improve customer-level traceability** | Guest Order Share (`Orders without Customer ID / All Orders`) | 14.3% | â‰¤ 10.0% |

---

## 5. Scope Boundaries

### In Scope
* Historical cancellation analysis across time, product, geography, and customer segments (`Q1`â€“`Q6`).
* Stakeholder mapping and illustrative elicitation notes.
* As-Is and To-Be order cancellation and reporting process maps.
* Gap analysis, Business Requirements Document (BRD), MoSCoW-prioritised user stories, acceptance criteria, and Requirements Traceability Matrix (RTM).
* Power BI dashboard enhancements and UAT scenarios for cancellation monitoring.

### Out of Scope
* Live deployment or configuration inside a real retailer's ERP/e-commerce platform.
* Inferring historical cancellation reasons where no reason data was recorded.
* Quantifying exact operational handling or restocking costs (cost data is unavailable).
* Recommending inventory replenishment levels (stock-on-hand data is unavailable).
* Changing product pricing or new-customer acquisition strategy.

---

## 6. Assumptions, Constraints, and Data Limitations
* **Simulated Context:** Stakeholder personas, interview summaries, and target thresholds are simulated to demonstrate BA methodology.
* **Cancellation Identification Rule:** Cancelled transactions are identified by invoice numbers prefixed with `"C"` and negative item quantities.
* **Excluded Adjustment Lines:** Non-merchandise adjustment records (such as postage, bank charges, and manual fees) are excluded from valid-sale and cancelled-revenue totals.
* **Partial Final Month:** Transaction records end on **9 December 2011**, making December 2011 an incomplete month for trend comparisons.
* **Financial Interpretation Caveat:** Cancelled transaction values represent gross reversed order lines and must not be treated automatically as 100% recoverable net profit.
* **Operational & Budget Constraints:** Process improvements must work within existing order-handling tools with **zero new software budget**, minimal extra handling time per Customer Service call, and no disruption to month-end Finance close.

---

## 7. Stakeholder Analysis

| Stakeholder | Interest | Influence | Core Needs | Key Concerns | Engagement Approach |
|---|---|---|---|---|---|
| **Head of Operations** | High | High | Fewer wasted pick, pack, and return cycles; visibility into pre- vs. post-dispatch cancellations | Extra verification steps slowing warehouse dispatch | 1-on-1 discovery interview; To-Be workflow review |
| **Customer Service Manager** | High | Medium | Simple, structured cancellation logging and reason codes | Long forms increasing average call-handling time | Discovery interview; UAT feedback on dropdown UI |
| **Finance Manager** | High | High | Single agreed definition of valid-sale vs. cancelled revenue for accurate forecasting | Distorted revenue figures and delays to month-end reporting | Interview; formal sign-off on KPI definitions |
| **Sales / Account Manager (Wholesale)** | Medium | Medium | Early alerts when repeat or high-value accounts cancel orders | Alienating key wholesale buyers with rigid rules | Briefing & dashboard review |
| **Reporting / IT Owner** | Medium | Medium | Clear data definitions for new fields (reason code, order stage) and pipeline updates | Unclear requirements or breaking existing ETL pipelines | Technical working sessions |

---

## 8. Illustrative Stakeholder Interview Notes
> *Note: These summaries are simulated to frame realistic requirements, hypotheses, and constraints.*

* **Head of Operations:**
  * *Focus:* Wants to know where in the fulfilment lifecycle cancellations happen and whether a small subset of SKUs drives most reversals.
  * *Constraint:* Zero budget for new warehouse or ERP software this year; any pre-dispatch check must use existing order queues.
* **Customer Service Manager:**
  * *Focus:* Currently, agents process `"C"` credit notes without recording why the customer cancelled. Needs a concise, standardised dropdown (5â€“7 options) at cancellation entry.
  * *Constraint:* Agents handle high call volumes and cannot complete multi-field free-text forms.
* **Finance Manager:**
  * *Focus:* Needs strict alignment on how `"C"` invoices, guest orders, and adjustment lines are treated so executive dashboards reconcile with month-end ledgers.
  * *Constraint:* Reporting changes must not delay month-end close schedules.
* **Sales / Account Manager (Wholesale):**
  * *Focus:* Repeat buyers drive the bulk of revenue (£8.30M); wants visibility into repeat-account cancellations so account managers can follow up proactively.
  * *Constraint:* Checkout or account-ID improvements must not block urgent wholesale orders.

---

## 9. Analytical Questions Driving Next Steps
1. **Seasonality (`Q2`):** Do cancellation rates spike during peak Q4 trading (Octoberâ€“November) or remain steady year-round?
2. **Customer Segments (`Q3`):** Do returning customers cancel at a lower or higher rate than guest and one-order buyers?
3. **Product & Geographic Concentration (`Q4`â€“`Q6`):** Are cancellations concentrated in specific SKUs, countries, or top accounts?

---

**Next Deliverable:** `03_Data_Analysis_and_Findings.md`.