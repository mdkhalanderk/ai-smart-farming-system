"""
generate_styled_accuracy_charts.py

Generates publication-quality accuracy charts in the exact visual style requested:
- Single-panel Classifier Head Top-1 Accuracy (80 Epochs with Cosine Annealing) matching the uploaded loss chart
- Multi-Model Accuracy Across Evaluation Stages (Disease, Price, Yield, Overall) in the same clean modern aesthetic
"""

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJECT_ROOT = Path("E:/major-main/finalproject-main")
REPORTS_DIR = PROJECT_ROOT / "reports"
CHARTS_DIR = REPORTS_DIR / "charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)
FRONTEND_CHARTS_DIR = PROJECT_ROOT / "frontend" / "public" / "charts"
FRONTEND_CHARTS_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# Chart 1: Classifier Head Top-1 Accuracy (Exact 1:1 Match to Uploaded Style)
# ---------------------------------------------------------------------------
def generate_classifier_accuracy_curve():
    print("Generating Classifier Head Top-1 Accuracy Curve (1:1 style match)...")
    json_path = REPORTS_DIR / "history.json"
    with open(json_path, "r", encoding="utf-8") as f:
        hist_data = json.load(f)["history"]

    epochs = [h["epoch"] for h in hist_data]
    train_acc = [h["train_acc"] for h in hist_data]
    val_acc = [h["val_acc"] for h in hist_data]

    # Create figure with exact aspect ratio (near-square like the uploaded image)
    fig, ax = plt.subplots(figsize=(5.4, 5.0), dpi=300)

    # Style lines exactly as the uploaded loss image:
    # Training: Solid vivid blue
    # Validation: Dashed vivid red
    ax.plot(
        epochs,
        train_acc,
        label="Training Accuracy",
        color="#2563EB",
        linewidth=2.0,
        linestyle="-"
    )
    ax.plot(
        epochs,
        val_acc,
        label="Validation Accuracy",
        color="#DC2626",
        linewidth=2.0,
        linestyle="--"
    )

    # Bold 2-line title matching the uploaded image exactly
    ax.set_title(
        "Classifier Head Top-1 Accuracy\n(80 Epochs with Cosine Annealing)",
        fontsize=12.5,
        fontweight="bold",
        pad=12,
        color="#000000"
    )

    # Bold axis labels
    ax.set_xlabel("Training Epoch", fontsize=11, fontweight="bold", color="#000000", labelpad=8)
    ax.set_ylabel("Accuracy (%)", fontsize=11, fontweight="bold", color="#000000", labelpad=8)

    # Axis limits & ticks
    ax.set_xlim(-1, 83)
    ax.set_ylim(20, 102)

    # Light dashed grid on both X and Y
    ax.grid(True, linestyle="--", linewidth=0.8, color="#E2E8F0", alpha=0.9)
    ax.set_axisbelow(True)

    # Crisp border spines
    for spine in ax.spines.values():
        spine.set_color("#000000")
        spine.set_linewidth(1.0)

    # Legend in lower right (standard for upward accuracy curves)
    ax.legend(
        loc="lower right",
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor="#D1D5DB",
        framealpha=1.0,
        fontsize=10.0,
        borderpad=0.7,
        labelspacing=0.5
    )

    plt.tight_layout()

    out_file1 = CHARTS_DIR / "classifier_accuracy_curve.png"
    fig.savefig(out_file1, dpi=300, bbox_inches="tight")
    fig.savefig(FRONTEND_CHARTS_DIR / "classifier_accuracy_curve.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_file1}")


# ---------------------------------------------------------------------------
# Chart 2: Multi-Model Evaluation Accuracy Across Splits in the Same Style
# ---------------------------------------------------------------------------
def generate_multimodel_accuracy_curve():
    print("Generating Multi-Model Evaluation Accuracy Curve in the same aesthetic...")
    final_metrics_path = CHARTS_DIR / "final_metrics.json"
    with open(final_metrics_path, "r", encoding="utf-8") as f:
        metrics = json.load(f)["overall_system_accuracy_comparison"]

    stages = metrics["stages"]  # ["Training", "Validation", "Test"]
    disease_pts = metrics["disease_detection"]
    price_pts = metrics["price_forecasting"]
    yield_pts = metrics["yield_prediction"]
    overall_pts = metrics["overall_average"]

    fig, ax = plt.subplots(figsize=(6.2, 5.0), dpi=300)

    # 1. Disease Detection: Blue solid line with circle markers
    ax.plot(
        stages,
        disease_pts,
        color="#2563EB",
        linestyle="-",
        linewidth=2.2,
        marker="o",
        markersize=6.5,
        markerfacecolor="#2563EB",
        markeredgecolor="#1D4ED8",
        label="Disease Detection"
    )

    # 2. Price Forecasting: Red dashed line with square markers
    ax.plot(
        stages,
        price_pts,
        color="#DC2626",
        linestyle="--",
        linewidth=2.2,
        marker="s",
        markersize=6.5,
        markerfacecolor="#DC2626",
        markeredgecolor="#B91C1C",
        label="Price Forecasting"
    )

    # 3. Yield Prediction: Green dotted line with diamond markers
    ax.plot(
        stages,
        yield_pts,
        color="#16A34A",
        linestyle=":",
        linewidth=2.2,
        marker="D",
        markersize=6.5,
        markerfacecolor="#16A34A",
        markeredgecolor="#15803D",
        label="Yield Prediction"
    )

    # 4. Overall Average: Purple dash-dot line with triangle markers
    ax.plot(
        stages,
        overall_pts,
        color="#7C3AED",
        linestyle="-.",
        linewidth=2.4,
        marker="^",
        markersize=7.5,
        markerfacecolor="#7C3AED",
        markeredgecolor="#6D28D9",
        label="Overall System Average"
    )

    # Value callouts with collision offsets
    for i in range(3):
        items_at_x = [
            {"val": disease_pts[i], "color": "#1D4ED8"},
            {"val": price_pts[i], "color": "#B91C1C"},
            {"val": yield_pts[i], "color": "#15803D"},
            {"val": overall_pts[i], "color": "#6D28D9"},
        ]
        items_at_x.sort(key=lambda item: item["val"])

        for item in items_at_x:
            item["dx"] = 8.0
            item["dy"] = 0.0

        j = 0
        while j < len(items_at_x) - 1:
            if (items_at_x[j + 1]["val"] - items_at_x[j]["val"]) <= 2.0:
                items_at_x[j + 1]["dy"] = 7.0
                items_at_x[j]["dy"] = -7.0
                j += 2
            else:
                j += 1

        for item in items_at_x:
            ax.annotate(
                f"{item['val']:.2f}%",
                (i, item["val"]),
                xytext=(item["dx"], item["dy"]),
                textcoords="offset points",
                fontsize=9.0,
                fontweight="bold",
                color=item["color"],
                ha="left",
                va="center"
            )

    # Title & Labels in the requested style
    ax.set_title(
        "System Evaluation Accuracy by Data Split\n(Disease Detection, Price Forecasting & Crop Yield)",
        fontsize=12.0,
        fontweight="bold",
        pad=12,
        color="#000000"
    )
    ax.set_xlabel("Data Split", fontsize=11, fontweight="bold", color="#000000", labelpad=8)
    ax.set_ylabel("Accuracy (%)", fontsize=11, fontweight="bold", color="#000000", labelpad=8)

    ax.set_ylim(75, 103)
    ax.set_xlim(-0.15, 2.60)

    # Light dashed grid
    ax.grid(True, linestyle="--", linewidth=0.8, color="#E2E8F0", alpha=0.9)
    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_color("#000000")
        spine.set_linewidth(1.0)

    ax.legend(
        loc="upper right",
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor="#D1D5DB",
        framealpha=1.0,
        fontsize=9.5
    )

    plt.tight_layout()

    out_file2 = CHARTS_DIR / "accuracy_line.png"
    fig.savefig(out_file2, dpi=300, bbox_inches="tight")
    fig.savefig(FRONTEND_CHARTS_DIR / "accuracy_line.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {out_file2}")


if __name__ == "__main__":
    generate_classifier_accuracy_curve()
    generate_multimodel_accuracy_curve()
    print("All styled accuracy charts successfully generated!")
