"""Render the published pilot counts as a PNG."""
import argparse
import json
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

OUTCOMES = [
    ("passed", "Passed", "#0B7169"),
    ("recurring_error", "Same incorrect interpretation", "#976131"),
    ("other_incorrect", "Other incorrect answers", "#A77852"),
    ("no_gradable_answer", "No gradable answer", "#627286"),
]
INK, TEXT, BG, GRID = "#102743", "#344B62", "#F5F7FA", "#DDE4ED"


def validate(data):
    total = data["scored_attempts"]
    models = data["models"]
    counts = data["outcomes"]
    if (
        sum(counts.values()) != total
        or len(models) != data["model_count"]
        or len({row["model"] for row in models}) != len(models)
        or sum(row["attempts"] for row in models) != total
        or any(row["attempts"] != data["attempts_per_model"] for row in models)
        or any(not 0 <= row["passed"] <= row["attempts"] for row in models)
        or sum(row["passed"] for row in models) != counts["passed"]
    ):
        raise ValueError("Aggregate counts do not reconcile")


def draw(data, output):
    validate(data)
    counts = data["outcomes"]
    models = data["models"]
    total = data["scored_attempts"]
    fig = plt.figure(figsize=(10, 10.75), facecolor=BG, dpi=170)

    def write(x, y, label, size, *, color=INK, weight="normal"):
        fig.text(x, y, label, fontsize=size, color=color, fontweight=weight, va="center")

    write(.075, .955, "STRUCTURAL BIOLOGY  /  AI EVALUATION", 11, color="#0B7169", weight="bold")
    write(.075, .902, "How often did AI agents pass?", 30, weight="bold")
    write(.075, .86, f"{data['task_count']} held-out task   ·   {data['model_count']} models   ·   {data['attempts_per_model']} attempts per model", 15, color=TEXT)
    write(.075, .792, f"{counts['passed']} / {total} passed", 31, color="#0B7169", weight="bold")

    ax = fig.add_axes([.075, .718, .85, .029], facecolor=BG)
    start = 0
    for key, _, color in OUTCOMES:
        ax.barh(0, counts[key], height=1, left=start, color=color, edgecolor=BG, linewidth=2)
        start += counts[key]
    ax.set(xlim=(0, total), ylim=(-.5, .5))
    ax.axis("off")

    for i, (key, label, color) in enumerate(OUTCOMES):
        x = .075 + (i % 2) * .475
        y = .68 - (i // 2) * .038
        write(x, y, str(counts[key]), 16, color=color, weight="bold")
        write(x + .047, y, label, 13, color=TEXT)

    fig.add_artist(plt.Line2D([.075, .925], [.592, .592], color=GRID, transform=fig.transFigure))
    write(.075, .547, "Passes by model", 21, weight="bold")
    ax = fig.add_axes([.075, .123, .85, .377], facecolor=BG)
    for i, row in enumerate(models):
        label, passed, attempts = row["model"], row["passed"], row["attempts"]
        y = len(models) - 1 - i
        ax.axhline(y - .5, color=GRID, linewidth=.75)
        ax.text(0, y, label, color=INK, va="center", fontsize=15)
        for slot in range(attempts):
            color = "#0B7169" if slot < passed else GRID
            ax.barh(y, .105, left=.55 + slot * .114, color=color, height=.38)
        ax.text(.994, y, f"{passed} / {attempts}", ha="right", va="center",
                fontsize=15, fontweight="bold", color="#0B7169" if passed else TEXT)
    ax.set(xlim=(0, 1), ylim=(-.5, len(models) - .5))
    ax.axis("off")

    write(.075, .079, "One task and three attempts per model. Counts describe this pilot.", 12, color=TEXT)
    write(.075, .049, "Model names are run labels. The original task is held out.", 12, color=TEXT)

    buffer = BytesIO()
    fig.savefig(buffer, format="png", facecolor=BG)
    plt.close(fig)
    buffer.seek(0)
    with Image.open(buffer) as rendered:
        rendered.convert("RGB").save(output, optimize=True)


def main():
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=root / "pilot_aggregate.json")
    parser.add_argument("--output", type=Path, default=root / "pilot-summary.png")
    args = parser.parse_args()
    draw(json.loads(args.input.read_text(encoding="utf-8")), args.output)


if __name__ == "__main__":
    main()
