# HWK B-Grade Management System - User Manual

**Version**: 2.0
**Last Updated**: March 9, 2026
**Maintained by**: HWK Vietnam Quality Team
**Access URL**: [https://b-grade-27c8d.web.app](https://b-grade-27c8d.web.app)

---

## Table of Contents

1. [System Introduction](#1-system-introduction)
2. [Target Users](#2-target-users)
3. [Daily Workflow (Continuous Workflow)](#3-daily-workflow-continuous-workflow)
4. [Page-by-Page Detailed Guide](#4-page-by-page-detailed-guide)
   - 4.1 [Login](#41-login)
   - 4.2 [Dashboard](#42-dashboard)
   - 4.3 [B-Grade Entry](#43-b-grade-entry)
   - 4.4 [Production Scan Entry](#44-production-scan-entry)
   - 4.5 [Daily Report](#45-daily-report)
   - 4.6 [Cost Report](#46-cost-report)
   - 4.7 [Repacking Tracker](#47-repacking-tracker)
   - 4.8 [Report Generator](#48-report-generator)
   - 4.9 [Pareto Analysis](#49-pareto-analysis)
   - 4.10 [Model Performance](#410-model-performance)
   - 4.11 [Line Heatmap](#411-line-heatmap)
   - 4.12 [Model Management](#412-model-management)
5. [Multi-Language Support](#5-multi-language-support)
6. [Technical Specifications](#6-technical-specifications)
7. [Access Information](#7-access-information)
8. [Troubleshooting](#8-troubleshooting)
9. [Appendix](#9-appendix)

---

## 1. System Introduction

### 1.1 Why This System Exists

The **HWK B-Grade Management System** is a web-based quality management platform built specifically for tracking, analyzing, and reducing B-Grade defects in Adidas shoe manufacturing at the HWK Vietnam (Hwaseong Rach Gia) factory.

In footwear manufacturing, defective products that fail to meet brand quality standards are classified as **B-Grade**. Every B-Grade pair represents a direct financial loss to the factory, as these products can only be sold at a fraction of their original price. Without a centralized system to capture, track, and analyze defect data in real time, quality teams struggle to identify root causes, take corrective actions promptly, and meet corporate KPI targets.

This system replaces manual Excel-based tracking with a cloud-based, real-time solution that enables immediate data entry on the production floor, automated KPI calculation, and rich visual analytics to drive data-informed quality improvement decisions.

### 1.2 HWK Vietnam (Hwaseong Rach Gia) Factory Background

HWK Vietnam is an Adidas footwear manufacturing facility located in Rach Gia, Vietnam. The factory operates across **4 buildings**:

| Building | Lines | Line Codes |
|----------|-------|------------|
| **RG A** | 6 lines | ASC 01-1, ASC 01-2, ASC 02-1, ASC 02-2, ASC 03-1, ASC 03-2 |
| **RG B** | 6 lines | ASC 04-1, ASC 04-2, ASC 05-1, ASC 05-2, ASC 06-1, ASC 06-2 |
| **RG C** | 6 lines | ASC 07-1, ASC 07-2, ASC 08-1, ASC 08-2, ASC 09-1, ASC 09-2 |
| **RG D** | 4 lines | ASC 10-1, ASC 10-2, ASC 11-1, ASC 11-2 |

Each building has its own production lines, quality inspection teams, and independent scan data. The system tracks B-Grade performance at the building level, line level, and factory-wide level.

### 1.3 What is B-Grade?

**B-Grade** refers to finished products that fail to meet the brand's (Adidas) quality standards during final inspection. These products have defects that make them unsuitable for retail sale through normal channels. B-Grade shoes are typically sold at a significant discount or through outlet channels.

The system tracks **36 standardized defect types** across three CTQ (Critical-To-Quality) categories:

| CTQ Category | Number of Defects | Description |
|-------------|-------------------|-------------|
| **Durability** | 9 defects | Structural integrity issues (broken stitching, material damage, etc.) |
| **Appearance** | 26 defects | Visual quality issues (wrinkles, dirty, crooked components, etc.) |
| **COLOR** | 1 defect | Color-related issues (different colors between pairs) |

### 1.4 KPI Target: 0.10% B-Grade Rate

The factory-wide KPI target for B-Grade rate is **0.10%** (1 defective pair per 1,000 pairs produced).

```
B-Grade Rate (%) = (Total B-Grade Quantity / Total Production Scan Quantity) x 100
```

**KPI Status Indicators**:
- **Green** (Target Met): B-Grade Rate <= 0.10%
- **Yellow** (Warning): B-Grade Rate between 0.10% and 0.15%
- **Red** (Critical): B-Grade Rate > 0.15%

### 1.5 FOB Impact: 40% of FOB Price per B-Grade Pair

Every B-Grade pair incurs a cost impact calculated at **40% of the FOB (Free On Board) price**. This represents the revenue loss because B-Grade products are sold at a 60% discount compared to the full FOB price.

```
Cost Impact per Pair = FOB Price x 40%
Total Cost Impact = B-Grade Quantity x FOB Price x 40%
```

**Example**: If a shoe model has an FOB price of $15.00 and 10 pairs are classified as B-Grade:
- Cost Impact per Pair = $15.00 x 0.40 = **$6.00**
- Total Cost Impact = 10 x $15.00 x 0.40 = **$60.00**

---

## 2. Target Users

The system is designed for four primary user roles, each with distinct responsibilities and usage patterns.

### 2.1 QC Inspector (Quality Control Inspector)

**Primary Role**: On-site defect detection and data entry

| Aspect | Details |
|--------|---------|
| **Location** | Production floor (inside buildings RG A-D) |
| **Key Tasks** | Inspect finished shoes, identify defects, enter B-Grade data into the system |
| **Primary Pages** | B-Grade Entry, Production Scan Entry |
| **Recommended Language** | Vietnamese (VI) |
| **Frequency** | Multiple times per day, as defects are found |

**Typical Workflow**:
1. Detect a defective pair during line inspection, AQL check, or final check
2. Open the B-Grade Entry page on a tablet or computer
3. Select the building, line, model, defect type, and other details
4. Save the entry immediately

### 2.2 Quality Manager

**Primary Role**: Report analysis, decision-making, and corrective action planning

| Aspect | Details |
|--------|---------|
| **Location** | Office or production floor |
| **Key Tasks** | Review daily reports, analyze defect patterns, make quality decisions, set improvement priorities |
| **Primary Pages** | Dashboard, Daily Report, Pareto Analysis, Model Performance, Cost Report |
| **Recommended Language** | English (EN) or Korean (KR) |
| **Frequency** | Daily review in the morning and afternoon |

**Typical Workflow**:
1. Check the Dashboard each morning for overnight KPI status
2. Review the Daily Report for detailed defect entries
3. Use Pareto Analysis to identify top defect categories
4. Assign corrective actions to production teams
5. Generate weekly reports for management review

### 2.3 Factory Manager / Executives

**Primary Role**: KPI monitoring, strategic decisions, and management reporting

| Aspect | Details |
|--------|---------|
| **Location** | Office |
| **Key Tasks** | Monitor overall factory KPI, review cost impact, make strategic quality improvement decisions |
| **Primary Pages** | Dashboard, Cost Report, Report Generator, Line Heatmap |
| **Recommended Language** | Korean (KR) or English (EN) |
| **Frequency** | Daily quick checks, weekly detailed reviews |

**Typical Workflow**:
1. Glance at the Dashboard KPI cards for a quick factory status summary
2. Review the Cost Report monthly to understand financial impact
3. Use the Line Heatmap to identify persistently problematic lines
4. Request printed weekly/monthly reports from the Report Generator

### 2.4 IE Staff (Industrial Engineering Staff)

**Primary Role**: Production scan data entry

| Aspect | Details |
|--------|---------|
| **Location** | Office or production floor |
| **Key Tasks** | Enter daily production scan quantities per building/line |
| **Primary Pages** | Production Scan Entry |
| **Recommended Language** | Vietnamese (VI) or English (EN) |
| **Frequency** | Once per day (end of shift) |

**Typical Workflow**:
1. Collect production scan data from each building at the end of the day
2. Open the Production Scan Entry page
3. Enter scan quantities for each building/line
4. Save the data so that B-Grade rates can be accurately calculated

---

## 3. Daily Workflow (Continuous Workflow)

The following is the recommended daily workflow for using the system effectively. Steps 1-6 are daily activities, while Steps 7-12 are performed weekly or as needed.

### Step 1: Login

Open the system URL ([https://b-grade-27c8d.web.app](https://b-grade-27c8d.web.app)) in a web browser, enter your email and password, and click **Sign In**. Choose your preferred language from the header.

### Step 2: Check KPI on Dashboard

After login, the Dashboard displays automatically. Review the 4 KPI cards:
- **Today's B-Grade**: Number of B-Grade pairs recorded today
- **This Week %**: Current week's B-Grade rate vs. the 0.10% target
- **This Month %**: Current month's B-Grade rate vs. the 0.10% target
- **MTD FOB Cost**: Month-to-date financial impact in USD

Check whether any KPI card is showing red (critical) or yellow (warning).

### Step 3: Enter B-Grade Defect Data (QC Inspector, On-site)

Navigate to **Data Entry > B-Grade Entry** from the sidebar. Select the date, building, and line. Fill in defect details for each B-Grade pair found. Use **+ Add Row** for multiple entries. Click **Save All Entries** when finished.

### Step 4: Enter Production Scan Data (IE Staff)

Navigate to **Data Entry > Scan Entry** from the sidebar. Select the date and building, enter the total production scan quantity, and click **Save Scan**. This data is essential for calculating B-Grade rates.

### Step 5: Review Daily Report

Navigate to **Reports > Daily Report**. Set the date range and building filter. Review the summary statistics (total records, total B-Grade quantity, FOB cost impact). Sort by any column to identify patterns. Export to CSV or Excel if needed.

### Step 6: Analyze FOB Impact via Cost Report

Navigate to **Reports > Cost Report**. Select the year and review the monthly cost summary cards. Examine the cumulative cost trend chart and the cost-by-building bar chart to understand which buildings are driving the most cost.

### Step 7: Track Repacking Status

Navigate to **Reports > Repacking Tracker**. Review items with REPACKING decision status. Update statuses from PENDING to IN_PROGRESS to COMPLETED as repacking work progresses.

### Step 8: Generate Weekly/Monthly Reports for Printing

Navigate to **Reports > Report Generator**. Select report type (Weekly or Monthly), set the period, choose the language and buildings. Click **Generate Report** to preview, then download as Excel for printing and distribution.

### Step 9: Identify Key Defects via Pareto Analysis

Navigate to **Analytics > Pareto Analysis**. Set the date range and building filter. Review the Pareto chart to identify the top defects causing 80% of B-Grade issues. Check the CTQ breakdown and root cause analysis sections.

### Step 10: Compare Model Performance

Navigate to **Analytics > Model Performance**. Select the month and building. Identify models exceeding the 50-pair warning threshold (highlighted in red). Click on a model row to expand and see its defect breakdown and recent entries.

### Step 11: Identify Problem Lines via Line Heatmap

Navigate to **Analytics > Line Heatmap**. Select the year and building. Review the color-coded heatmap to identify lines with consistently high B-Grade rates. Focus improvement efforts on persistently red cells.

### Step 12: Manage Model Master Data

Navigate to **Admin > Model Management**. Add new models when new production starts. Edit FOB prices when they change. Deactivate discontinued models to keep the entry dropdown clean.

---

## 4. Page-by-Page Detailed Guide

### 4.1 Login

**Purpose**: Authenticate users and provide secure access to the system.

![Login Page](screenshots/01_login.png)

#### Key Features

- Email and password authentication via Firebase Authentication
- Language selection available on the login screen (EN / VI / KR)
- Password visibility toggle (eye icon)
- Dark-themed UI for reduced eye strain in factory environments
- Automatic redirect to Dashboard upon successful login

#### Step-by-Step Usage

1. Open your web browser and navigate to [https://b-grade-27c8d.web.app](https://b-grade-27c8d.web.app).
2. The login page will appear with the HWK B-Grade System branding.
3. Enter your company **email address** in the email field.
4. Enter your **password** in the password field.
   - Click the eye icon on the right side of the password field to show/hide the password.
5. (Optional) Select your preferred language from the top-right language buttons: **EN**, **VI**, or **KR**.
6. Click the **Sign In** button.
7. Upon successful login, you will be redirected to the Dashboard.
8. If login fails, an error message will appear. Check your email, password, and Caps Lock status.

#### Tips

- The system remembers your session. If you close the browser and return, you may be automatically logged in.
- If you forget your password, contact the IT department or system administrator for a password reset.
- Use a modern web browser (Chrome, Edge, Firefox) for the best experience.

---

### 4.2 Dashboard

**Purpose**: Provide a real-time overview of the factory's B-Grade performance with KPI cards, charts, and recent entries.

![Dashboard](screenshots/02_dashboard.png)

#### Key Features

- **4 KPI Cards** with color-coded status indicators
- **Weekly Trend Chart** (Line Chart) showing B-Grade rate over the past weeks
- **Building Distribution Chart** (Pie Chart) showing B-Grade proportion by building
- **CTQ Distribution Chart** (Bar Chart) showing defect breakdown by CTQ category
- **Recent Entries List** showing the latest B-Grade entries
- **Auto-Refresh** every 5 minutes with manual refresh option
- **KPI Alert System** with toast notifications when thresholds are exceeded

#### KPI Cards Explained

| Card | Metric | Description | Color Logic |
|------|--------|-------------|-------------|
| **TODAY'S B-GRADE** | Count | Total B-Grade pairs entered today | Static display |
| **THIS WEEK %** | Percentage | B-Grade rate for the current week | Green: <=0.10%, Yellow: 0.10-0.15%, Red: >0.15% |
| **THIS MONTH %** | Percentage | B-Grade rate for the current month | Green: <=0.10%, Yellow: 0.10-0.15%, Red: >0.15% |
| **MTD FOB COST** | USD Amount | Month-to-date cumulative FOB cost impact | Static display |

#### Charts Explained

- **Weekly Trend (Line Chart)**: Shows the B-Grade rate trend week by week. A red dashed line at 0.10% indicates the KPI target. Points above this line indicate weeks that failed to meet the target.
- **Building Distribution (Pie Chart)**: Shows the proportion of total B-Grade quantity contributed by each building (RG A, B, C, D). Each building is color-coded (Blue: RG A, Green: RG B, Amber: RG C, Purple: RG D).
- **CTQ Distribution (Bar Chart)**: Breaks down B-Grade defects by CTQ category (Durability in red, Appearance in orange, COLOR in yellow). Helps identify which quality dimension needs the most attention.

#### Step-by-Step Usage

1. The Dashboard loads automatically after login.
2. Review the 4 KPI cards at the top for an instant status check.
3. If any card is yellow or red, investigate further using the Reports or Analytics pages.
4. Scroll down to view the weekly trend, building distribution, and CTQ charts.
5. Review the recent entries list at the bottom to see the latest B-Grade records.
6. Click the **Refresh** button in the top-right area to manually refresh the data.
7. Check the "Last updated" timestamp to confirm data freshness.

#### Tips

- The Dashboard auto-refreshes every 5 minutes, so you can leave it open on a monitor for continuous monitoring.
- If the B-Grade rate exceeds 0.10%, a warning banner will appear at the top of the page and a toast notification will pop up.
- Use the sidebar navigation to quickly jump to detailed pages for investigation.

---

### 4.3 B-Grade Entry

**Purpose**: Enter B-Grade defect data when defective pairs are found during quality inspection on the production floor.

![B-Grade Entry](screenshots/03_bgrade_entry.png)

#### Key Features

- **Table-based multi-row entry**: Enter multiple defects at once in a spreadsheet-like format
- **Add Row / Remove Row**: Dynamically add or remove entry rows
- **Auto-calculation**: 40% FOB Cost is calculated automatically based on quantity and FOB price
- **Dropdown selections**: Building, line, model, defect type, and other fields use dropdowns for accuracy
- **Sticky table header**: Column headers remain visible while scrolling through many rows
- **Toast feedback**: Success/failure notifications after saving

#### Input Fields

| Field | Required | Description | Options/Format |
|-------|----------|-------------|----------------|
| **Date** | Yes | Date the defect was found | Date picker (default: today) |
| **Building** | Yes | Factory building | RG A, RG B, RG C, RG D |
| **Line** | Yes | Production line | ASC 01-1 through ASC 11-2 (filtered by building) |
| **Model** | Yes | Shoe model name | Dropdown from active models in Model Management |
| **PO No** | No | Purchase Order number | Text (e.g., 901XXXXXX) |
| **PGSC** | No | PGSC code | Text (e.g., A-XX0000) |
| **Size** | No | Shoe size | Dropdown |
| **Quantity** | Yes | Number of defective pairs | Number (default: 1) |
| **Decision** | No | Quality decision | CAN NOT REPAIR, CAN REPAIR, AQL, REPACKING |
| **Issue Part** | No | Part of shoe with defect | UPPER, BOTTOM, INSOLE, LACE, TONGUE, WHOLE SHOE |
| **Defect Name** | Yes | Type of defect | 36 standardized defect types |
| **PIC** | No | Person/Department in charge | Dropdown |
| **Root Cause** | No | Root cause of defect | OPERATOR ERROR, MATERIAL DEFECT, MACHINE ISSUE, DESIGN ISSUE, PROCESS GAP |
| **Found From** | No | Where defect was found | LINE INSPECTION, AQL, FINAL CHECK, CUSTOMER RETURN |
| **FOB Price** | Yes | FOB price per pair | Number (USD) |
| **Remark** | No | Additional notes | Free text |

#### 40% Cost Auto-Calculation

The system automatically calculates the cost impact for each row:

```
40% Cost = Quantity x FOB Price x 0.40
```

**Example**: Quantity = 2, FOB Price = $12.50
- 40% Cost = 2 x $12.50 x 0.40 = **$10.00**

#### Step-by-Step Usage

1. Navigate to **Data Entry > B-Grade Entry** from the sidebar.
2. Select the **Date** (defaults to today).
3. Select the **Building** from the dropdown.
4. Select the **Line** (options filter automatically based on the selected building).
5. Fill in the defect details for the first row:
   - Select the **Model** from the dropdown.
   - Enter **Quantity** (number of defective pairs).
   - Select the **Defect Name** from the 36 standardized defect types.
   - Enter the **FOB Price**.
   - Fill in optional fields (Decision, Issue Part, PIC, Root Cause, etc.) as available.
6. To add more entries, click **+ Add Row** at the bottom of the table.
7. To remove an unwanted row, click the delete button on that row.
8. Review all entries for accuracy.
9. Click **Save All Entries** to save all rows to the database at once.
10. A success toast notification will confirm the save. If there are validation errors, the system will highlight the problematic fields.

#### Tips

- Use the **Tab** key to move quickly between cells in the entry table.
- The table header stays fixed (sticky) when you scroll down, so you always know which column you are filling.
- You can enter B-Grade data multiple times throughout the day; each save creates new records.
- If a model is not in the dropdown, ask an admin to add it via Model Management.
- Always enter the correct FOB Price to ensure accurate cost impact reporting.

---

### 4.4 Production Scan Entry

**Purpose**: Record daily production scan quantities per building and line. This data is the denominator used to calculate B-Grade rates.

![Production Scan Entry](screenshots/04_scan_entry.png)

#### Key Features

- Simple form for entering total production scan quantity per building
- Automatic display of expected B-Grade percentage based on entered scan quantity and existing B-Grade data
- Date and building selection
- Toast notification on successful save

#### Input Fields

| Field | Required | Description |
|-------|----------|-------------|
| **Date** | Yes | Production date |
| **Building** | Yes | Factory building (RG A, RG B, RG C, RG D) |
| **Production Scan Qty** | Yes | Total number of pairs scanned/produced |

#### B-Grade Rate Calculation

```
B-Grade Rate (%) = (B-Grade Quantity / Production Scan Quantity) x 100
```

- The system automatically retrieves the B-Grade quantity for the selected date and building.
- Upon entering the scan quantity, the expected B-Grade rate is displayed for reference.
- **Target**: B-Grade Rate should be **<= 0.10%**.

#### Step-by-Step Usage

1. Navigate to **Data Entry > Scan Entry** from the sidebar.
2. Select the **Date** for which you are entering production data.
3. Select the **Building**.
4. Enter the **Production Scan Qty** (total pairs scanned that day in that building).
5. Review the displayed estimated B-Grade rate.
6. Click **Save Scan** to save the entry.
7. A toast notification will confirm the save.

#### Tips

- Production scan data should be entered at the end of each production day for accurate KPI calculations.
- If scan data is not entered, the Dashboard KPI cards and charts cannot calculate B-Grade rates accurately.
- You can update scan data for a previous date by selecting that date and re-entering the quantity.

---

### 4.5 Daily Report

**Purpose**: View, filter, sort, and export all B-Grade entry records for any date range.

![Daily Report](screenshots/05_daily_report.png)

#### Key Features

- **Date range filter**: Set From Date and To Date to view records within a period
- **Building filter**: Filter by specific building or view all buildings
- **Model filter**: Search for a specific model
- **Summary statistics**: Total records, total B-Grade quantity, total FOB cost impact
- **Sortable columns**: Click any column header to sort ascending/descending
- **Decision badges**: Color-coded badges for each decision type
- **CSV export**: Download filtered data as a CSV file
- **Excel export**: Download filtered data as an Excel (.xlsx) file

#### Filter Options

| Filter | Description | Default |
|--------|-------------|---------|
| **From Date** | Start date of the report period | 7 days ago |
| **To Date** | End date of the report period | Today |
| **Building** | Specific building or All | All |
| **Model** | Search by model name | All models |

#### Summary Information

Three summary cards are displayed above the data table:
- **Records**: Total number of B-Grade entries matching the filter criteria
- **Total B-Grade**: Sum of all B-Grade quantities in the filtered results
- **FOB Cost Impact**: Sum of all cost impacts (Quantity x FOB Price x 40%) in the filtered results

#### Decision Badge Colors

| Decision | Badge Color | Meaning |
|----------|-------------|---------|
| CAN NOT REPAIR | Red | Defective pair cannot be repaired; total loss |
| REPACKING | Yellow | Pair can be repacked for outlet sale |
| CAN REPAIR | Green | Pair can be repaired and returned to A-Grade |
| AQL | Gray | Found during AQL sampling |

#### Step-by-Step Usage

1. Navigate to **Reports > Daily Report** from the sidebar.
2. Set the **From Date** and **To Date** to define your reporting period.
3. (Optional) Select a specific **Building** from the dropdown.
4. (Optional) Enter a **Model** name in the search field.
5. The table will automatically update to show matching records.
6. Review the summary cards at the top for quick statistics.
7. Click any **column header** to sort the table by that column (click again to toggle sort direction).
8. To export the data:
   - Click **CSV** to download as a comma-separated file.
   - Click **Excel** to download as a formatted Excel workbook (.xlsx).

#### Tips

- Use the Daily Report each morning to review the previous day's B-Grade entries.
- Export to Excel for offline analysis or sharing with colleagues who do not have system access.
- Sort by "Defect Name" to quickly see which defects are most common in the selected period.

---

### 4.6 Cost Report

**Purpose**: Analyze the monthly and cumulative FOB cost impact of B-Grade defects across the factory.

![Cost Report](screenshots/06_cost_report.png)

#### Key Features

- **Year selector**: View cost data for any year
- **Summary cards**: Total annual cost impact, total B-Grade pairs, average cost per pair
- **Monthly cost summary table**: Month-by-month breakdown with cumulative totals
- **Cumulative cost trend chart**: Line chart showing how costs accumulate over the year
- **Cost by building chart**: Bar chart comparing cost impact across buildings

#### FOB Cost Impact Formula

```
Cost Impact = B-Grade Quantity x FOB Price x 40%
```

B-Grade shoes are sold at 40% of the FOB price, so the factory loses 40% of the potential revenue for each B-Grade pair.

#### Summary Cards

| Card | Description |
|------|-------------|
| **Total Cost Impact** | Sum of all FOB cost impacts for the selected year (USD) |
| **Total B-Grade Pairs** | Total number of B-Grade pairs for the selected year |
| **Avg Cost per Pair** | Average cost impact per B-Grade pair (Total Cost / Total Pairs) |

#### Monthly Cost Summary Table

| Column | Description |
|--------|-------------|
| **Month** | Calendar month (January through December) |
| **B-Grade Qty** | Total B-Grade pairs for that month |
| **FOB Cost Impact** | Total cost impact for that month (USD) |
| **Cumulative** | Running total of cost impact from January through that month |

#### Step-by-Step Usage

1. Navigate to **Reports > Cost Report** from the sidebar.
2. Select the **Year** from the dropdown at the top.
3. Review the 3 summary cards for the annual overview.
4. Scroll down to the monthly cost summary table to see month-by-month details.
5. Review the **Cumulative Cost Trend** line chart to visualize how costs accumulate over the year. A steep upward slope indicates accelerating cost growth that needs attention.
6. Review the **Cost by Building** bar chart to identify which buildings contribute the most to the cost impact.
7. Use this information to prioritize quality improvement initiatives in the most costly areas.

#### Tips

- Compare the Cost Report month-over-month to see if improvement actions are reducing the financial impact.
- Share the cumulative cost trend with executives to illustrate the business case for quality investments.
- The average cost per pair varies by model (different FOB prices), so a shift in product mix can affect this metric.

---

### 4.7 Repacking Tracker

**Purpose**: Track the status of B-Grade items that have been assigned a REPACKING decision, from pending through completion.

![Repacking Tracker](screenshots/07_repacking.png)

#### Key Features

- Filtered view of all B-Grade entries with a REPACKING decision
- **Status management** with three stages: PENDING, IN_PROGRESS, COMPLETED
- Status update via dropdown with automatic save
- Toast notification on status change
- Filter by status to focus on items needing attention

#### Status Definitions

| Status | Description | Action Required |
|--------|-------------|-----------------|
| **PENDING** | Repacking has been decided but work has not started | Schedule repacking work |
| **IN_PROGRESS** | Repacking work is currently underway | Monitor progress |
| **COMPLETED** | Repacking has been finished | No further action |

#### Step-by-Step Usage

1. Navigate to **Reports > Repacking Tracker** from the sidebar.
2. The page displays all B-Grade entries with a REPACKING decision.
3. Review the list of items, noting their current status.
4. To update an item's status:
   - Find the item in the list.
   - Click the **status dropdown** for that item.
   - Select the new status (PENDING, IN_PROGRESS, or COMPLETED).
   - The change is saved automatically, and a toast notification confirms the update.
5. Use the status filter to show only items in a specific state (e.g., only PENDING items to see what needs to be scheduled).

#### Tips

- Check the Repacking Tracker daily to ensure that PENDING items are being scheduled and IN_PROGRESS items are being completed on time.
- Completed items remain in the system for historical tracking and auditing purposes.
- The repacking process directly affects the final B-Grade cost, as successfully repacked items may be recovered.

---

### 4.8 Report Generator

**Purpose**: Generate formatted weekly or monthly reports that can be printed or distributed as Excel files.

![Report Generator](screenshots/08_report_generator.png)

#### Key Features

- **Report type selection**: Weekly or Monthly
- **Period selection**: Year and specific week or month
- **Language selection**: Generate reports in English, Vietnamese, or Korean
- **Building selection**: Choose specific buildings or all buildings (multi-select)
- **Report preview**: View the generated report on screen before downloading
- **Excel download**: Download the report as a formatted Excel file (.xlsx)

#### Report Configuration Options

| Option | Choices | Description |
|--------|---------|-------------|
| **Report Type** | Weekly / Monthly | Determines the reporting period granularity |
| **Year** | Dropdown | Select the calendar year |
| **Week/Month** | Dropdown | Select the specific week number (1-52) or month (1-12) |
| **Report Language** | EN / VI / KR | Language for report headers and labels |
| **Buildings** | Multi-select checkboxes | Select which buildings to include (can select multiple) |

#### Step-by-Step Usage

1. Navigate to **Reports > Report Generator** from the sidebar.
2. Select the **Report Type**: Weekly or Monthly.
3. Select the **Year** from the dropdown.
4. Select the specific **Week** (for weekly reports) or **Month** (for monthly reports).
5. Choose the **Report Language** (EN, VI, or KR) by clicking the corresponding language button.
6. Select the **Buildings** to include in the report (check one or more boxes).
7. Click **Generate Report**.
8. The system will aggregate data for the selected period and display a report preview.
9. Review the preview for accuracy.
10. Click the **Download Excel** button to save the report as an Excel file for printing or email distribution.

#### Tips

- Generate Weekly reports every Monday to review the previous week's performance.
- Generate Monthly reports on the first business day of each month for management review meetings.
- Select the Korean (KR) language for reports going to the factory manager or headquarters.
- Select Vietnamese (VI) for reports shared with line supervisors and local quality teams.

---

### 4.9 Pareto Analysis

**Purpose**: Identify the most frequent defect types using the Pareto principle (80/20 rule) to focus improvement efforts on the vital few defects that cause the majority of B-Grade issues.

![Pareto Analysis](screenshots/09_pareto_analysis.png)

#### Key Features

- **Defect Pareto Chart**: Combined bar and line chart showing defect frequency (bars) and cumulative percentage (line)
- **Key Insight Card**: Highlights the top 3 defects and their combined percentage contribution
- **CTQ Breakdown Pie Chart**: Shows the proportion of defects by CTQ category (Durability, Appearance, COLOR)
- **Root Cause Analysis Chart**: Distribution of defects by root cause
- **Date range and building filters**: Customize the analysis period and scope

#### The Pareto Principle (80/20 Rule)

The Pareto principle states that roughly 80% of effects come from 20% of causes. In the context of B-Grade management:
- Focus on eliminating the top 20% of defect types
- This will resolve approximately 80% of all B-Grade issues
- The Pareto chart visually identifies these critical few defects

#### Step-by-Step Usage

1. Navigate to **Analytics > Pareto Analysis** from the sidebar.
2. Set the **From Date** and **To Date** to define the analysis period.
3. (Optional) Select a specific **Building** to narrow the scope.
4. The **Defect Pareto Chart** displays:
   - **Bars** (left Y-axis): Number of occurrences for each defect type, sorted from highest to lowest.
   - **Line** (right Y-axis): Cumulative percentage. Where this line crosses 80%, you have identified the vital few defects.
5. Read the **Key Insight** card: "Top 3 defects account for XX.X% of all B-grade." This tells you where to concentrate your improvement efforts.
6. Review the **CTQ Breakdown** pie chart to understand whether the defects are primarily Durability, Appearance, or COLOR issues.
7. Review the **Root Cause Analysis** chart to understand the underlying causes (Operator Error, Material Defect, Machine Issue, etc.).

#### Tips

- Run Pareto Analysis weekly to track whether the top defect types are changing (indicating process shifts) or remaining the same (indicating persistent issues).
- Share the Pareto chart in quality review meetings to align the team on priority defects.
- Use the root cause chart to connect defects to their sources and assign corrective actions to the right departments.

---

### 4.10 Model Performance

**Purpose**: Analyze B-Grade performance at the individual shoe model level to identify which models have the highest defect rates.

![Model Performance](screenshots/10_model_performance.png)

#### Key Features

- **Monthly filter**: Select the month for analysis
- **Building filter**: Filter by specific building
- **Warning system**: Models exceeding 50 B-Grade pairs per month are flagged with a red warning
- **Expandable rows**: Click a model row to see its defect breakdown and recent entries
- **Defect breakdown**: Detailed view of which defect types affect each model
- **Recent entries**: List of the most recent B-Grade entries for each model

#### Warning Threshold

Models with **more than 50 B-Grade pairs** in the selected month are highlighted:
- A warning message appears at the top of the page listing the affected models
- The model row in the table has a red background
- A warning icon is displayed next to the model name

#### Step-by-Step Usage

1. Navigate to **Analytics > Model Performance** from the sidebar.
2. Select the **Month** for analysis.
3. (Optional) Select a specific **Building**.
4. The table displays all models with B-Grade entries for the selected period, sorted by quantity (highest first).
5. Check for any **warning banners** at the top indicating models exceeding the 50-pair threshold.
6. Click on any **model row** to expand it and see:
   - **Defect Breakdown**: A breakdown of defect types and their quantities for that model.
   - **Recent Entries**: The most recent B-Grade entries for that model with dates, lines, and defect details.
7. Use this information to investigate why specific models have high B-Grade rates and take corrective action.

#### Tips

- New models in their first weeks of production often have higher B-Grade rates. Monitor them closely during ramp-up.
- If a model consistently has high B-Grade rates, consider whether it has design issues, material quality problems, or requires additional operator training.
- Compare model performance across buildings to determine if the issue is model-specific or building-specific.

---

### 4.11 Line Heatmap

**Purpose**: Visualize B-Grade performance by production line across weeks of the year using a color-coded heatmap to quickly identify problem lines.

![Line Heatmap](screenshots/11_line_heatmap.png)

#### Key Features

- **Heatmap grid**: Rows represent production lines, columns represent weeks (W1-W52)
- **Color-coded cells**: Each cell's color indicates the B-Grade rate for that line in that week
- **Year and building filters**: Select the year and building to view
- **Color legend**: Clear legend explaining the color scale

#### Color Legend

| Color | B-Grade Rate | Status | Interpretation |
|-------|-------------|--------|----------------|
| **Gray** | No data | N/A | No production or no data entered for that line/week |
| **Green** | < 0.05% | Good | Below target, performing well |
| **Yellow** | 0.05% - 0.10% | Warning | Approaching the KPI target, needs monitoring |
| **Red** | > 0.10% | Critical | Exceeding the KPI target, immediate attention required |

#### Heatmap Structure

- **Rows**: Production lines for the selected building (e.g., ASC 01-1, ASC 01-2, ..., ASC 11-2)
- **Columns**: Week numbers (W1 through W52) for the selected year
- **Cells**: Each cell represents the B-Grade rate for one line during one week

#### Step-by-Step Usage

1. Navigate to **Analytics > Line Heatmap** from the sidebar.
2. Select the **Year** from the dropdown.
3. Select the **Building** (RG A, RG B, RG C, or RG D).
4. The heatmap grid will render with color-coded cells.
5. Scan the heatmap visually:
   - Look for **red cells** to identify lines and weeks with critical B-Grade rates.
   - Look for **horizontal red patterns** (a line that is red across multiple weeks) to identify persistently problematic lines.
   - Look for **vertical red patterns** (multiple lines red in the same week) to identify weeks with factory-wide quality issues.
6. Hover over or click on a cell to see the exact B-Grade rate for that line/week combination.

#### Tips

- A persistently red line may indicate a training issue with the operators on that line, or a machine problem that needs maintenance.
- A column of red cells (multiple lines in the same week) may indicate a material batch issue or a factory-wide process change.
- Use the Line Heatmap in weekly quality meetings to show improvement trends and highlight areas needing focus.
- Compare the same line across multiple months to track whether corrective actions are having an effect.

---

### 4.12 Model Management

**Purpose**: Manage the master data for shoe models, including adding new models, editing existing ones, and deactivating discontinued models.

![Model Management](screenshots/12_model_management.png)

#### Key Features

- **Model list**: Searchable list of all models in the system
- **Add model**: Create new model entries with all required fields
- **Edit model**: Update model name, season, FOB price, and active status
- **Deactivate model**: Mark discontinued models as inactive (preferred over deletion)
- **Search**: Quick search by model name or code

#### Model Master Fields

| Field | Required | Description | Example |
|-------|----------|-------------|---------|
| **Model Name** | Yes | Full model name or code | ULTRABOOST 22 |
| **Season** | Yes | Production season | SS25, FW25, SS26, FW26 |
| **FOB Price** | Yes | Free On Board price per pair (USD) | 15.00 |
| **Active** | Yes | Whether the model appears in B-Grade Entry dropdowns | Active / Inactive |

#### Step-by-Step Usage

**Adding a New Model**:
1. Navigate to **Admin > Model Management** from the sidebar.
2. Click the **+ Add Model** button.
3. Enter the **Model Name**.
4. Select the **Season** from the dropdown (SS25, FW25, SS26, FW26).
5. Enter the **FOB Price** in USD.
6. Set the **Active** status (default: Active).
7. Click **Save** to add the model to the system.
8. The new model will now appear in the B-Grade Entry model dropdown.

**Editing an Existing Model**:
1. Find the model in the list (use the search bar if needed).
2. Click the **Edit** button on the model row.
3. Modify the desired fields (Model Name, Season, FOB Price, Active status).
4. Click **Save** to apply changes.

**Deactivating a Model**:
1. Find the model to deactivate.
2. Click the **Edit** button.
3. Change the **Active** status to **Inactive**.
4. Click **Save**.
5. The model will no longer appear in the B-Grade Entry dropdown, but all existing B-Grade data for that model is preserved.

#### Tips

- **Deactivate rather than delete**: Deactivating a model preserves historical data integrity. The model's past B-Grade entries remain accessible in reports and analytics.
- Always verify the FOB Price is correct, as it directly affects cost impact calculations across the entire system.
- Add new models before their production starts, so QC inspectors can select them during B-Grade entry from day one.
- Use the search bar to quickly find models in a large list.

---

## 5. Multi-Language Support

The HWK B-Grade System supports three languages to accommodate the multinational workforce at the factory.

### Supported Languages

| Code | Language | Flag | Primary Users |
|------|----------|------|---------------|
| **EN** | English | US | Quality Managers, System Administrators, Expatriate staff |
| **VI** | Tieng Viet (Vietnamese) | VN | QC Inspectors, Line Supervisors, Local staff |
| **KR** | Korean | KR | Factory Manager, Korean expatriate management |

### How to Switch Languages

1. **From the Header**: Click the language buttons (EN / VI / KR) visible in the top-right area of the header bar. The language buttons are always accessible regardless of which page you are on.
2. **From the Login Page**: Language buttons are also available on the login page, allowing you to set your preferred language before logging in.

### What Changes with Language

- All **menu labels** in the sidebar change to the selected language.
- All **page titles** and **section headers** update.
- All **button labels** and **form labels** change.
- **Defect names** are displayed in the selected language (all 36 defect types have EN/VI/KR translations).
- **KPI card labels** and **chart labels** update.
- **Report Generator** can produce reports in any of the three languages, independent of the UI language.

### What Does NOT Change with Language

- **Data values** (model names, building codes, line codes) remain in their original format.
- **Numeric values** and **dates** maintain a consistent format.
- **System codes** (e.g., CTQ categories: Durability, Appearance, COLOR) remain in English for consistency.

### Recommended Language by Role

| Role | Recommended Language |
|------|---------------------|
| QC Inspector (Vietnamese staff) | Vietnamese (VI) |
| Production Supervisor | Vietnamese (VI) or English (EN) |
| Quality Manager | English (EN) or Korean (KR) |
| Factory Manager | Korean (KR) |
| System Administrator | English (EN) |

---

## 6. Technical Specifications

### Technology Stack

| Category | Technology | Version |
|----------|------------|---------|
| **Frontend Framework** | React | 19.2.0 |
| **Build Tool** | Vite | 7.3.1 |
| **Database** | Firebase Firestore | 12.10.0 |
| **Authentication** | Firebase Authentication | - |
| **Hosting** | Firebase Hosting | - |
| **Styling** | Tailwind CSS | 3.4.19 |
| **Charts** | Recharts | 3.8.0 |
| **Icons** | Lucide React | 0.577.0 |
| **Forms** | React Hook Form | 7.71.2 |
| **Routing** | React Router DOM | 7.13.1 |
| **Date Handling** | date-fns | 4.1.0 |
| **UI Components** | Headless UI | 2.2.9 |

### System Architecture

- **Frontend**: Single Page Application (SPA) built with React and served via Firebase Hosting.
- **Backend**: Serverless architecture using Firebase Firestore as a NoSQL document database.
- **Authentication**: Firebase Authentication with email/password sign-in.
- **Hosting**: Firebase Hosting with automatic SSL certificate and global CDN.
- **Region**: asia-southeast1 (Singapore) for optimal performance from Vietnam.

### UI Theme

The system uses a **dark theme** by default, designed for:
- Reduced eye strain during long shifts on the production floor
- High contrast for readability under factory lighting conditions
- Modern appearance consistent with professional enterprise tools

### Browser Compatibility

| Browser | Support Level |
|---------|--------------|
| **Google Chrome** (latest) | Fully supported (recommended) |
| **Microsoft Edge** (latest) | Fully supported |
| **Mozilla Firefox** (latest) | Fully supported |
| **Safari** (latest) | Supported |

### Data Storage

The system stores data in three main Firestore collections:

| Collection | Purpose | Key Fields |
|-----------|---------|------------|
| **bgrade_entries** | B-Grade defect records | date, building, line, modelCode, defectNo, quantity, decision, issuePart, pic, foundFrom, rootCause |
| **daily_scans** | Daily production scan quantities | date, building, line, scanQty |
| **models_master** | Model master data | modelCode, modelName, season, fobPrice, isActive |

### Auto-Refresh

- The Dashboard automatically refreshes data every **5 minutes**.
- A manual refresh button is available for immediate data updates.
- "Last updated" timestamp indicates when data was last fetched.

---

## 7. Access Information

### Web Application URL

**Production**: [https://b-grade-27c8d.web.app](https://b-grade-27c8d.web.app)

### How to Access

1. Open a web browser (Chrome recommended) on any device with internet access.
2. Navigate to the URL above.
3. Log in with your company email and password.
4. The system works on desktops, laptops, and tablets.

### Account Management

- User accounts are managed by the system administrator.
- To request a new account, contact the IT department or the Quality Management team.
- Password resets are handled by the system administrator through the Firebase Console.

### Firebase Console (Administrators Only)

**Console URL**: [https://console.firebase.google.com/project/b-grade-27c8d](https://console.firebase.google.com/project/b-grade-27c8d)

This is accessible only to system administrators for managing user accounts, viewing raw database data, and configuring system settings.

---

## 8. Troubleshooting

### Login Issues

| Symptom | Solution |
|---------|----------|
| Login fails with "Invalid credentials" | Verify your email and password. Check that Caps Lock is not enabled. |
| Session expired | Close the browser and log in again. |
| Forgot password | Contact the IT department or system administrator for a password reset. |
| Page does not load | Check your internet connection. Try a different browser. Clear browser cache. |

### Data Entry Issues

| Symptom | Solution |
|---------|----------|
| Save fails | Check that all required fields (marked with *) are filled. Check your internet connection. |
| Model not in dropdown | The model needs to be added via Model Management. Contact an admin. |
| FOB Price error | Ensure the FOB Price is a positive number. Do not include currency symbols. |
| Line dropdown is empty | Select a Building first. Lines are filtered by the selected building. |

### Report and Analytics Issues

| Symptom | Solution |
|---------|----------|
| Charts not displaying | Verify that data exists for the selected date range and filters. |
| Excel download fails | Disable pop-up blockers in your browser for this site. |
| Report shows no data | Check the date range, building, and other filters. Ensure data has been entered for the period. |
| KPI values seem incorrect | Verify that Production Scan data has been entered for the relevant dates. Without scan data, rates cannot be calculated. |

### Performance Issues

| Symptom | Solution |
|---------|----------|
| Page loads slowly | Hard refresh the page (Ctrl+F5 or Cmd+Shift+R). Close unused browser tabs. |
| Data appears stale | Click the Refresh button on the Dashboard. Wait for the 5-minute auto-refresh cycle. |

### Technical Support

- **IT Department**: For account issues, password resets, and network problems.
- **Quality Management Team**: For system usage questions and data-related inquiries.

---

## 9. Appendix

### A. Complete Defect Type List (36 Types)

| No | Defect Name (EN) | CTQ Category |
|----|------------------|--------------|
| 1 | BROKEN STITCHING | Durability |
| 2 | BURNED MATERIAL | Durability |
| 3 | CROOKED HEEL | Appearance |
| 4 | CROOKED TOE | Appearance |
| 5 | CROOKED LOGO TONGUE | Appearance |
| 6 | CROOKED HEEL TAB/CAP | Appearance |
| 7 | CROOKED EYESTAY/QUARTER | Appearance |
| 8 | MATERIAL DAMAGED | Durability |
| 9 | MATERIAL SHINING | Appearance |
| 10 | BOTTOM/MS-OS DAMAGED | Durability |
| 11 | DIFFERENT COLORS | COLOR |
| 12 | DIRTY | Appearance |
| 13 | NEEDLE HOLE | Durability |
| 14 | WRINKLE | Appearance |
| 15 | YELLOWING | Appearance |
| 16 | POOR STITCHING | Appearance |
| 17 | WRONG STITCHING SPEC/SIZE | Appearance |
| 18 | MISSING/SKIPPED STITCHING | Appearance |
| 19 | RUN OFF STITCHING | Appearance |
| 20 | LOOSE STITCHING | Durability |
| 21 | MISSING VISIBLE REINFORCEMENT | Appearance |
| 22 | MISSING PUNCHING HOLE | Appearance |
| 23 | POOR PUNCHING HOLE | Appearance |
| 24 | LONG SHORT SOLE | Appearance |
| 25 | POOR ATTACHING | Appearance |
| 26 | PEEL OFF PAINTING | Durability |
| 27 | OVER CEMENT - PRIMER | Appearance |
| 28 | TOE SPRING | Appearance |
| 29 | PEEL OFF MATERIAL | Durability |
| 30 | DIRTY CEMENT | Appearance |
| 31 | CROOKED LOGO HEEL | Appearance |
| 32 | SMALL/BIG LOGO | Appearance |
| 33 | SMALL/BIG COLLAR LINING | Appearance |
| 34 | OVER PAINTING | Appearance |
| 35 | POOR SHAPE | Appearance |
| 36 | INCONSISTENT DISTANCE | Appearance |

### B. Building and Line Structure

```
HWK Vietnam Factory (Hwaseong Rach Gia)
|
+-- RG A (6 lines)
|   +-- ASC 01-1, ASC 01-2
|   +-- ASC 02-1, ASC 02-2
|   +-- ASC 03-1, ASC 03-2
|
+-- RG B (6 lines)
|   +-- ASC 04-1, ASC 04-2
|   +-- ASC 05-1, ASC 05-2
|   +-- ASC 06-1, ASC 06-2
|
+-- RG C (6 lines)
|   +-- ASC 07-1, ASC 07-2
|   +-- ASC 08-1, ASC 08-2
|   +-- ASC 09-1, ASC 09-2
|
+-- RG D (4 lines)
    +-- ASC 10-1, ASC 10-2
    +-- ASC 11-1, ASC 11-2

Total: 4 Buildings, 22 Lines
```

### C. Decision Types

| Decision | Description | Cost Impact |
|----------|-------------|-------------|
| **CAN NOT REPAIR** | The defective pair cannot be fixed and must be sold as B-Grade | Full 40% FOB cost impact |
| **CAN REPAIR** | The defective pair can be repaired and returned to A-Grade status | Repair cost only (reduced impact) |
| **AQL** | Defect found during AQL (Acceptable Quality Level) sampling | 40% FOB cost impact |
| **REPACKING** | The pair can be repacked for sale through outlet channels | 40% FOB cost impact, tracked via Repacking Tracker |

### D. Root Cause Categories

| Root Cause | Description |
|-----------|-------------|
| **OPERATOR ERROR** | Defect caused by operator mistake or insufficient skill |
| **MATERIAL DEFECT** | Defect originated from incoming material quality issues |
| **MACHINE ISSUE** | Defect caused by machine malfunction or miscalibration |
| **DESIGN ISSUE** | Defect related to product design or specification problems |
| **PROCESS GAP** | Defect caused by missing or inadequate process controls |

### E. Issue Parts

| Issue Part | Description |
|-----------|-------------|
| **UPPER** | The upper portion of the shoe |
| **BOTTOM** | The sole/bottom area including outsole and midsole |
| **INSOLE** | The inner sole / insole |
| **LACE** | Laces and lace-related components |
| **TONGUE** | The shoe tongue |
| **WHOLE SHOE** | Defect affects the entire shoe |

### F. Found From (Detection Point)

| Detection Point | Description |
|----------------|-------------|
| **LINE INSPECTION** | Defect found during in-line quality inspection |
| **AQL** | Defect found during AQL sampling inspection |
| **FINAL CHECK** | Defect found during final quality check before packing |
| **CUSTOMER RETURN** | Defect reported by the customer (post-shipment) |

### G. Keyboard Shortcuts

| Shortcut | Function |
|----------|----------|
| **Tab** | Move to the next field in entry forms |
| **Shift + Tab** | Move to the previous field |
| **Enter** | Confirm selection / Submit |
| **Ctrl + F5** (Windows) / **Cmd + Shift + R** (Mac) | Hard refresh the page |

---

**Document Version**: 2.0
**Last Updated**: March 9, 2026
**Prepared by**: HWK Vietnam Quality Team
**System Version**: 2.0
**Access URL**: [https://b-grade-27c8d.web.app](https://b-grade-27c8d.web.app)
