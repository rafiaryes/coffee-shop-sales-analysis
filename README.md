# Coffee Shop Sales Analysis

An end-to-end exploratory data analysis (EDA) project analyzing six months of transactional sales data from a multi-location New York City coffee shop chain. Built as a two-stage learning workflow—starting with **Google Sheets** for visual data intuition and Pivot Tables, followed by **Python (`pandas`, `matplotlib`, `seaborn`)** in **VS Code** for full-scale, reproducible analysis.

---

## Project Overview

The goal of this project is to translate raw point-of-sale (POS) transactions into actionable business insights: identifying monthly growth trends, comparing store performance, uncovering peak rush hours, and separating high-volume items from top revenue drivers.

---

## Dataset

- **Source:** [Maven Analytics — Coffee Shop Sales](https://www.mavenanalytics.io/data-playground) (Maven Roasters)
- **Coverage:** January 2023 – June 2023 (`149,116` transaction rows across `3` NYC locations: *Astoria*, *Hell's Kitchen*, and *Lower Manhattan*)
- **Schema (`11` raw columns):**
  - `transaction_id`, `transaction_date` (`M/D/YY`), `transaction_time` (`H:MM:SS`), `transaction_qty`
  - `store_id`, `store_location`
  - `product_id`, `unit_price`, `product_category`, `product_type`, `product_detail`

---

## Tech Stack

- **Stage 1 (Orientation & Pivot Tables):** Google Sheets (using a lightweight January 2023 slice: `17,314` rows)
- **Stage 2 (Full Analysis & Visualization):** Python 3.14, `pandas`, `matplotlib`, `seaborn`, Jupyter Notebook in VS Code

---

## Project Structure

```text
coffee-shop-sales-analysis/
├── data/
│   ├── raw/
│   │   └── coffee_shop_sales.csv            # Full 149,116-row dataset
│   └── processed/
│       └── coffee_shop_sales_jan2023.csv    # Lightweight 17,314-row slice for Google Sheets
├── docs/
│   └── sheets-mission.md                    # Stage 1 Google Sheets mission guide (ID)
├── notebooks/
│   └── 01_coffee_shop_eda.ipynb             # Stage 2 guided EDA notebook for VS Code
├── scripts/
│   └── prepare_data.py                      # Schema validation & monthly slice generator
├── tests/
│   ├── test_prepare_data.py
│   ├── test_notebook_structure.py
│   └── test_readme_template.py
├── requirements.txt
└── README.md
```

---

## How to Run in VS Code

1. **Stage 1 — Google Sheets:**
   - Follow [docs/sheets-mission.md](docs/sheets-mission.md) to import `data/processed/coffee_shop_sales_jan2023.csv` into Google Sheets (ensure Spreadsheet Locale is set to **United States** for `M/D/YY` dates).
2. **Stage 2 — Python & `pandas`:**
   - Open this folder in **VS Code**.
   - If the dataset CSVs are missing locally, run:
     ```powershell
     .\.venv\Scripts\python.exe -m scripts.prepare_data --download-if-missing
     ```
   - Open `notebooks/01_coffee_shop_eda.ipynb`, click **Select Kernel**, and choose the project's `.venv` Python environment.
   - Complete the `# TODO` exercises and verification checkpoints.
3. **Run automated project tests:**
   ```powershell
   .\.venv\Scripts\python.exe -m pytest -v
   ```

---

## Key Business Questions

1. How do monthly revenue and transaction volume trend from January to June 2023?
2. Which store location leads in total revenue versus total units sold?
3. What are the peak rush hours and busiest days of the week?
4. Which product categories and types drive the most volume versus the highest revenue?
5. How do individual product variants and cup sizes (`product_detail`) perform?
6. What operational or promotional recommendations follow from the data?

---

## Key Findings & Business Recommendations

### Summary Metrics (Jan – Jun 2023)
- **Total Revenue:** `$698,812.33`
- **Total Transactions / Units Sold:** `149,116` transactions / `214,470` units sold
- **Top Performing Store:** Hell's Kitchen (`$236,511.17`)
- **Peak Hours:** `07:00 – 10:59` (peaking consistently at `10:00 AM`)

### Key Insights
1. **Strong Growth After February:** Monthly revenue dipped slightly from January to February (reflecting February's shorter 28-day calendar), then grew steadily every month through June 2023.
2. **Balanced Store Performance:** All three NYC locations performed within a ~3% revenue spread—Hell's Kitchen led total revenue (`$236,511.17`) and transactions (`50,735`), while Lower Manhattan recorded the highest average revenue per row (`$4.81`) and units sold (`71,742`).
3. **Consistent Morning Rush:** Traffic peaked at `10:00 AM` across every day of the week (`18,545` total transactions), then dropped nearly 50% at `11:00 AM` (`9,766`) and plateaued through `5:00 PM`.
4. **High-Volume vs. High-Ticket Categories:** `Coffee` (`$269,952.45`) and `Tea` (`$196,405.95`) drove most revenue; `Flavours` sold at high volume (`10,511` units) as a low-priced add-on (`$8,408.80`), whereas `Coffee beans` (`$40,085.25`) and `Branded` (`$13,607.00`) generated strong revenue from fewer units.
5. **Regular (`Rg`) Leads Volume, Large (`Lg`) Leads Revenue:** Six of the top 10 products by units sold were `Rg` (led by `Earl Grey Rg` at `4,708` units), while six of the top 10 by revenue were `Lg` (led by `Sustainably Grown Organic Lg` at `$21,151.75` and `Dark chocolate Lg` at `$21,006.00`).

### Business Recommendations
- **Align Staffing & Prep with the Morning Rush (`07:00 – 10:59`):** Schedule peak barista coverage and pre-stock top `Barista Espresso`, `Brewed Chai tea`, and `Lg` cup supplies ahead of the `10:00 AM` rush.
- **Launch Afternoon Bundles (`12:00 – 17:00`):** Offer drink + `Bakery` (`Scone` / `Pastry`) combo deals during the post-11:00 AM traffic drop to lift afternoon ticket volume.
- **Train Staff on `Rg` -> `Lg` Upsells & `Flavours` Add-Ons:** Target frequent `Rg` tea buyers with small-margin `Lg` upgrade prompts and syrup `Flavours` cross-sells at checkout.