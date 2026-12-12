from datetime import date, datetime, timedelta
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo

START = date(2026, 12, 11)
DECK = [row.split("|") for row in Path("deck.txt").read_text(encoding="utf8").splitlines()]
PHASES = ["🌑 new moon", "🌒 waxing crescent", "🌓 first quarter", "🌔 waxing gibbous",
          "🌕 full moon", "🌖 waning gibbous", "🌗 last quarter", "🌘 waning crescent"]


def rotation(cycle):
    # Stable shuffle across Python versions. Preserve the launch-day draw.
    order = sorted(range(78), key=lambda i: sha256(f"{cycle}:{i}".encode()).digest())
    if cycle == 0:
        order.remove(2)
        order.insert(0, 2)
    return order


def draw(day):
    cycle, pos = divmod((day - START).days, 78)
    order = rotation(cycle)
    if cycle and order[0] == rotation(cycle - 1)[-1]:
        order[0], order[1] = order[1], order[0]
    return DECK[order[pos]]


def phase(day):
    # Approximate at 17:00 UTC using the Jan 6, 2000 new moon and mean lunation.
    age = (day - date(2000, 1, 6)).days - 1.23 / 24
    return PHASES[round(age * 8 / 29.530588853) % 8]


def publish(day):
    image, name, keys, verse = draw(day)
    block = f"""<!-- daily -->
<p align="center">✧　☽　✧</p>
<p align="center"><img src="./cards/{image}" width="210" alt="{name} — upright"></p>
<p align="center"><strong>{name}</strong><br><code>{keys}</code></p>
<p align="center"><em>{verse}</em></p>
<p align="center"><sub>{day:%B %d, %Y} · new york　{phase(day)}　·　<a href="./archive.md">lunar archive</a></sub></p>
<!-- /daily -->"""
    readme = Path("README.md")
    text = readme.read_text(encoding="utf8")
    start = text.index("<!-- daily -->")
    end = text.index("<!-- /daily -->", start) + len("<!-- /daily -->")
    readme.write_bytes((text[:start] + block + text[end:]).encode())
    rows = ["# ☽ lunar archive ☾", "", "Upright draws · New York dates · approximate moon phases", "",
            "Date | Card | Moon | Reflection", "--- | --- | --- | ---"]
    for offset in range(min(30, (day - START).days + 1)):
        d = day - timedelta(days=offset)
        image, name, _, verse = draw(d)
        rows.append(f"{d} | [{name}](./cards/{image}) | {phase(d)} | {verse}")
    rows += ["", "Illustrations by Pamela Colman Smith for the 1909 Rider–Waite–Smith deck. "
             "Scans restored by [Steve P.](https://steve-p.org/cards/RWSa.html) via "
             "[mixvlad/TarotCards](https://github.com/mixvlad/TarotCards/tree/840b84d012c6b74dc1634fa2d00d1b21f5b28093/tarot/rider-waite/720px).", ""]
    Path("archive.md").write_bytes("\n".join(rows).encode())


if __name__ == "__main__":
    publish(datetime.now(ZoneInfo("America/New_York")).date())
