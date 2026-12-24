import json
import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

SUFFIXES = {
    "android": (".apk",),
    "windows": ("chrome-win.zip",),
    "linux": ("chrome-lin64.tar.gz", ".deb", ".rpm"),
}
NAMES = {"android": "Android", "windows": "Windows", "linux": "Linux"}
THEMES = {
    "light": {"ink": "#191919", "muted": "#666666", "grid": "#e4e4e4",
              "android": "#257de0", "windows": "#f47230", "linux": "#00b894"},
    "dark": {"ink": "#efefef", "muted": "#9c9c9c", "grid": "#30363d",
             "android": "#338ced", "windows": "#e76624", "linux": "#00a888"},
}
WEEKS_SHOWN = 26
WIDTH, HEIGHT = 760, 300
LEFT, RIGHT, TOP, BOTTOM = 52, 744, 84, 264


def platform_of(name):
    return next((p for p, s in SUFFIXES.items() if name.endswith(s)), None)


def read_counts(releases):
    counts = {}
    for release in releases:
        if release["draft"]:
            continue
        for asset in release["assets"]:
            platform = platform_of(asset["name"])
            if platform:
                counts[str(asset["id"])] = [platform, asset["download_count"]]
    return counts


def monday_of(day):
    return day - timedelta(days=day.weekday())


def update(state, counts, today):
    new = dict.fromkeys(SUFFIXES, 0)
    previous = state["counts"] if state else {}
    for asset, (platform, count) in counts.items():
        new[platform] += max(0, count - previous.get(asset, [platform, 0])[1])
    if state is None:
        return {"taken": today.isoformat(), "totals": new, "weeks": [], "counts": counts}

    taken = date.fromisoformat(state["taken"])
    start = monday_of(taken)
    if start == monday_of(today):
        return state
    weeks = state["weeks"]
    full_week = (monday_of(today) - start == timedelta(days=7)
                 and taken.weekday() <= 1 and today.weekday() <= 1)
    if full_week:
        weeks = weeks + [{"week": start.isoformat(), **new}]
    totals = {p: state["totals"][p] + new[p] for p in SUFFIXES}
    return {"taken": today.isoformat(), "totals": totals, "weeks": weeks, "counts": counts}


def axis_step(highest):
    raw = max(highest, 4) / 4
    power = 10 ** math.floor(math.log10(raw))
    return max(1, next(int(m * power) for m in (1, 2, 5, 10) if m * power >= raw))


def day_label(day):
    return f"{day.day} {day:%b}"


def draw(state, colors):
    by_week = {date.fromisoformat(w["week"]): w for w in state["weeks"]}
    last = max(by_week)
    first = max(min(by_week), last - timedelta(weeks=WEEKS_SHOWN - 1))
    slots = [first + timedelta(weeks=i) for i in range((last - first).days // 7 + 1)]
    sums = {day: sum(w[p] for p in SUFFIXES) for day, w in by_week.items() if day in slots}
    step = axis_step(max(sums.values()))
    top_value = step * max(1, math.ceil(max(sums.values()) / step))
    scale = (BOTTOM - TOP) / top_value
    band = (RIGHT - LEFT) / max(len(slots), 8)
    bar = min(24, band * 0.7)

    def text(x, y, content, color, size=12, anchor="start", weight=400):
        return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{colors[color]}" font-size="{size}" '
                f'text-anchor="{anchor}" font-weight="{weight}">{content}</text>')

    total = sum(state["totals"].values())
    taken = date.fromisoformat(state["taken"])
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" '
        f'font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Noto Sans, Helvetica, Arial, sans-serif">',
        f"<title>Kromite downloads per week: {sums[last]:,} in the week of {day_label(last)} {last.year}, "
        f"{total:,} in total</title>",
        text(8, 22, "Downloads per week", "ink", 16, weight=600),
        text(8, 42, f"{total:,} in total as of {day_label(taken)} {taken.year}, updates included", "muted"),
    ]
    x = RIGHT
    for platform in reversed(SUFFIXES):
        x -= 8 * len(NAMES[platform])
        out.append(text(x, 22, NAMES[platform], "muted"))
        out.append(f'<rect x="{x - 15:.1f}" y="12" width="10" height="10" rx="2" fill="{colors[platform]}"/>')
        x -= 30
    for value in range(0, top_value + 1, step):
        y = BOTTOM - value * scale
        out.append(f'<line x1="{LEFT}" x2="{RIGHT}" y1="{y:.1f}" y2="{y:.1f}" stroke="{colors["grid"]}"/>')
        out.append(text(LEFT - 8, y + 4, f"{value:,}", "muted", anchor="end"))

    label_every = math.ceil(len(slots) / 9)
    for i, day in enumerate(slots):
        center = LEFT + band * (i + 0.5)
        if (len(slots) - 1 - i) % label_every == 0:
            out.append(text(center, BOTTOM + 20, day_label(day), "muted", anchor="middle"))
        if day not in by_week:
            continue
        y = BOTTOM
        parts = [p for p in SUFFIXES if by_week[day][p]]
        for platform in parts:
            height = by_week[day][platform] * scale
            gap = 2 if y < BOTTOM and height > 3 else 0
            visible = height - gap
            radius = min(4, visible, bar / 2) if platform == parts[-1] else 0
            left, right, low, high = center - bar / 2, center + bar / 2, y - gap, y - height
            out.append(
                f'<path fill="{colors[platform]}" d="M{left:.1f},{low:.1f}V{high + radius:.1f}'
                f'Q{left:.1f},{high:.1f} {left + radius:.1f},{high:.1f}H{right - radius:.1f}'
                f'Q{right:.1f},{high:.1f} {right:.1f},{high + radius:.1f}V{low:.1f}Z"/>')
            y -= height
        if day == last:
            out.append(text(center, y - 7, f"{sums[day]:,}", "ink", anchor="middle", weight=600))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    folder = Path(sys.argv[1])
    releases = [r for page in json.load(sys.stdin) for r in page]
    counts = read_counts(releases)
    if not counts:
        sys.exit("no release file found")
    folder.mkdir(parents=True, exist_ok=True)
    state_file = folder / "downloads.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else None
    state = update(state, counts, datetime.now(timezone.utc).date())
    state_file.write_text(json.dumps(state, indent=1) + "\n")
    if state["weeks"]:
        for theme, colors in THEMES.items():
            (folder / f"downloads-{theme}.svg").write_text(draw(state, colors))


if __name__ == "__main__":
    main()
