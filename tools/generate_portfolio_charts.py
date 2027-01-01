from pathlib import Path
from html import escape

BLUE = "#2563eb"
GREEN = "#059669"
ORANGE = "#d97706"

def chart(module, filename, title, subtitle, labels, values, unit, source, colors):

    folder = Path(module) / "pictures"
    folder.mkdir(parents=True, exist_ok=True)

    width = 1000
    height = 190 + len(labels) * 70
    maximum = max(float(v) for v in values)

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" rx="16" fill="#ffffff"/>',
        '<rect width="1000" height="8" fill="#2563eb"/>',
        f'<text x="35" y="52" font-family="Arial" font-size="27" font-weight="bold" fill="#0f172a">{escape(title)}</text>',
        f'<text x="35" y="82" font-family="Arial" font-size="15" fill="#64748b">{escape(subtitle)}</text>'
    ]

    for i, (label, value, color) in enumerate(zip(labels, values, colors)):
        y = 110 + i * 70
        bar = 540 * float(value) / maximum

        svg.extend([
            f'<text x="35" y="{y+24}" font-family="Arial" font-size="18" fill="#334155">{escape(label)}</text>',
            f'<rect x="310" y="{y}" width="540" height="38" rx="6" fill="#f1f5f9"/>',
            f'<rect x="310" y="{y}" width="{bar:.2f}" height="38" rx="3" fill="{color}"/>',
            f'<text x="865" y="{y+25}" font-family="Arial" font-size="17" font-weight="bold" fill="#0f172a">{value} {escape(unit)}</text>'
        ])

    svg.extend([
        f'<text x="35" y="{height-25}" font-family="Arial" font-size="13" fill="#64748b">Source: {escape(source)}</text>',
        '</svg>'
    ])

    (folder / filename).write_text("\n".join(svg), encoding="utf-8")
    print("CREATED:", folder / filename)

    return f"![{title}](pictures/{filename})"


sections = {}

def add(module, *args):
    image = chart(module, *args)
    sections.setdefault(module, []).append(image)


add(
    "Module03", "index-performance.svg",
    "Index Performance Comparison",
    "Single-day query execution time — lower is better",
    ["Without index", "With index"],
    [1.6560, 0.1103], "ms",
    "outputs/task2-benchmark.txt",
    [BLUE, GREEN]
)

add(
    "Module04", "trigger-performance.svg",
    "Trigger Performance Comparison",
    "10,000 records — execution time",
    ["Without triggers", "With triggers"],
    [10.539, 26.418], "ms",
    "outputs/task3-benchmark.txt",
    [BLUE, ORANGE]
)

add(
    "Module05", "normalization-performance.svg",
    "Normalization vs. Denormalization",
    "Median query execution time — lower is better",
    ["Normalized / indexed", "Denormalized / indexed",
     "Normalized / no index", "Denormalized / no index"],
    [48.407, 42.314, 49.838, 36.612], "ms",
    "outputs/benchmark-indexed.txt and benchmark-no-index.txt",
    [BLUE, GREEN, BLUE, GREEN]
)

add(
    "Module05", "storage-comparison.svg",
    "Storage Requirements",
    "Measured storage consumption",
    ["Normalized", "Denormalized"],
    [3992, 10832], "KB",
    "outputs/round5-results.txt",
    [BLUE, ORANGE]
)

add(
    "Module05", "update-cost.svg",
    "Update Cost Comparison",
    "Rows affected by updating one machine location",
    ["Normalized", "Denormalized"],
    [1, 4000], "rows",
    "outputs/round5-results.txt",
    [GREEN, ORANGE]
)

add(
    "Module06a", "analytical-performance.svg",
    "SQLite vs. DuckDB",
    "Analytical query median execution time",
    ["SQLite / Dashboard", "DuckDB / Dashboard",
     "SQLite / Monthly", "DuckDB / Monthly"],
    [1282.48, 7.43, 1415.94, 20.29], "ms",
    "outputs/race-verified.txt",
    [BLUE, GREEN, BLUE, GREEN]
)

add(
    "Module06a", "operational-performance.svg",
    "Operational Workload Comparison",
    "1,000 operations - different insert transaction behavior",
    ["SQLite / Insert", "DuckDB / Insert",
     "SQLite / Lookup", "DuckDB / Lookup"],
    [0.86, 190.21, 0.98, 112.72], "ms",
    "outputs/boundary-results.txt",
    [BLUE, GREEN, BLUE, GREEN]
)

add(
    "Module06b", "key-value-performance.svg",
    "SQLite vs. Shelve",
    "Key-value benchmark - different write batching",
    ["Shelve / Set", "SQLite / Set",
     "Shelve / Get", "SQLite / Get"],
    [0.891, 0.022, 0.069, 0.097], "s",
    "outputs/kv-results.txt",
    [ORANGE, BLUE, ORANGE, BLUE]
)

add(
    "FinalProject", "anomaly-distribution.svg",
    "UGUISU - Detected Type 2 Anomalies",
    "Shared team results across all five solar panels",
    ["23 October 2020", "13 February 2021", "10 April 2021"],
    [556, 594, 608], "rows",
    "TeamProject/SQL_HANDOFF.md",
    [BLUE, BLUE, BLUE]
)

for module, images in sections.items():
    p = Path(module) / "README.md"
    text = p.read_text(encoding="utf-8")

    heading = "## Visual Evidence"

    if heading not in text:
        text += "\n\n" + heading + "\n\n"
        text += "Visualizations based on documented experimental results.\n\n"
        text += "\n\n".join(images) + "\n"
        p.write_text(text.rstrip() + "\n", encoding="utf-8")

    print("README UPDATED:", module)

print("\nALL VISUALIZATIONS GENERATED")
