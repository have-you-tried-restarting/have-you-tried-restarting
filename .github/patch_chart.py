"""Makes the chart tool name every language, in two columns, zoom in on
the busy weeks, and breathe.

It has no setting for any of these.
"""
import sys

# The 3D grid starts here and grows each week; the numbers still cover the full year.
# GitHub only gives one year, so after that the oldest week drops off.
START = "2026-10-09"

# shortcut: names 15 languages at most, the two columns hold 16 rows with "other"
EDITS = [
    # big tiles that shrink once the grid would run off the picture, centred on (726, 488)
    ("const dx = width / 64;",
     f"const start = new Date('{START}');\n"
     "    const firstWeek = Math.max(0, Math.floor((toEpochDays(start) - sundayOfFirstWeek) / 7));\n"
     "    const span = weekcount - firstWeek + 7;\n"
     "    const dx = Math.min(36, 1068 / span);"),
    ("const offsetX = dx * 7;", "const offsetX = 726 - (span / 2 - 6) * dx;"),
    ("const offsetY = height - (weekcount + 7) * dy;", "const offsetY = 488 - (span / 2) * dy;"),
    ("const week = Math.floor((toEpochDays(cal.date) - sundayOfFirstWeek) / 7);",
     "if (cal.date < start) {\n            return;\n        }\n"
     "        const week = Math.floor((toEpochDays(cal.date) - sundayOfFirstWeek) / 7) - firstWeek;"),
    # breathing: each green drifts towards the next one and back, in a wave across the grid
    ("    cssColors.push(createColors(settings));\n",
     "    cssColors.push(createColors(settings));\n"
     "    const greens = settings.contribColors;\n"
     "    cssColors.push('@media (prefers-reduced-motion: no-preference) {');\n"
     "    [1, 2, 3, 4].forEach((i) => {\n"
     "        const inhale = d3.interpolateRgb(greens[i], greens[i === 4 ? 3 : i + 1])(0.7);\n"
     "        [['top', DARKER_TOP], ['left', DARKER_LEFT], ['right', DARKER_RIGHT]].forEach(([side, darker]) => {\n"
     "            cssColors.push(`.cont-${side}-${i} { animation: ${side}${i} 5s ease-in-out var(--wave) infinite; }`,"
     " `@keyframes ${side}${i} { 50% { fill: ${d3.rgb(inhale).darker(darker)}; } }`);\n"
     "        });\n"
     "    });\n"
     "    cssColors.push('}');\n"),
    ("const bar = group\n            .append('g')\n",
     "const bar = group\n            .append('g')\n"
     "            .attr('style', `--wave:-${((week + dayOfWeek) * 0.25) % 5}s`)\n"),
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
