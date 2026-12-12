import base64
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NB_PATH = os.path.join(BASE_DIR, "retail-sales-dataset.ipynb")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "screenshots")
MISTAKES_DIR = os.path.join(BASE_DIR, "mistakes_screenshots")
DATA_PHOTOS_DIR = os.path.join(BASE_DIR, "data_photos")

for d in (SCREENSHOTS_DIR, MISTAKES_DIR, DATA_PHOTOS_DIR):
    os.makedirs(d, exist_ok=True)

BLUE = "#2B5C8F"
TEAL = "#1B9E77"
CORAL = "#D95F02"
GRAY = "#6B7280"
LIGHT_GRAY = "#E5E7EB"
DARK = "#111827"

plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial"]
plt.rcParams["axes.edgecolor"] = "#D1D5DB"
plt.rcParams["axes.linewidth"] = 0.8
plt.rcParams["text.parse_math"] = False

# Exact verified data from retail-sales-dataset.ipynb
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHLY_REV = [36980, 44060, 28990, 33870, 53150, 36715, 35465, 36960, 23620, 46580, 34920, 44690]
MONTHLY_TXNS = [78, 85, 73, 86, 105, 77, 72, 94, 65, 96, 78, 91]

CATEGORIES = ["Beauty", "Clothing", "Electronics"]
CAT_REV = [143515, 155580, 156905]
CAT_AVG_AGE = [40.37, 41.95, 41.74]

GENDER_LABELS = ["Female (51%)", "Male (49%)"]
GENDER_REV = [232840, 223160]

# Exact transactions/units by Product Category & Gender from Cell 71
CAT_GENDER_TXNS = {
    "Clothing":    {"Female": 174, "Male": 177},
    "Electronics": {"Female": 170, "Male": 172},
    "Beauty":      {"Female": 166, "Male": 141},
}


def clean_axes(ax, axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis=axis, color=LIGHT_GRAY, linestyle="--", linewidth=0.6, alpha=0.85)
    ax.set_axisbelow(True)


def make_chart1_monthly_sales(out_path):
    rev_k = [v / 1000.0 for v in MONTHLY_REV]
    fig, ax = plt.subplots(figsize=(10.5, 5.0), dpi=160)
    ax.plot(MONTHS, rev_k, marker="o", color=BLUE, linewidth=2.4, markersize=7)
    clean_axes(ax, "y")

    for i, (m, v) in enumerate(zip(MONTHS, rev_k)):
        ax.text(i, v + 1.4, f"${v:.1f}K", ha="center", va="bottom", fontsize=8.5, color=DARK, fontweight="bold" if m in ("May", "Sep", "Oct") else "normal")

    # Annotate May peak & Sep dip
    ax.scatter([4], [rev_k[4]], color=TEAL, s=95, zorder=5)
    ax.annotate(
        "Peak: May ($53.2K | 105 orders)",
        xy=(4, rev_k[4]),
        xytext=(5.1, rev_k[4] + 3.5),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
        fontsize=8.8,
        fontweight="bold",
        color=DARK,
        bbox=dict(boxstyle="round,pad=0.3", fc="#ECFDF5", ec=TEAL, lw=0.8),
    )
    ax.scatter([8], [rev_k[8]], color=CORAL, s=95, zorder=5)
    ax.annotate(
        "Low: Sep ($23.6K | 65 orders)",
        xy=(8, rev_k[8]),
        xytext=(6.2, rev_k[8] - 7.5),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        fontsize=8.8,
        fontweight="bold",
        color=DARK,
        bbox=dict(boxstyle="round,pad=0.3", fc="#FFF7ED", ec=CORAL, lw=0.8),
    )

    ax.set_ylim(0, 64)
    ax.set_ylabel("Total Sales ($ Thousands USD)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "Retail Sales Peaked in May ($53.2K) and October ($46.6K), With a September Dip",
        fontsize=12.5,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Monthly Total Amount (USD), Retail Sales Dataset (2023–2024, 1,000 Transactions)  |  Total: $456.0K",
        fontsize=8.8,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart2_category_revenue(out_path):
    items = sorted(range(len(CATEGORIES)), key=lambda i: CAT_REV[i])
    cats = [CATEGORIES[i] for i in items]
    vals = [CAT_REV[i] / 1000.0 for i in items]
    colors = [CORAL if c == "Beauty" else BLUE for c in cats]

    fig, ax = plt.subplots(figsize=(9.5, 4.6), dpi=160)
    ax.barh(cats, vals, color=colors, height=0.52)
    clean_axes(ax, "x")
    for i, v in enumerate(vals):
        pct = v / 456.0 * 100
        ax.text(v + 2, i, f"${v:.1f}K ({pct:.1f}%)", va="center", fontsize=9.5, fontweight="bold", color=DARK)

    ax.set_xlim(0, 195)
    ax.set_xlabel("Total Sales ($ Thousands USD)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "Electronics ($156.9K) & Clothing ($155.6K) Slightly Outpace Beauty ($143.5K)",
        fontsize=12,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Total Sales by Product Category (USD), 1,000 Transactions  |  Revenue is balanced (~31%–34% each).",
        fontsize=8.8,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart3_gender_category(out_path):
    cats = ["Clothing", "Electronics", "Beauty"]
    fem = [CAT_GENDER_TXNS[c]["Female"] for c in cats]
    mal = [CAT_GENDER_TXNS[c]["Male"] for c in cats]

    fig, ax = plt.subplots(figsize=(9.5, 4.8), dpi=160)
    x = list(range(len(cats)))
    w = 0.34
    b1 = ax.bar([i - w / 2 for i in x], fem, width=w, color=TEAL, label="Female (51% of all orders)")
    b2 = ax.bar([i + w / 2 for i in x], mal, width=w, color=BLUE, label="Male (49% of all orders)")
    clean_axes(ax, "y")

    for bar in b1:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 3, f"{int(bar.get_height())}", ha="center", fontsize=9, fontweight="bold", color=DARK)
    for bar in b2:
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 3, f"{int(bar.get_height())}", ha="center", fontsize=9, fontweight="bold", color=DARK)

    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=10, fontweight="bold", color=DARK)
    ax.set_ylim(0, 210)
    ax.set_ylabel("Number of Orders", fontsize=9.5, color=DARK)
    ax.legend(frameon=False, loc="upper right", fontsize=9)

    fig.suptitle(
        "Female Shoppers Lead Beauty Orders (166 vs. 141), While Clothing & Electronics Are Even",
        fontsize=11.8,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Order Count by Product Category & Gender, 2023–2024  |  Total Spend: Female $232.8K vs. Male $223.2K.",
        fontsize=8.8,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_chart4_gender_spend(out_path):
    fig, ax = plt.subplots(figsize=(8.5, 4.4), dpi=160)
    vals = [v / 1000.0 for v in GENDER_REV]
    bars = ax.bar(GENDER_LABELS, vals, color=[TEAL, BLUE], width=0.42)
    clean_axes(ax, "y")
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + 5, f"${v:.1f}K", ha="center", fontsize=10, fontweight="bold", color=DARK)
    ax.set_ylim(0, 275)
    ax.set_ylabel("Total Sales ($ Thousands USD)", fontsize=9.5, color=DARK)
    fig.suptitle(
        "Female Customers Contribute $232.8K (51.1%) vs. Male $223.2K (48.9%)",
        fontsize=12,
        fontweight="bold",
        color=DARK,
        x=0.07,
        ha="left",
        y=0.96,
    )
    ax.set_title(
        "Total Sales by Gender (USD), 1,000 Transactions (2023–2024)",
        fontsize=9,
        color=GRAY,
        loc="left",
        pad=12,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def make_mistake_screenshots():
    # Mistake 1: Wrong Copy-Pasted Title & Axis Labels (actual bug in retail-sales-dataset.ipynb Cells 92-102)
    fig, ax = plt.subplots(figsize=(8.5, 5), dpi=150)
    ax.bar(CATEGORIES, [v / 1000.0 for v in CAT_REV], color=["#1f77b4", "#ff7f0e", "#2ca02c"])
    ax.set_title("Total Sales by Season", fontsize=12, fontweight="bold", color="#991B1B")
    ax.set_xlabel("Season")
    ax.set_ylabel("Total Amount")
    ax.text(0.5, 0.85, "MISTAKE 1: Copy-Pasted Wrong Title & Axis Labels\nChart shows Product Categories, but title & x-axis say 'Season'!", transform=ax.transAxes, ha="center", fontsize=9.5, color="#991B1B", bbox=dict(fc="#FEE2E2", ec="#991B1B"))
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_1_wrong_labels_copy_paste.png"), dpi=150)
    plt.close(fig)

    # Mistake 2: 12-Slice Pie Chart for Monthly Revenue + Rainbow Colors
    fig, ax = plt.subplots(figsize=(8, 6), dpi=150)
    ax.pie(MONTHLY_REV, labels=MONTHS, autopct="%1.1f%%", startangle=90)
    ax.set_title("MISTAKE 2: 12-Slice Pie Chart for Monthly Time Series\nDestroys chronological flow & makes May vs Oct hard to compare", fontsize=10.5, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_2_pie_for_time_series.png"), dpi=150)
    plt.close(fig)

    # Mistake 3: Truncated Y-Axis & Rainbow Bars on Gender Spend
    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    ax.bar(["Female", "Male"], [232.84, 223.16], color=["#FF00FF", "#00FF00"], edgecolor="black", linewidth=2)
    ax.set_ylim(215, 236)  # Truncated!
    ax.grid(True, color="black", linewidth=1.2)
    ax.set_ylabel("Sales ($K)")
    ax.set_title("MISTAKE 3: Truncated Y-Axis (Starts at $215K) & Harsh Colors\nMakes a 4% difference look like Female spends 2x more than Male", fontsize=10, fontweight="bold", color="#991B1B")
    plt.tight_layout()
    fig.savefig(os.path.join(MISTAKES_DIR, "mistake_3_truncated_gender_axis.png"), dpi=150)
    plt.close(fig)


def make_data_photos():
    # Photo 1: Dataset Profile & Summary Stats Card
    fig, ax = plt.subplots(figsize=(10.5, 5.2), dpi=160)
    ax.axis("off")
    ax.text(0.02, 0.92, "Retail Sales Dataset (retail-sales-dataset.ipynb) — Profile & KPI Snapshot", fontsize=13.5, fontweight="bold", color=DARK)
    ax.text(0.02, 0.85, "1,000 Transactions  |  9 Columns  |  0 Missing Values  |  Jan 1, 2023 – Jan 1, 2024", fontsize=10, color=GRAY)

    kpis = [
        ("Total Sales", "$456,000", BLUE),
        ("Avg Order Value", "$456.00", TEAL),
        ("Total Units", "2,514", BLUE),
        ("Avg Age", "41.4 yrs", GRAY),
        ("Avg Unit Price", "$179.89", CORAL),
    ]
    for i, (label, val, col) in enumerate(kpis):
        x0 = 0.02 + i * 0.195
        rect = plt.Rectangle((x0, 0.56), 0.175, 0.22, facecolor="#F9FAFB", edgecolor=col, linewidth=1.8)
        ax.add_patch(rect)
        ax.text(x0 + 0.0875, 0.69, val, ha="center", va="center", fontsize=12.5, fontweight="bold", color=col)
        ax.text(x0 + 0.0875, 0.60, label, ha="center", va="center", fontsize=9, color=GRAY)

    cols = ["Metric", "Count", "Mean", "Min", "Median (50%)", "Max"]
    tdata = [
        ["Age (Years)", "1,000", "41.39", "18", "42", "64"],
        ["Quantity (Units)", "1,000", "2.51", "1", "3", "4"],
        ["Price per Unit ($)", "1,000", "$179.89", "$25", "$50", "$500"],
        ["Total Amount ($)", "1,000", "$456.00", "$25", "$135", "$2,000"],
    ]
    tbl = ax.table(cellText=tdata, colLabels=cols, loc="bottom", bbox=[0.02, 0.06, 0.96, 0.42])
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(8.8)
    for (row_idx, _), cell in tbl.get_celld().items():
        if row_idx == 0:
            cell.set_facecolor(BLUE)
            cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor("#FFFFFF" if row_idx % 2 else "#F3F4F6")
        cell.set_edgecolor("#E5E7EB")

    fig.savefig(os.path.join(DATA_PHOTOS_DIR, "data_photo_1_profile_summary.png"), dpi=160)
    plt.close(fig)

    # Photo 2: Extract 1 original plot from retail-sales-dataset.ipynb (Cell 33: Monthly Total Amount)
    if os.path.exists(NB_PATH):
        with open(NB_PATH, "r", encoding="utf-8") as f:
            nb = json.load(f)
        for o in nb["cells"][33].get("outputs", []):
            if "data" in o and "image/png" in o["data"]:
                img_bytes = base64.b64decode(o["data"]["image/png"])
                with open(os.path.join(DATA_PHOTOS_DIR, "data_photo_2_original_notebook_plot.png"), "wb") as out_f:
                    out_f.write(img_bytes)
                break


def make_pdf_report(chart_paths, out_pdf):
    with PdfPages(out_pdf) as pdf:
        fig, ax = plt.subplots(figsize=(11, 8.5), dpi=150)
        ax.axis("off")
        ax.text(0.05, 0.92, "Retail Sales Dataset — Visual Storytelling Report (2023–2024)", fontsize=19, fontweight="bold", color=BLUE)
        ax.text(0.05, 0.87, "Task 23: Data Visualization & Storytelling  |  Source: retail-sales-dataset.ipynb (1,000 Orders)", fontsize=10.5, color=GRAY)

        story = [
            ("Executive Summary", "Across 1,000 retail transactions (Jan 2023 – Jan 2024), total revenue reached $456,000\nwith an average order value of $456 and 2,514 units sold."),
            ("1. Monthly Seasonality", "Sales peaked in May ($53.2K, 105 orders) and October ($46.6K, 96 orders), while September\nwas the slowest month ($23.6K, 65 orders)."),
            ("2. Balanced Category Mix", "Electronics ($156.9K, 34.4%), Clothing ($155.6K, 34.1%), and Beauty ($143.5K, 31.5%)\ncontribute almost equally to total revenue."),
            ("3. Gender & Category Affinity", "Female shoppers spent $232.8K (51.1%) vs. Male $223.2K (48.9%), with Female shoppers\nleading Beauty orders (166 vs. 141)."),
            ("4. Recommendations", "Run targeted promotions in September to smooth the seasonal dip, double down on May/Oct\ncampaigns, and tailor Beauty promotions to Female shoppers."),
        ]
        y = 0.78
        for title, body in story:
            ax.text(0.05, y, title, fontsize=12, fontweight="bold", color=DARK)
            ax.text(0.05, y - 0.045, body, fontsize=10, color="#374151", va="top")
            y -= 0.14
        pdf.savefig(fig)
        plt.close(fig)

        for p in chart_paths:
            img = plt.imread(p)
            fig, ax = plt.subplots(figsize=(11, 6.5), dpi=150)
            ax.imshow(img)
            ax.axis("off")
            plt.tight_layout()
            pdf.savefig(fig)
            plt.close(fig)


def main():
    c1 = os.path.join(SCREENSHOTS_DIR, "chart_1_monthly_sales_trend.png")
    c2 = os.path.join(SCREENSHOTS_DIR, "chart_2_category_revenue.png")
    c3 = os.path.join(SCREENSHOTS_DIR, "chart_3_gender_category_orders.png")
    c4 = os.path.join(SCREENSHOTS_DIR, "chart_4_gender_spend.png")

    make_chart1_monthly_sales(c1)
    make_chart2_category_revenue(c2)
    make_chart3_gender_category(c3)
    make_chart4_gender_spend(c4)
    make_mistake_screenshots()
    make_data_photos()
    make_pdf_report([c1, c2, c3, c4], os.path.join(BASE_DIR, "Retail_Sales_Visual_Report.pdf"))
    print("task23 visuals and PDF generated successfully!")


if __name__ == "__main__":
    main()
