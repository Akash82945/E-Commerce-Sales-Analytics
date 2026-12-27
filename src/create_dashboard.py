"""Build the sales dashboard.

Writes images/dashboard_overview.png (static) and output/dashboard_master.html
(interactive) from the CSV files in data/.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import plotly.graph_objects as go
from plotly.offline import get_plotlyjs
from matplotlib.patches import FancyBboxPatch

from build_report import ROOT, load, metrics

BG, CARD, GRID = "#f6eee3", "#fffaf3", "#d9c8ba"
TEXT, MUTED = "#38263b", "#796762"
BLUE, TEAL = "#a44663", "#c46c40"
TITLE = "Commerce performance & customer intelligence"


def money(value):
    return f"${value / 1000:,.0f}K"


def segment(row):
    if row.recency <= 30 and row.frequency >= 3 and row.monetary >= 500:
        return "Champions"
    if row.recency <= 90 and row.frequency >= 2:
        return "Loyal"
    if row.frequency == 1:
        return "Potential"
    if row.recency > 180:
        return "At-Risk"
    return "Moderate"


def prepare():
    _, orders, _ = load()
    done = orders[orders["order_status"].isin(["Completed", "Shipped"])]
    last = orders["order_date"].max()

    monthly = done.groupby(done["order_date"].dt.to_period("M"))["total_amount"].sum()
    if last < last + pd.offsets.MonthEnd(0):  # leave out an unfinished month
        monthly = monthly.iloc[:-1]
    monthly.index = monthly.index.strftime("%b %y")

    rfm = done.groupby("customer_id").agg(
        recency=("order_date", lambda d: (last - d.max()).days),
        frequency=("order_id", "count"),
        monetary=("total_amount", "sum"),
    )
    m = metrics()
    kpis = [
        ("Revenue", f"${m['revenue'] / 1e6:.2f}M", "Completed and shipped orders"),
        ("Average order value", f"${m['aov']:,.0f}", "Per completed or shipped order"),
        ("Fulfilled orders", f"{m['fulfilled']:.1%}", f"Share of {m['orders']:,} orders"),
        ("Repeat buyers", f"{m['repeat']:.1%}", f"Of {m['buyers']} buyers"),
    ]
    bars = [
        ("Revenue by category", m["category"], money, BLUE),
        ("Revenue by country", m["country"], money, BLUE),
        ("Customer segments (buyers)", rfm.apply(segment, axis=1).value_counts(), "{:,.0f}".format, TEAL),
        ("Order status (share of orders)", m["status"], "{:.1%}".format, TEAL),
    ]
    period = f"{m['start']} to {m['end']}  |  Synthetic practice data"
    return period, kpis, monthly, bars


def save_png(period, kpis, monthly, bars):
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TEXT})
    fig = plt.figure(figsize=(16, 13), facecolor=BG)

    def card(x, y, w, h):
        fig.patches.append(FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.003",
            transform=fig.transFigure, facecolor=CARD, edgecolor=GRID, zorder=-1))

    def axes(x, y, w, h):
        ax = fig.add_axes([x, y, w, h], facecolor=CARD)
        ax.tick_params(length=0, colors=MUTED, labelsize=11)
        for spine in ax.spines.values():
            spine.set_visible(False)
        return ax

    fig.text(0.03, 0.958, TITLE, fontsize=27, fontweight="bold", fontfamily="DejaVu Serif")
    fig.text(0.03, 0.933, period, fontsize=12, color=MUTED)

    for i, (label, value, note) in enumerate(kpis):
        x = 0.03 + i * 0.2385
        card(x, 0.815, 0.2245, 0.095)
        fig.text(x + 0.015, 0.885, label, fontsize=12, color=MUTED)
        fig.text(x + 0.015, 0.845, value, fontsize=26, color=BLUE if i == 0 else TEXT, fontweight="bold")
        fig.text(x + 0.015, 0.825, note, fontsize=10, color=MUTED)

    card(0.03, 0.555, 0.94, 0.24)
    fig.text(0.045, 0.77, "Monthly revenue (full months)", fontsize=14, fontweight="bold")
    ax = axes(0.075, 0.585, 0.875, 0.165)
    x = range(len(monthly))
    ax.plot(x, monthly.values, color=BLUE, linewidth=2.5, marker="o", markersize=5)
    ax.fill_between(x, monthly.values, color=BLUE, alpha=0.15)
    ax.set_xticks(list(x), monthly.index)
    ax.set_ylim(0, monthly.max() * 1.18)
    ax.yaxis.set_major_formatter(lambda v, _: money(v))
    ax.grid(axis="y", color=GRID)
    peak = monthly.values.argmax()
    ax.annotate(f"Peak {money(monthly.max())}", (peak, monthly.max()), xytext=(0, 9),
                textcoords="offset points", ha="center", fontsize=11, fontweight="bold")

    spots = [(0.03, 0.29), (0.507, 0.29), (0.03, 0.025), (0.507, 0.025)]
    for (left, bottom), (title, data, fmt, colour) in zip(spots, bars):
        card(left, bottom, 0.463, 0.25)
        fig.text(left + 0.015, bottom + 0.222, title, fontsize=14, fontweight="bold")
        ax = axes(left + 0.137, bottom + 0.012, 0.27, 0.195)
        ax.barh(range(len(data)), data.values, color=colour, height=0.62)
        ax.set_yticks(range(len(data)), data.index)
        ax.invert_yaxis()
        ax.set_xticks([])
        ax.set_xlim(0, data.max() * 1.24)
        for i, value in enumerate(data.values):
            ax.annotate(fmt(value), (value, i), xytext=(6, 0), textcoords="offset points",
                        va="center", fontsize=11)

    path = ROOT / "images" / "dashboard_overview.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=120, facecolor=BG)
    from PIL import Image
    with Image.open(path) as im:
        rgb = im.convert("RGB")
    rgb.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, optimize=True)
    plt.close(fig)
    return path


def chart(trace, height, **layout):
    fig = go.Figure(trace)
    fig.update_layout(
        height=height, margin=dict(l=10, r=60, t=10, b=10), paper_bgcolor=CARD,
        plot_bgcolor=CARD, font=dict(color=MUTED), **layout)
    return fig.to_html(full_html=False, include_plotlyjs=False,
                       config={"displayModeBar": False, "responsive": True})


def panel(title, body, wide=False):
    return f'<section class="card{" wide" if wide else ""}"><h2>{title}</h2>{body}</section>'


def save_html(period, kpis, monthly, bars):
    cards = "".join(
        f'<div class="card"><span>{label}</span><strong>{value}</strong><span>{note}</span></div>'
        for label, value, note in kpis)
    trend = go.Scatter(
        x=list(monthly.index), y=list(monthly.values), mode="lines+markers",
        line=dict(color=BLUE, width=3), fill="tozeroy", fillcolor="rgba(164,70,99,0.15)",
        hovertemplate="%{x}: $%{y:,.0f}<extra></extra>")
    panels = panel("Monthly revenue (full months)", chart(
        trend, 300, xaxis=dict(showgrid=False),
        yaxis=dict(gridcolor=GRID, tickprefix="$", zeroline=False, rangemode="tozero")), wide=True)
    for title, data, fmt, colour in bars:
        labels = [fmt(v) for v in data.values]
        trace = go.Bar(
            x=list(data.values), y=list(data.index), orientation="h", marker_color=colour,
            text=labels, textposition="outside", cliponaxis=False,
            textfont=dict(color=TEXT), hovertemplate="%{y}: %{text}<extra></extra>")
        panels += panel(title, chart(
            trace, 320, xaxis=dict(visible=False),
            yaxis=dict(autorange="reversed", automargin=True)))

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title>
<script>{get_plotlyjs()}</script>
<style>
body {{ margin:0; padding:24px; background:{BG}; color:{TEXT}; font-family:Arial,sans-serif; }}
main {{ max-width:1200px; margin:auto; }}
h1 {{ margin:0 0 4px; font-family:Georgia,serif; font-size:36px; }} h2 {{ margin:0 0 8px; font-size:16px; }}
p, span {{ color:{MUTED}; }} span {{ display:block; font-size:13px; }}
.kpis, .grid {{ display:grid; gap:16px; margin-top:16px; }}
.kpis {{ grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); }}
.grid {{ grid-template-columns:repeat(2,minmax(0,1fr)); }}
.card {{ background:{CARD}; border:1px solid {GRID}; border-radius:4px; padding:18px; }}
.wide {{ grid-column:1/-1; }}
strong {{ display:block; font-size:30px; margin:6px 0; color:{BLUE}; }}
.kpis .card {{ border-top:4px solid {TEAL}; }}
@media (max-width:760px) {{ .grid {{ grid-template-columns:minmax(0,1fr); }} body {{ padding:12px; }} }}
</style>
</head>
<body>
<main>
<h1>{TITLE}</h1>
<p>{period}</p>
<div class="kpis">{cards}</div>
<div class="grid">{panels}</div>
</main>
</body>
</html>
"""
    path = ROOT / "output" / "dashboard_master.html"
    path.parent.mkdir(exist_ok=True)
    path.write_text(html, encoding="utf-8")
    return path


def main():
    data = prepare()
    print("Saved:", save_png(*data))
    print("Saved:", save_html(*data))


if __name__ == "__main__":
    main()

