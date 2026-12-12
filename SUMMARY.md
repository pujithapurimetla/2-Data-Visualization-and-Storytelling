# Complete Summary — Retail Sales Dataset (`retail-sales-dataset.ipynb`)

## 1. Dataset Profile
- **Source:** `retail_sales_dataset.csv` analyzed in `retail-sales-dataset.ipynb`
- **Rows & Columns:** **1,000 transactions**, **9 columns**
- **Missing Values:** **0** across all 9 columns
- **Time Period:** `Date` from **Jan 1, 2023 to Jan 1, 2024**
- **Columns:**
  - IDs & Date: `Transaction ID` (`int64`), `Date` (`datetime64`), `Customer ID` (`object`)
  - Demographics: `Gender` (`Female` 51%, `Male` 49%), `Age` (`18–64`, mean `41.39`)
  - Product & Sales: `Product Category` (`Beauty`, `Clothing`, `Electronics`), `Quantity` (`1–4`), `Price per Unit` (`$25–$500`), `Total Amount` (`$25–$2,000`)

---

## 2. Key Metrics (`df.describe()` & Aggregations)
- **Total Sales (`Total Amount`):** **\$456,000** (mean **\$456.00**, median **\$135.00**, max **\$2,000**)
- **Total Units (`Quantity`):** **2,514 units** (mean **2.51**, median **3.00**, max **4**)
- **Average Price per Unit:** **\$179.89** (median **\$50.00**)
- **By Category:** Electronics **\$156,905** (34.4%), Clothing **\$155,580** (34.1%), Beauty **\$143,515** (31.5%)
- **By Gender:** Female **\$232,840** (51.1%), Male **\$223,160** (48.9%)

---

## 3. Storyboard Flow
1. **KPI Banner:** \$456,000 Total Sales | 1,000 Transactions | 2,514 Units | Avg Order \$456 | 2023–2024.
2. **Act 1 (Seasonality):** May (\$53.2K) & October (\$46.6K) peak; September (\$23.6K) dips (`chart_1_monthly_sales_trend.png`).
3. **Act 2 (Category Balance):** All 3 categories contribute ~31%–34% (`chart_2_category_revenue.png`).
4. **Act 3 (Customer Demographics):** Female shoppers lead Beauty orders 166 vs. 141 (`chart_3_gender_category_orders.png`, `chart_4_gender_spend.png`).
5. **Action Plan:** Launch September promotions to lift off-peak demand, invest in May/October campaigns, and target Beauty offers to Female shoppers.

---

## 4. Interview Q&A Quick Prep
1. **Importance of data visualization:** Translates raw tables into visual patterns so decision-makers can spot trends and act quickly.
2. **Pie vs. bar chart:** Use bar charts for >3–4 categories or close values (like Electronics vs. Clothing here); reserve pie charts for simple 2–4 part-to-whole splits.
3. **Making visuals engaging:** Use takeaway titles, a limited 2–3 color palette, callout annotations, and a clear story flow.
4. **Data storytelling:** Combining data, visuals, and narrative to explain *what* happened, *why*, and *what to do next*.
5. **Avoiding misleading visuals:** Start bar axes at zero (don't truncate Female vs. Male spend), keep titles/axes accurate, and state units and timeframes.
6. **Dashboard best practices:** KPIs at top, top-left to bottom-right flow, minimal clutter/gridlines, and every chart tied to a business question.
7. **Tools used:** Tableau Public / Power BI Desktop for dashboards, plus Python (`matplotlib`, `pandas`, `seaborn`) in `retail-sales-dataset.ipynb`.
