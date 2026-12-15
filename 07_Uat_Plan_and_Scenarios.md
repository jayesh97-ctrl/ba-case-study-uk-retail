# User Acceptance Testing (UAT) Plan and Test Scenarios

> **Project:** Understanding and Reducing Order Cancellations — UK Online Retail Case Study  
> **Linked Artifacts:** `03_data_analysis_and_findings.md` | `04_as_is_to_be_and_gap_analysis.md` | `05_business_requirements_document.md` | `06_user_stories_and_rtm.md`

---

## 1. UAT Objectives & Scope

### 1.1 Objectives
Verify from a business and operational standpoint that the target cancellation workflow, mandatory data capture fields, pre-pick risk hold, and governed reporting layer meet all **Must Have** and **Should Have** acceptance criteria before production release.

### 1.2 In Scope & Out of Scope
* **In Scope:** End-to-end validation of cancellation reason-code enforcement (`TC-01`), order-stage and timestamp capture (`TC-02`), pre-pick risk hold and bypass behavior (`TC-03`), BI/SQL metric governance and adjustment exclusions (`TC-04`), optional guest account-linking prompt (`TC-05`), weekly account/export exception reporting (`TC-06`), and anomaly flagging (`TC-07`).
* **Out of Scope:** Performance load testing beyond expected retail volumes, live external ERP cutover, and historical reason backfilling where no data existed.

---

## 2. UAT Roles & Responsibilities

| Role | UAT Responsibilities |
|---|---|
| **Business Analyst (Owner)** | Coordinates UAT schedule, maintains test scenarios & RTM traceability, logs/triages defects, and facilitates sign-off |
| **Customer Service Lead** | Executes `TC-01` and `TC-05` workflow usability/timing checks (`≤ 15s` reason selection) |
| **Operations / Warehouse Lead** | Executes `TC-02` and `TC-03` pre-pick hold, stage stamping, and high-SKU/bulk order scenarios |
| **Finance Lead** | Validates `TC-04` revenue, cancellation, and adjustment-line reconciliation (`BR-01`–`BR-03`) |
| **Sales / Account Lead** | Reviews `TC-06` weekly top-account and export-market exception output |
| **IT / BI Developer** | Supports test environment setup, test data seeding, and defect resolution |

---

## 3. Entry & Exit Criteria

### 3.1 Entry Criteria (Before UAT Starts)
* Code/configuration for `US-01` through `US-07` deployed to the UAT environment.
* Sample test dataset seeded covering standard orders, `"C"` cancellation invoices, guest orders (`CustomerID IS NULL`), returning accounts, high-quantity/high-value orders, watch-list SKUs (`23843`, `23166`), export orders (e.g., Germany, EIRE), and adjustment stock codes (`POST`, `D`, `M`, `BANK CHARGES`, etc.).
* UAT test scripts and defect log template ready.

### 3.2 Exit Criteria (Before Go-Live Sign-Off)
* **100%** of `Must Have` test cases (`TC-01`, `TC-02`, `TC-03`, `TC-04`) executed and **Passed**.
* **Zero** open `Critical` or `High` severity defects; any `Medium` or `Low` items have an agreed disposition or post-release ticket.
* Formal sign-off recorded by **Head of Operations**, **Customer Service Manager**, **Finance Manager**, and **Reporting / IT Owner**.

---

## 4. Defect Severity Definitions

| Severity | Definition | Release Impact |
|---|---|---|
| **Critical** | Blocks core cancellation/order processing, corrupts financial totals, or exposes sensitive data | **Release Blocker** — must be fixed and re-tested prior to go-live |
| **High** | Breaks a `Must Have` requirement (e.g., allows saving `"C"` invoice without reason code or skips pre-pick hold) | **Release Blocker** — must be fixed and re-tested prior to go-live |
| **Medium** | Impairs a `Should Have` feature or causes minor UI/display inconsistency with a clear workaround | Evaluated case-by-case; fix before release or schedule immediately post-launch |
| **Low** | Cosmetic wording, alignment, or minor `Could Have` enhancement | Logged for backlog / future iteration |

---

## 5. UAT Test Scenarios (`TC-01` to `TC-07`)

| Test ID | Linked Story & Req | Priority | Scenario Title | Preconditions | Test Steps | Expected Result |
|---|---|---|---|---|---|---|
| **TC-01** | `US-01` (`FR-01`, `NFR-01`, `NFR-03`) | Must Have | Mandatory reason code & speed check on `"C"` cancellation | Open order/invoice ready for cancellation; user in CS/Ops role | 1. Initiate a `"C"` cancellation/credit invoice.<br>2. Leave reason code blank and attempt to save.<br>3. Select a valid reason code from the dropdown and time the selection.<br>4. Save the `"C"` invoice. | Step 2 is blocked with a clear validation message. Step 3–4 succeeds with reason code stored, taking **≤ 15 seconds** on a single screen. |
| **TC-02** | `US-02` (`FR-02`, `BR-05`) | Must Have | Automatic order lifecycle stage & timestamp capture | Orders exist in `Pre-Pick`, `Post-Pack / Pre-Dispatch`, and `Post-Dispatch / Return` states | 1. Cancel an order in `Pre-Pick` status.<br>2. Cancel/credit an order in `Post-Pack / Pre-Dispatch` status.<br>3. Process a return/credit in `Post-Dispatch / Return` status.<br>4. Inspect stored cancellation records. | Each cancellation automatically records its exact `order_stage_at_cancel` and timestamp matching its pre-cancellation state. |
| **TC-03** | `US-03` (`FR-03`, `BR-06`) | Must Have | Pre-pick confirmation hold vs. standard order bypass | High-risk thresholds and watch-list SKUs (`23843`, `23166`) configured | 1. Submit a high-quantity or high-value order (or order with SKU `23843`/`23166`).<br>2. Submit a routine low-value order.<br>3. Cancel the held order prior to picking. | High-risk order enters **Pre-Pick Confirmation Hold** before pick release; routine order goes straight to pick queue; pre-pick cancellation prevents warehouse pick waste. |
| **TC-04** | `US-04` (`FR-05`, `NFR-04`, `BR-01`–`BR-03`) | Must Have | Governed BI metrics & adjustment-line exclusion | Dataset includes valid sales, `"C"` cancellations, and adjustment lines (`POST`, `M`, `BANK CHARGES`) | 1. Run reporting pipeline / refresh BI model.<br>2. Check `Order Cancellation Rate`, `Cancelled Merchandise Revenue`, and `Valid-Sale Revenue`.<br>3. Inspect product cancellation rankings and export/customer tables. | Metrics match documented business rules (`14.8%` baseline rate / `£478,724.18` cancelled merchandise value on full dataset); adjustment lines are excluded from product/merchandise totals. |
| **TC-05** | `US-05` (`FR-04`, `BR-04`) | Should Have | Non-blocking guest account-linking prompt | Guest checkout flow active (`CustomerID IS NULL`) | 1. Proceed to checkout as a guest.<br>2. Observe account sign-in/link prompt.<br>3. Decline prompt and complete order; repeat with account sign-in. | Prompt is non-blocking; declining completes order cleanly as Guest, while signing in associates a valid `CustomerID`. |
| **TC-06** | `US-06` (`FR-06`, `BR-04`) | Should Have | Weekly exception view for top accounts & export markets | Weekly exception data populated across UK, Germany, EIRE, and repeat accounts | 1. Open weekly exception summary.<br>2. Verify top-cancelling repeat accounts and high-rate export markets. | Summary lists repeat accounts and export markets above baseline cancellation thresholds with counts, rates, and reversed values. |
| **TC-07** | `US-07` (`FR-05`) | Could Have | Root-cause or SKU spike alert generation | Simulated spike in a specific reason code or SKU above baseline | 1. Trigger test data exceeding alert threshold.<br>2. Run pipeline / alert check. | Alert flag surfaces the spiked reason code or SKU for BA/Operations review. |

---

## 6. UAT Sign-Off Record

| Role | Name / Approver | Decision (`Approved` / `Approved w/ Conditions` / `Rejected`) | Date | Notes |
|---|---|---|---|---|
| **Head of Operations** | *Pending* | *Pending* | *YYYY-MM-DD* | |
| **Customer Service Manager** | *Pending* | *Pending* | *YYYY-MM-DD* | |
| **Finance Manager** | *Pending* | *Pending* | *YYYY-MM-DD* | |
| **Sales / Account Manager** | *Pending* | *Pending* | *YYYY-MM-DD* | |
| **Reporting / IT Owner** | *Pending* | *Pending* | *YYYY-MM-DD* | |