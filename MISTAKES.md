# Data Visualization Mistakes (`task23` — Retail Sales Dataset)

Below are three mistakes (including actual copy-paste bugs from `retail-sales-dataset.ipynb`), with screenshots in `mistakes_screenshots/`.

---

## Mistake 1: Copy-Pasted Wrong Title & Axis Labels
- **Screenshot:** `mistakes_screenshots/mistake_1_wrong_labels_copy_paste.png`
- **What Went Wrong:** In `retail-sales-dataset.ipynb` (Cells 92–102), `plt.title('Total Sales by Season')` and `plt.xlabel('Season')` were copy-pasted onto unrelated charts (like `Product Category`), misleading readers about what the chart actually displays.

![Mistake 1 - Copy-Pasted Wrong Labels](mistakes_screenshots/mistake_1_wrong_labels_copy_paste.png)

---

## Mistake 2: 12-Slice Pie Chart for Monthly Time Series
- **Screenshot:** `mistakes_screenshots/mistake_2_pie_for_time_series.png`
- **What Went Wrong:** Plotting 12 months in a pie chart breaks chronological flow and makes comparing close months (`May` vs. `Oct` vs. `Dec`) nearly impossible.

![Mistake 2 - Pie Chart for Time Series](mistakes_screenshots/mistake_2_pie_for_time_series.png)

---

## Mistake 3: Truncated Y-Axis & Harsh Colors on Gender Spend
- **Screenshot:** `mistakes_screenshots/mistake_3_truncated_gender_axis.png`
- **What Went Wrong:** Starting the Y-axis at **\$215K** instead of **\$0** exaggerates a 4% spend difference (`$232.8K` Female vs. `$223.2K` Male) so it visually looks like Female shoppers spend more than 2× as much.

![Mistake 3 - Truncated Gender Axis](mistakes_screenshots/mistake_3_truncated_gender_axis.png)
