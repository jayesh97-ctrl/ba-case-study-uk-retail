# Understanding and Reducing Order Cancellations: UK Online Retail Case Study

![Business Analysis](https://img.shields.io/badge/Business-Analysis-0A66C2)
![Data Analysis](https://img.shields.io/badge/Data-Analysis-2E7D32)
![UAT](https://img.shields.io/badge/UAT-TC--01--TC--07-6A1B9A)
![Dataset](https://img.shields.io/badge/Dataset-UCI%20Online%20Retail-orange)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

An end-to-end Business Analysis portfolio case study analysing order cancellations across the public [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail) (December 2010 – 9 December 2011) and designing process, data-capture, governance, and reporting improvements.

> **Portfolio Note:** Stakeholder roles, interview notes, and target KPIs are simulated for Business Analysis practice using the UCI Online Retail dataset.

## Headline Results

| Metric | Result |
|---|---|
| Overall cancellation rate | **14.8%** (3,836 of 25,900 invoices) |
| Reversed merchandise value | **£478,724.18** |
| Valid-sale revenue | £10,272,118.87 |
| Returning-customer cancellation rate | 17.4% |
| Top-2 SKU share of reversed value | 51.4% |
| Top-10 customer share of identified cancelled revenue | 67.2% |

## Findings at a Glance

![Cancellation rate by customer segment: Returning 17.4%, Guest 4.9%, One-order 2.3%](assets/q3-segment-cancellation-rate.png)

![Cancellation rate by market: Germany 24.2%, EIRE 20.0%, United Kingdom 14.4%](assets/q4-geography-cancellation-rate.png)

![Cancelled value concentration: top 2 SKUs 51.4% of reversed value; top 10 customers 67.2% of identified cancelled revenue](assets/q5-q6-concentration.png)

## Contents

- [Headline Results](#headline-results)
- [Findings at a Glance](#findings-at-a-glance)
- [Approach](#approach)
- [Key Baseline Findings](#key-baseline-findings-q1q6)
- [Case Study Deliverables](#case-study-deliverables)
- [Skills Demonstrated](#skills-demonstrated)
- [Reproducing the Evidence](#reproducing-the-evidence)
- [Author](#author)

## Approach

```mermaid
flowchart LR
    A[Discovery<br/>Overview + Stakeholders] --> B[Evidence<br/>Data Analysis Q1-Q6]
    B --> C[Process<br/>As-Is / To-Be + Gaps]
    C --> D[Requirements<br/>BRD]
    D --> E[Delivery<br/>User Stories + RTM]
    E --> F[Testing<br/>UAT TC-01-TC-07]
```

---

## Key Baseline Findings (`Q1`–`Q6`)

* **Overall Cancellation Rate (`Q1`):** **14.8%** of orders cancelled (**3,836** of **25,900** invoices), representing **£478,724.18** in reversed merchandise value alongside **£10,272,118.87** in valid-sale revenue (excluding adjustment codes).
* **Seasonality & Peaks (`Q2`):** Highest monthly cancelled order volume in **November 2011** (**441** / **3,462**, **12.7%** rate), highest monthly cancellation rate in **January 2011** (**17.6%**), and largest single-month cancelled merchandise value in **December 2011** (**£174,126.76**, partial month through 9 December).
* **Customer Segment Behaviour (`Q3`):** **Returning** customers account for **3,624** of the **3,836** cancelled orders (**17.4%** cancellation rate across **20,877** orders), compared to **4.9%** for **Guest** orders (**182** / **3,710**) and **2.3%** for **One-order** customers (**30** / **1,313**).
* **Geographic Concentration (`Q4`):** **United Kingdom** leads in cancelled order count (**3,372** / **23,494**, **14.4%**), while export markets such as **Germany** (**146** / **603**, **24.2%**) and **EIRE** (**72** / **360**, **20.0%**) show elevated cancellation rates.
* **Product Concentration (`Q5`):** Two SKUs — `23843` (**80,995** units / **£168,469.60**) and `23166` (**74,494** units / **£77,479.64**) — together account for **155,489** cancelled units and **roughly half (51.4%)** of reversed merchandise value (**£245,949.24** of **£478,724.18**).
* **Account Concentration (`Q6`):** The top 10 identified customers account for **67.2%** (**£318,589.22** of **£474,403.33**) of identified cancelled merchandise revenue.

---

## Case Study Deliverables

Read in order, 1 to 7:

| # | Deliverable | File | Summary |
|---|---|---|---|
| 1 | Project Overview | [01_Project_Overview.md](01_Project_Overview.md) | Case study context, approach, and deliverable roadmap |
| 2 | Problem & Stakeholders | [02_Problem_Statement_and_Stakeholder_Analysis.md](02_Problem_Statement_and_Stakeholder_Analysis.md) | Problem statement, baseline KPIs, scope, and stakeholder matrix |
| 3 | Data Analysis & Findings | [03_Data_Analysis_and_Findings.md](03_Data_Analysis_and_Findings.md) | `Q1`–`Q6` analytical findings, tables, and BA interpretations |
| 4 | As-Is, To-Be & Gap Analysis | [04_As_Is_To_Be_and_Gap_Analysis.md](04_As_Is_To_Be_and_Gap_Analysis.md) | Current-state vs. target-state workflows and `GAP-01`–`GAP-06` |
| 5 | Business Requirements (BRD) | [05_Business_Requirements_Document.md](05_Business_Requirements_Document.md) | Business rules, functional/non-functional requirements, and sign-off |
| 6 | User Stories & RTM | [06_User_Stories_and_RTM.md](06_User_Stories_and_RTM.md) | MoSCoW user stories, acceptance criteria, and traceability matrix |
| 7 | UAT Plan & Scenarios | [07_Uat_Plan_and_Scenarios.md](07_Uat_Plan_and_Scenarios.md) | UAT scope, entry/exit criteria, defect severity, and `TC-01`–`TC-07` |

Supporting scripts and outputs are stored in `Scripts/` and `Evidence/`.

---

## Skills Demonstrated

Stakeholder analysis, problem definition and KPI design, data analysis and evidence-based findings, As-Is/To-Be process and gap analysis, business requirements documentation (BRD), MoSCoW-prioritised user stories with acceptance criteria, requirements traceability (RTM), and UAT planning.

---

## Reproducing the Evidence

1. Download the [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail), save it as `online-retail-dataset.csv`, and place it in the project root (ignored by Git via `.gitignore`).
2. Run the evidence script:

   ```bash
   python Scripts/generate_evidence.py
   ```

---

## Author

**Jayesh Patil** — Business Analyst | [LinkedIn](https://www.linkedin.com/in/jayesh-deepak-patil)
