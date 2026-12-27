"""Create two small, deterministic SVGs from the published measurement CSVs."""
import argparse
import csv
import hashlib
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
INK, MUTED, GRID = "#17212b", "#52606d", "#c5ced6"
BLUE, TEAL, AMBER, RED = "#1557a5", "#08776f", "#a85c00", "#b33a3a"


def element(parent, tag, **attributes):
    return ET.SubElement(parent, tag, {k.replace("_", "-"): str(v) for k, v in attributes.items()})


def figure(width, height, title, description, source):
    root = ET.Element("svg", {
        "xmlns": "http://www.w3.org/2000/svg", "viewBox": f"0 0 {width} {height}",
        "width": str(width), "height": str(height), "role": "img",
        "aria-labelledby": "title desc", "font-family": "Arial, sans-serif",
        "fill": INK,
    })
    element(root, "title", id="title").text = title
    element(root, "desc", id="desc").text = description
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    element(root, "metadata").text = f"Source: {source.relative_to(ROOT)}; SHA-256: {digest}"
    element(root, "rect", width=width, height=height, fill="#ffffff")
    return root


def text(root, x, y, value, size=15, color=INK, anchor="start", weight="normal"):
    element(root, "text", x=x, y=y, fill=color, font_size=size,
            font_weight=weight, text_anchor=anchor).text = value


def line(root, x1, y1, x2, y2, color=GRID, width=1):
    element(root, "line", x1=x1, y1=y1, x2=x2, y2=y2,
            stroke=color, stroke_width=width, stroke_linecap="round")


def mark(root, x, y, shape, color, size=6):
    if shape == "circle":
        element(root, "circle", cx=x, cy=y, r=size, fill=color, stroke="#ffffff", stroke_width=1)
    elif shape == "ring":
        element(root, "circle", cx=x, cy=y, r=size, fill="none", stroke=color, stroke_width=2)
    elif shape == "diamond":
        element(root, "path", d=f"M{x} {y-size} L{x+size} {y} L{x} {y+size} L{x-size} {y} Z",
                fill=color, stroke="#ffffff", stroke_width=1)
    elif shape == "cross":
        line(root, x-size, y-size, x+size, y+size, color, 2.5)
        line(root, x-size, y+size, x+size, y-size, color, 2.5)
    else:
        raise ValueError(shape)


def rows(path):
    with path.open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def fmt(value, decimals=2):
    return f"{value:.{decimals}f}".replace("-", "−")


def stereo():
    source = ROOT / "data/2026-12-26-monitoring/depth.csv"
    records = {row["name"]: row for row in rows(source)}
    before, after = records["offset"], records["offset_narrow"]
    assert before["gain_db"] == after["gain_db"]
    assert before["mid_dbfs"] == after["mid_dbfs"]
    title = "Different meters. Same mono."
    description = (
        "The two three-second cells have the same gain. Narrowing the Side component "
        "of an 18 ms offset from full to 25% changes Pearson correlation "
        f"from {before['lr_corr']} to {after['lr_corr']} and fold-down change "
        f"from {before['fold_db']} to {after['fold_db']} dB, "
        f"while Mid RMS remains {before['mid_dbfs']} dBFS."
    )
    root = figure(840, 370, title, description, source)
    text(root, 26, 36, title, 27, weight="bold")
    text(root, 26, 60, "18 ms left/right offset, then Side × 0.25 at fixed gain", 15, MUTED)
    mark(root, 34, 83, "circle", BLUE)
    text(root, 48, 88, "Original offset", 15)
    mark(root, 210, 83, "diamond", TEAL)
    text(root, 225, 88, "Narrowed offset", 15)

    panels = [
        ("L/R correlation", "Pearson r", "lr_corr", -1, 1, [-1, 0, 1], 3),
        ("Fold-down change", "Relative to stereo RMS (dB)", "fold_db", -4, 0, [-4, -2, 0], 2),
        ("Mid RMS", "(L + R) / 2  (dBFS)", "mid_dbfs", -45, -30, [-45, -40, -35, -30], 2),
    ]
    left, right = 326, 798
    for y, (label, unit, field, low, high, ticks, decimals) in zip((136, 219, 302), panels):
        def position(v):
            return round(left + (right-left) * (v-low)/(high-low), 2)

        text(root, 26, y-5, label, 18, weight="bold")
        text(root, 26, y+16, unit, 13, MUTED)
        line(root, left, y, right, y, GRID, 2)
        for tick in ticks:
            x = position(tick)
            line(root, x, y-5, x, y+6)
            text(root, x, y+25, fmt(tick, 0), 13, MUTED, "middle")
        a, b = float(before[field]), float(after[field])
        xa, xb = position(a), position(b)
        if a == b:
            mark(root, xa, y, "diamond", TEAL, 7)
            mark(root, xa, y, "ring", BLUE, 11)
            text(root, xa, y-17, "Both " + fmt(a, decimals), 16, INK, "middle", "bold")
        else:
            line(root, xa, y, xb, y, MUTED, 2)
            for val, x, shape, color in ((a, xa, "circle", BLUE), (b, xb, "diamond", TEAL)):
                mark(root, x, y, shape, color, 7)
                anchor = "end" if x > right-35 else "middle"
                text(root, x, y-17, fmt(val, decimals), 16, color, anchor, "bold")
    text(root, 26, 352, "Source: depth.csv · measured three-second cells, before PCM16 export", 13, MUTED)
    return root


def length():
    source = ROOT / "data/2026-12-26-astra/length.csv"
    records = rows(source)
    received = [r for r in records if r["status"] == "received"]
    omitted = [r for r in records if r["status"] == "omitted"]
    exposed = [r for r in records if r["status"] == "key_exposed"]
    assert len(received)+len(omitted)+len(exposed) == len(records)
    longest = max(received, key=lambda r: float(r["seconds"]))
    earliest = min(omitted, key=lambda r: float(r["seconds"]))
    title = "Audio receipt is not just file size"
    description = (
        f"{len(records)} audio items in one AW-01 Work tool-route session: "
        f"{len(received)} received and eligible for scoring, {len(omitted)} omitted, "
        f"{len(exposed)} received but key exposed. Longest eligible received item "
        f"{float(longest['seconds']):g} seconds, shortest omitted item "
        f"{float(earliest['seconds']):g} seconds. This is not a general model limit."
    )
    root = figure(840, 484, title, description, source)
    text(root, 26, 35, title, 27, weight="bold")
    text(root, 26, 59, f"AW-01 · ChatGPT Work tool route · {len(records)} items, one session", 15, MUTED)
    left, right, top, bottom = 87, 803, 100, 382
    max_min = max(20.5, max(float(r["seconds"]) for r in records)/60 + 0.5)
    max_mb = max(4, max(int(r["bytes"]) for r in records)/1e6 + 0.3)

    def x_pos(seconds):
        return round(left+(right-left)*(float(seconds)/60)/max_min, 2)

    def y_pos(byte_count):
        return round(bottom-(bottom-top)*(int(byte_count)/1e6)/max_mb, 2)

    text(root, 26, 89, "File size (MB, decimal)", 13, MUTED)
    for minute in range(0, int(max_min)+1, 4):
        x = x_pos(minute*60)
        line(root, x, top, x, bottom, GRID)
        text(root, x, bottom+22, str(minute), 13, MUTED, "middle")
    for mb in range(int(max_mb)+1):
        y = y_pos(mb*1_000_000)
        line(root, left, y, right, y, GRID)
        text(root, left-12, y+5, str(mb), 13, MUTED, "end")
    line(root, left, bottom, right, bottom, MUTED)
    line(root, left, top, left, bottom, MUTED)
    text(root, (left+right)/2, bottom+42, "Input duration (minutes)", 15, INK, "middle")

    for group, shape, color in ((received, "circle", BLUE), (exposed, "diamond", AMBER), (omitted, "cross", RED)):
        for row in group:
            mark(root, x_pos(row["seconds"]), y_pos(row["bytes"]), shape, color, 6)

    def clock(seconds):
        m, s = divmod(int(float(seconds)), 60)
        return f"{m}:{s:02d}"

    def callout(row, label, dx, dy, color, anchor):
        x, y = x_pos(row["seconds"]), y_pos(row["bytes"])
        text(root, x+dx, y+dy, label, 14, color, anchor, "bold")
        end_x = x+dx+(4 if anchor == "end" else -4)
        line(root, x, y, end_x, y+dy-4, color)

    callout(longest, f"{clock(longest['seconds'])} received · {longest['correct_of_5']}/5 markers",
            -20, 27, BLUE, "end")
    callout(earliest, f"{clock(earliest['seconds'])} omitted", 20, -22, RED, "start")
    if exposed:
        callout(exposed[0], f"{clock(exposed[0]['seconds'])} key exposed",
                -13, -17, AMBER, "end")

    for x, group, shape, color, caption in (
        (35, received, "circle", BLUE, "Received / scorable"),
        (303, omitted, "cross", RED, "Omitted"),
        (508, exposed, "diamond", AMBER, "Received / key exposed"),
    ):
        mark(root, x, 444, shape, color, 6)
        text(root, x+15, 449, f"{caption} ({len(group)})", 15)
    text(root, 26, 473, "Source: length.csv · nearby points can overlap · observed route only, not a duration limit", 13, MUTED)
    return root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT/"figures")
    parser.add_argument("--check", action="store_true", help="Verify that existing SVGs match the CSVs")
    args = parser.parse_args()
    for filename, root in (("stereo-narrowing.svg", stereo()), ("audio-receipt.svg", length())):
        ET.indent(root, space="  ")
        rendered = ET.tostring(root, encoding="utf-8", xml_declaration=True)+b"\n"
        target = args.output/filename
        if args.check:
            if not target.is_file() or target.read_bytes() != rendered:
                raise SystemExit(f"Outdated figure: {target}")
            print("OK:", target.name)
        else:
            args.output.mkdir(parents=True, exist_ok=True)
            target.write_bytes(rendered)
            print(target.name, len(rendered), "bytes")


if __name__ == "__main__":
    main()
