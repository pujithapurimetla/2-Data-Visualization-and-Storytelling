# Task 23: Data Visualization & Storytelling — Retail Sales Dataset (`retail-sales-dataset.ipynb`)

## Objective
Turn the exploratory analysis in `retail-sales-dataset.ipynb` (1,000 retail transactions, Jan 2023 – Jan 2024) into clean, honest, insight-driven visualizations and an executive PDF report.

## Tools Used
- **Tableau Public / Power BI Desktop** (ready for interactive dashboarding)
- **Python (`matplotlib`, `json`, `retail-sales-dataset.ipynb`)** for reproducible charts, mistake/solution comparisons, and PDF export (`generate_visuals_task23.py`)

## Repository Contents
| File / Folder | Description |
| :--- | :--- |
| `retail-sales-dataset.ipynb` | Original Jupyter Notebook with exploratory analysis on `retail_sales_dataset.csv` |
| `Retail_Sales_Visual_Report.pdf` | Multi-page PDF visual report with Executive Storyboard + 4 clean charts |
| `SUMMARY.md` | Complete dataset profile, summary metrics, storyboard, and interview Q&As |
| `MISTAKES.md` | 3 visualization mistakes (including copy-paste label bugs from the notebook) with screenshots |
| `SOLUTIONS.md` | Complete solutions showing how each mistake was fixed |
| `Mistakes_and_Solutions.xlsx` | Excel workbook summarizing all mistakes, fixes, and a short summary tab |
| `DATA_PHOTOS.md` | Visual gallery of dataset snapshots (`data_photos/`) and clean charts (`screenshots/`) |
| `generate_visuals_task23.py` | Python script generating all charts, mistake screenshots, data photos, and the PDF |
| `screenshots/` | Clean storytelling PNG charts |
| `mistakes_screenshots/` | PNG examples of common visualization mistakes |
| `data_photos/` | Dataset profile card & original notebook plot snapshot |

## Key Business Insights
1. **Total Revenue & Order Value:** Across **1,000 transactions**, total sales reached **\$456,000** (avg **\$456.00/order**, **2,514** total units sold).
2. **Seasonal Peaks & Dip:** **May (\$53.2K, 105 orders)** and **October (\$46.6K, 96 orders)** are the top-performing months, while **September (\$23.6K, 65 orders)** is the lowest.
3. **Balanced Category Mix:** **Electronics (\$156.9K, 34.4%)**, **Clothing (\$155.6K, 34.1%)**, and **Beauty (\$143.5K, 31.5%)** contribute evenly to revenue.
4. **Gender Affinity:** **Female** shoppers account for **51.1%** of sales (**\$232.8K**) vs. **Male 48.9%** (**\$223.2K**), with Female shoppers leading Beauty orders (**166 vs. 141**).
