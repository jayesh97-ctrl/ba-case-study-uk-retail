# User Stories, Acceptance Criteria & Requirements Traceability Matrix (RTM)

> **Project:** Understanding and Reducing Order Cancellations — UK Online Retail Case Study  
> **Linked Artifacts:** `02_problem_and_stakeholders.md` | `03_data_analysis_and_findings.md` | `04_as_is_to_be_and_gap_analysis.md` | `05_business_requirements_document.md`

---

## 1. MoSCoW Prioritization Guide

* **Must Have (M):** Critical to launch; without these, core root-cause visibility, pre-pick risk protection, or governed KPI reporting fails.
* **Should Have (S):** High-value improvements that strengthen customer traceability or proactive account/export management without blocking initial release.
* **Could Have (C):** Desirable enhancements for future iterations once core workflows and reporting stabilize.
* **Won't Have (W — This Release):** Explicitly excluded from the current release (e.g., live external ERP deployment, automated stock replenishment, or pricing changes).

---

## 2. User Stories & Acceptance Criteria

### US-01 — Mandatory Cancellation Reason Code on Credit Invoices (`Must Have`)
> **As a** Customer Service / Order Operations handler,  
> **I want** to select a standardized cancellation reason code from a short dropdown when creating a `"C"` cancellation/credit invoice,  
> **So that** every cancellation is categorized consistently without slowing down call handling.

**Acceptance Criteria:**
* **Given** a user initiates a `"C"` cancellation/credit invoice for an order or line item,  
  **When** the cancellation entry screen is displayed,  
  **Then** a mandatory reason-code dropdown is presented with concise, mutually clear options (e.g., *Customer Change of Mind*, *Order Entry / Qty Error*, *Stock / Lead Time Issue*, *Export / Shipping Issue*, *Duplicate / Pricing Adjustment*, *Other*).
* **Given** the user attempts to save or post the `"C"` invoice without selecting a reason code,  
  **When** validation runs,  
  **Then** the transaction is blocked and a clear prompt highlights the required reason-code field.
* **Given** a user selects a reason code on a standard cancellation,  
  **When** completing the entry,  
  **Then** the selection takes **≤ 15 seconds** and requires no multi-page form.

---

### US-02 — Automatic Order Lifecycle Stage & Timestamp Capture (`Must Have`)
> **As a** Head of Operations,  
> **I want** the system to automatically stamp the order's lifecycle stage (`Pre-Pick`, `Post-Pack / Pre-Dispatch`, or `Post-Dispatch / Return`) and timestamp when a `"C"` cancellation is recorded,  
> **So that** I can distinguish preventable pre-dispatch cancellations from post-dispatch returns.

**Acceptance Criteria:**
* **Given** an order is still in the queue prior to warehouse picking,  
  **When** a `"C"` cancellation invoice is processed,  
  **Then** the cancellation record automatically stores `order_stage_at_cancel = Pre-Pick` and a cancellation timestamp.
* **Given** an order has progressed to packed/pre-dispatch or dispatched/return status,  
  **When** a `"C"` cancellation/credit is processed,  
  **Then** the corresponding stage (`Post-Pack / Pre-Dispatch` or `Post-Dispatch / Return`) is recorded automatically without manual free-text entry.

---

### US-03 — Pre-Pick Confirmation Check for High-Risk Orders (`Must Have`)
> **As a** Wholesale / Order Operations coordinator,  
> **I want** orders that exceed high-risk quantity/value thresholds or include high-cancellation SKUs (such as `23843` and `23166`) to pause for pre-pick confirmation before warehouse picking starts,  
> **So that** erroneous or unconfirmed bulk orders are caught before pick/pack waste occurs.

**Acceptance Criteria:**
* **Given** a newly placed order triggers configured high-risk rules (high unit quantity, high order/line value, or watch-list SKU),  
  **When** the order enters the fulfilment pipeline,  
  **Then** it is placed on a **Pre-Pick Confirmation Hold** and routed for buyer/account confirmation prior to warehouse pick release.
* **Given** a standard order does **not** trigger high-risk thresholds,  
  **When** the order is placed,  
  **Then** it bypasses the hold and moves straight to the warehouse pick queue with zero added delay.
* **Given** a held high-risk order is amended or cancelled prior to picking,  
  **When** the change is recorded,  
  **Then** no warehouse pick/pack work is initiated for the cancelled quantity.

---

### US-04 — Governed Cancellation & Revenue Reporting in BI (`Must Have`)
> **As a** Finance Manager and Business Analyst,  
> **I want** reporting views and Power BI visuals to separate valid merchandise sales, merchandise cancellations, and non-merchandise adjustments (`POST`, `D`, `M`, `BANK CHARGES`, etc.),  
> **So that** leadership and month-end finance reviews rely on a single, consistent set of KPIs.

**Acceptance Criteria:**
* **Given** raw order/invoice records containing `"C"` cancellations and adjustment stock codes,  
  **When** the reporting data model refreshes,  
  **Then** `is_cancelled`, `is_adjustment_line`, and `is_valid_sale_line` flags apply consistently across KPIs (`Order Cancellation Rate`, `Cancelled Merchandise Revenue`, `Valid-Sale Revenue`, and segment/SKU/country breakdowns).
* **Given** non-merchandise adjustment lines exist in the data,  
  **When** viewing product cancellation rankings or valid merchandise revenue,  
  **Then** adjustment fees are excluded from merchandise totals and documented clearly in report definitions.
* **Given** the scheduled BI refresh runs,  
  **When** month-end financial close is underway,  
  **Then** data refresh completes reliably without delaying month-end reporting schedules.

---

### US-05 — Lightweight Account-Linking Prompt for Guest Orders (`Should Have`)
> **As a** Sales / Account Manager,  
> **I want** guest buyers (`CustomerID IS NULL`) to see a simple, optional prompt to sign in or link an account during or right after checkout,  
> **So that** we improve customer traceability (moving guest order share from **14.3%** toward **≤ 10.0%**) without hurting checkout conversion.

**Acceptance Criteria:**
* **Given** a customer checks out without being signed into an existing `CustomerID`,  
  **When** reaching checkout or order confirmation,  
  **Then** a non-blocking option to sign in or associate an account is shown.
* **Given** the buyer chooses to proceed as a guest,  
  **When** completing the order,  
  **Then** the order still completes smoothly with no mandatory account barrier.

---

### US-06 — Weekly Exception View for Top Accounts & Export Markets (`Should Have`)
> **As a** Wholesale Account Manager,  
> **I want** a weekly exception summary highlighting repeat accounts with high cancellation value and export markets with elevated cancellation rates (such as Germany and EIRE),  
> **So that** I can proactively follow up with key buyers and flag cross-border friction early.

**Acceptance Criteria:**
* **Given** weekly reporting data is updated,  
  **When** viewing the exception summary,  
  **Then** top-cancelling identified accounts and countries exceeding baseline cancellation rates are surfaced with order counts, cancellation rates, and reversed merchandise values.

---

### US-07 — Automated Root-Cause Anomaly Alert (`Could Have`)
> **As a** Business Analyst,  
> **I want** an automated alert when a single SKU, reason code, or country spikes above its rolling baseline,  
> **So that** emerging issues are investigated quickly rather than waiting for monthly reviews.

**Acceptance Criteria:**
* **Given** a daily/weekly pipeline run completes,  
  **When** a reason code or SKU exceeds a configured threshold,  
  **Then** a summary flag is generated for BA/Operations review.

---

## 3. Requirements Traceability Matrix (RTM)

| Business Objective | Gap ID | Business Rule(s) | Requirement ID(s) | Priority | User Story ID(s) | Planned UAT Test ID(s) |
|---|---|---|---|---|---|---|
| **BO-01:** Cut order cancellation rate from 14.8% to ≤ 10.0% | `GAP-02`, `GAP-03` | `BR-01`, `BR-05`, `BR-06` | `FR-02`, `FR-03`, `NFR-02` | Must Have | `US-02`, `US-03` | `TC-02`, `TC-03` |
| **BO-02:** Reduce cancelled merchandise revenue (£478,724.18) by 25% | `GAP-02`, `GAP-03`, `GAP-06` | `BR-01`, `BR-02`, `BR-03`, `BR-06` | `FR-02`, `FR-03`, `FR-05`, `NFR-04` | Must Have | `US-02`, `US-03`, `US-04` | `TC-02`, `TC-03`, `TC-04` |
| **BO-03:** Capture reason codes on ≥ 95.0% of cancellations | `GAP-01` | `BR-01`, `BR-05` | `FR-01`, `NFR-01`, `NFR-03` | Must Have | `US-01` | `TC-01` |
| **BO-04:** Keep returning-customer cancellation rate (17.4%) at or below overall rate | `GAP-03`, `GAP-04` | `BR-04`, `BR-06` | `FR-03`, `FR-06` | Must / Should Have | `US-03`, `US-06` | `TC-03`, `TC-06` |
| **BO-05:** Reduce guest order share from 14.3% to ≤ 10.0% | `GAP-05` | `BR-04` | `FR-04` | Should Have | `US-05` | `TC-05` |
| **BO-01–BO-05 (Governance):** Consistent KPIs & zero extra licensing cost | `GAP-06` | `BR-01`, `BR-02`, `BR-03` | `FR-05`, `NFR-02`, `NFR-03`, `NFR-04` | Must Have | `US-04`, `US-07` | `TC-04`, `TC-07` |