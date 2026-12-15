# Business Requirements Document (BRD): Order Cancellation Reduction & Reporting

> **Project:** Understanding and Reducing Order Cancellations — UK Online Retail Case Study  
> **Status:** Draft for Stakeholder Review & Sign-Off  
> **Linked Artifacts:** `02_problem_and_stakeholders.md` | `03_data_analysis_and_findings.md` | `04_as_is_to_be_and_gap_analysis.md`

---

## 1. Document Purpose & Scope

### 1.1 Purpose
This Business Requirements Document (BRD) defines the functional, data, reporting, and non-functional requirements needed to reduce preventable order cancellations (baseline **14.8%**), capture structured cancellation root causes, protect repeat wholesale accounts (baseline **17.4%** cancellation rate), and establish governed cancellation reporting.

### 1.2 Scope Boundaries
* **In Scope:**
  * Mandatory cancellation reason code and automatic order-lifecycle stage capture on `"C"` cancellation/credit invoices.
  * Pre-pick order confirmation triggers for high-risk orders (high unit quantity, high line/order value, top-cancelling SKUs, or key export orders).
  * Lightweight account-linking prompt for guest orders (`CustomerID IS NULL`) without blocking checkout.
  * Standardized data model and Power BI reporting views separating valid merchandise sales, merchandise cancellations, and non-merchandise adjustments.
* **Out of Scope:**
  * Live ERP/e-commerce production deployment outside this simulated case study.
  * Automated warehouse inventory replenishment or stock-level forecasting (stock data unavailable).
  * Changes to product pricing or new-customer acquisition campaigns.

---

## 2. Business Objectives & Success Metrics

| Objective ID | Business Objective | KPI / Metric | Baseline | Target |
|---|---|---|---|---|
| **BO-01** | Reduce overall cancellation rate | Order Cancellation Rate (`Cancelled Orders / All Orders`) | 14.8% | ≤ 10.0% within 12 months |
| **BO-02** | Recover preventable lost revenue | Cancelled Merchandise Revenue (excl. adjustments) | £478,724.18 | Reduce by 25% |
| **BO-03** | Capture structured cancellation drivers | Reason-Code Capture Rate (`Cancellations with Reason / Total Cancellations`) | 0.0% | ≥ 95.0% |
| **BO-04** | Protect repeat account retention | Returning-Customer Cancellation Rate | 17.4% | At or below overall rate |
| **BO-05** | Improve customer traceability | Guest Order Share (`Orders without CustomerID / All Orders`) | 14.3% | ≤ 10.0% |

---

## 3. Core Business Rules

* **BR-01 (Cancellation Identification):** An order/invoice line is classified as a cancellation when `InvoiceNo` begins with `"C"` (case-insensitive) and carries a negative quantity.
* **BR-02 (Non-Merchandise Adjustment Exclusion):** Stock codes representing postage, fees, discounts, or manual adjustments (`POST`, `D`, `M`, `BANK CHARGES`, `C2`, `DOT`, `CRUK`, `AMAZONFEE`, `B`, `PADS`, `S`) must be flagged as `is_adjustment_line = 1` and excluded from product cancellation unit/revenue rankings and valid merchandise revenue.
* **BR-03 (Valid Merchandise Sale Definition):** A line item is a valid merchandise sale only when `is_cancelled = 0`, `is_adjustment_line = 0`, `Quantity > 0`, and `UnitPrice > 0`.
* **BR-04 (Customer Segment Classification):**
  * **Guest:** All lines on the invoice have `CustomerID IS NULL`.
  * **Returning:** Linked `CustomerID` has more than 1 unique invoice across the dataset.
  * **One-order customer:** Linked `CustomerID` has exactly 1 unique invoice across the dataset.
* **BR-05 (Mandatory Reason & Stage on Cancellation):** No `"C"` cancellation/credit transaction may be finalized without a valid `cancellation_reason_code` and a system-recorded `order_stage_at_cancel` (`Pre-Pick`, `Post-Pack / Pre-Dispatch`, or `Post-Dispatch / Return`).
* **BR-06 (Pre-Pick Risk Hold):** Orders meeting high-risk criteria (e.g., unit quantity above threshold, line/order value above threshold, or high-cancellation SKUs such as `23843` and `23166`) pause prior to warehouse picking for buyer/account confirmation within a defined SLA, while routine orders proceed immediately.

---

## 4. Functional Requirements

| Req ID | Priority | Requirement Description | Linked Gap / Objective | Acceptance Criteria |
|---|---|---|---|---|
| **FR-01** | **Must Have** | Provide a concise, standardized dropdown of **Cancellation Reason Codes** at the point of creating a `"C"` cancellation invoice. | `GAP-01` / `BO-03` | System blocks saving a `"C"` invoice if `cancellation_reason_code` is blank; dropdown includes clear categories (e.g., *Customer Change of Mind*, *Order Entry / Qty Error*, *Stock / Lead Time Issue*, *Shipping / Export Issue*, *Duplicate / Pricing Adjustment*, *Other*). |
| **FR-02** | **Must Have** | Automatically capture and store `order_stage_at_cancel` (`Pre-Pick`, `Post-Pack / Pre-Dispatch`, `Post-Dispatch / Return`) and `cancelled_at_timestamp` when a cancellation is processed. | `GAP-02` / `BO-01`, `BO-02` | Every new `"C"` cancellation record automatically populates its lifecycle stage based on order status at cancellation time without manual typing. |
| **FR-03** | **Must Have** | Flag high-risk orders (high unit quantity, high order value, or watch-list SKUs) for a **Pre-Pick Confirmation Check** before releasing to warehouse picking. | `GAP-03` / `BO-01`, `BO-02`, `BO-04` | Flagged orders route to confirmation hold before pick-list release; unflagged standard orders bypass the hold with zero added latency. |
| **FR-04** | **Should Have** | Display a non-blocking **Account Sign-In / Link Prompt** during guest checkout and post-order confirmation to encourage `CustomerID` association. | `GAP-05` / `BO-05` | Guest checkout still completes smoothly if declined, and linked orders record a valid `CustomerID`. |
| **FR-05** | **Must Have** | Publish standardized SQL/semantic views and Power BI visuals showing cancellation rate, cancelled merchandise revenue, reason-code breakdown, order stage, top products/countries, and top-account concentration. | `GAP-06` / `BO-01`–`BO-05` | Dashboard figures reconcile with documented SQL/Python business rules and separate adjustment lines from product cancellations. |
| **FR-06** | **Should Have** | Generate a weekly exception summary highlighting top-cancelling repeat accounts and high-cancellation export markets (e.g., Germany, EIRE). | `GAP-04` / `BO-04` | Weekly report/view lists repeat accounts exceeding cancellation thresholds and export markets above baseline cancellation rate. |

---

## 5. Non-Functional Requirements (NFRs)

| Req ID | Category | Priority | Requirement Specification |
|---|---|---|---|
| **NFR-01** | **Usability & Speed** | **Must Have** | Selecting a cancellation reason code must add **≤ 15 seconds** of handling time per cancellation transaction and require no multi-page form. |
| **NFR-02** | **Budget & Architecture** | **Must Have** | Solution must operate within existing order-management, database, and BI tooling with **£0 new software licensing cost**. |
| **NFR-03** | **Data Integrity & Auditability** | **Must Have** | Cancellation reason codes and order-stage fields must enforce referential/domain validation and retain auditability for historical reconciliation. |
| **NFR-04** | **Reporting Performance & Close** | **Must Have** | Daily/weekly refresh of cancellation views and Power BI visuals must complete without delaying month-end financial close schedules. |

---

## 6. Stakeholder Sign-Off Matrix

| Stakeholder Role | Responsibility in Sign-Off | Sign-Off Status |
|---|---|---|
| **Head of Operations** | Approves Pre-Pick confirmation triggers, order-stage definitions, and warehouse SLA | Pending Review |
| **Customer Service Manager** | Approves reason-code dropdown list and call-handling workflow (`NFR-01`) | Pending Review |
| **Finance Manager** | Approves `BR-01`–`BR-03` metric definitions, adjustment exclusions, and month-end alignment | Pending Review |
| **Sales / Account Manager (Wholesale)** | Approves repeat-account alert thresholds and buyer confirmation messaging | Pending Review |
| **Reporting / IT Owner** | Confirms schema feasibility, field constraints, and BI refresh compatibility | Pending Review |