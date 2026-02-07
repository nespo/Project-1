#!/usr/bin/env python3
"""Generate the filter suggestion table as Markdown.

No external dependencies required.
Run:
    python generate_filters.py
"""

def to_markdown_table(rows, headers):
    cols = len(headers)
    widths = [len(h) for h in headers]
    for r in rows:
        for i in range(cols):
            widths[i] = max(widths[i], len(str(r[i])))

    def fmt_row(r):
        return "| " + " | ".join(str(r[i]).ljust(widths[i]) for i in range(cols)) + " |"

    header_line = fmt_row(headers)
    sep_line = "| " + " | ".join("-" * widths[i] for i in range(cols)) + " |"
    body = "\n".join(fmt_row(r) for r in rows)
    return "\n".join([header_line, sep_line, body])

def main() -> None:
    filters = [
        ("100 Hz", "Low Pass (LPF)", "fc ≈ 150 Hz (passes 100 Hz, rejects ≥200 Hz)"),
        ("400 Hz", "High Pass (HPF)", "fc ≈ 350 Hz (passes 400 Hz, rejects ≤300 Hz)"),
        ("100 Hz and 200 Hz", "Low Pass (LPF)", "fc ≈ 250 Hz (passes 100 & 200 Hz, rejects ≥300 Hz)"),
        ("200 Hz", "Band Pass (BPF)", "fL ≈ 190 Hz, fH ≈ 210 Hz"),
        ("300 Hz", "Band Pass (BPF)", "fL ≈ 290 Hz, fH ≈ 310 Hz"),
        ("300 Hz and 400 Hz", "High Pass (HPF)", "fc ≈ 250 Hz (passes 300 & 400 Hz, rejects 100 & 200 Hz)"),
        ("200 Hz and 300 Hz", "Band Pass (BPF)", "fL ≈ 150 Hz, fH ≈ 350 Hz (passes 200 & 300 Hz, rejects 100 & 400 Hz)"),
        ("200 Hz, 300 Hz, and 400 Hz", "High Pass (HPF)", "fc ≈ 150 Hz (rejects 100 Hz, passes 200–400 Hz)"),
        ("100 Hz and 400 Hz", "Band Stop (BSF)", "stopband: fL ≈ 150 Hz, fH ≈ 350 Hz (rejects 200 & 300 Hz, passes 100 & 400 Hz)"),
    ]

    md = "# Filter Design Table\n\n"
    md += (
        "Assumption: the tones are exactly 100 Hz apart, so we choose cutoffs between tones "
        "(150 Hz, 250 Hz, 350 Hz) or narrow BPF windows around a single tone.\n\n"
    )
    md += to_markdown_table(
        filters,
        ["Frequency Component", "Filter Type", "Cutoff Frequency/Frequencies"]
    )
    md += "\n"

    with open("filters.md", "w", encoding="utf-8") as f:
        f.write(md)

    print("Wrote filters.md")

if __name__ == "__main__":
    main()
