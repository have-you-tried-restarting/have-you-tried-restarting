"""Makes the chart tool name every language, in two columns, and zoom in on recent weeks.

It has no setting for any of these.
"""
import sys

# the 3D grid starts here; the numbers still cover the full year
START = "2026-10-09"
# shortcut: only 16 weeks fit at this tile size, after that the oldest week drops off
MAX_WEEKS = 16

# shortcut: names 15 languages at most, the two columns hold 16 rows with "other"
EDITS = [
    # bigger tiles, placed between the languages and the radar
    ("const dx = width / 64;", "const dx = 36;"),
    ("const offsetX = dx * 7;", "const offsetX = 582;"),
    ("const offsetY = height - (weekcount + 7) * dy;", "const offsetY = 280;"),
    ("const week = Math.floor((toEpochDays(cal.date) - sundayOfFirstWeek) / 7);",
     f"const start = new Date('{START}');\n"
     "        if (cal.date < start) {\n            return;\n        }\n"
     "        const weekOf = (date) => Math.floor((toEpochDays(date) - sundayOfFirstWeek) / 7);\n"
     f"        const week = weekOf(cal.date) - Math.max(weekOf(start), weekcount - {MAX_WEEKS});\n"
     "        if (week < 0) {\n            return;\n        }"),
    ("createRadarContrib(svg, userInfo, radarX, 70,", "createRadarContrib(svg, userInfo, radarX + 80, 20,"),
    ("contributesLanguage.slice(0, 5)", "contributesLanguage.slice(0, 15)"),
    ("const offset = (row - languages.length) / 2 + 0.5;",
     "const perColumn = Math.ceil(languages.length / 2);\n"
     "    const offset = (row - perColumn) / 2 + 0.5;\n"
     "    const columnX = (d) => Math.floor(d.index / perColumn) * (height / row) * 4.8;"),
    (".attr('x', 0)\n        .attr('y', (d) => (d.index + offset)",
     ".attr('x', columnX)\n        .attr('y', (d) => (d.index % perColumn + offset)"),
    (".attr('x', fontSize * 1.2)\n        .attr('y', (d) => (d.index + offset)",
     ".attr('x', (d) => columnX(d) + fontSize * 1.2)\n        .attr('y', (d) => (d.index % perColumn + offset)"),
]

path = sys.argv[1]
with open(path, encoding="utf-8", newline="") as file:
    code = file.read()
for old, new in EDITS:
    assert code.count(old) == 1, f"the chart tool changed, cannot find: {old}"
    code = code.replace(old, new)
with open(path, "w", encoding="utf-8", newline="") as file:
    file.write(code)
