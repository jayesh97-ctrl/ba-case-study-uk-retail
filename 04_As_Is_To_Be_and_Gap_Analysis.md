# As-Is Process, To-Be Process, and Gap Analysis

> **Purpose:** Map the current-state (As-Is) order and cancellation workflow, define the target-state (To-Be) workflow informed by our Q1–Q6 empirical findings, and document the operational, system, and data gaps required to move from As-Is to To-Be.

---

## 1. As-Is Process (Current State)

### 1.1 Narrative Walkthrough
1. **Order Placement:** A customer (returning wholesale account, one-time buyer, or guest without a `CustomerID`) submits an order via the online storefront or account desk. No automated threshold check flags unusually large unit quantities or high-value lines.
2. **Order Ingestion & Warehouse Queuing:** The order enters the order management/ERP queue (`InvoiceNo` generated) and moves directly toward picking and packing.
3. **Cancellation / Amendment Request:** At any point—before picking, after packing, or post-dispatch—a customer or account rep requests a cancellation or quantity adjustment.
4. **Unstructured Credit Note Creation:** Customer Support or Finance issues a `"C"`-prefixed cancellation invoice (`InvoiceNo` starting with `"C"`) with negative line quantities.
   * No structured **Cancellation Reason Code** is required.
   * No **Order Lifecycle Stage** (Pre-Pick, Post-Pack/Pre-Dispatch, Post-Dispatch/Return) is recorded on the cancellation event.
   * Non-merchandise adjustments (`POST`, `M`, `BANK CHARGES`, `D`, etc.) sit in the same transaction table without standardized reporting flags.
5. **Post-Hoc Reporting:** Analysts manually export invoice tables, leading to inconsistent definitions of cancellation rates and delayed visibility into high-value SKU/account reversals.

### 1.2 As-Is Process Flow (Mermaid)

```mermaid
flowchart TD
    A[Customer Places Order] --> B{Account Logged In?}
    B -- Yes --> C[Order Recorded with CustomerID]
    B -- No --> D[Guest Order Recorded: CustomerID NULL]
    C --> E[Order Sent Directly to Warehouse Pick/Pack Queue]
    D --> E
    E --> F{Cancellation or Change Requested?}
    F -- No --> G[Order Fulfilled & Closed]
    F -- Yes --> H[Support/Finance Raises 'C' Credit Invoice]
    H --> I[No Reason Code Captured]
    H --> J[No Order Stage Timestamp Logged]
    I --> K[Manual Spreadsheet Reporting / Delayed Visibility]
    J --> K