#!/usr/bin/env python3
"""numbers.py: draws the profile's three benchmark images.

    numbers.py OUTDIR
    numbers.py --check    holds each figure of GAINS and of the README's table OBVIOUS and of its SENTENCES to its changelog entry

Writes headline.svg (four figures), start-up.svg (the time from start to
exit of `hello`, side by side) and gains.svg (what single changes left of the
cycles) into OUTDIR, each twice, NAME.svg for GitHub's dark theme and
NAME-light.svg for its light one.

The gains are copied from the "Unreleased" part of two changelogs, cig-script's
and cig-compile's, each from the entry that GAINS names. Each was measured
against the build before it, so they don't multiply.

Every other number is copied from cig-script's benchmark paper,
docs/BENCHMARKS-2026-11-26.md: the headline figures from its summary and its
table of time ÷ theirs (rows "stage c" and "cig run"), the start-up times from
its table "Every program", row `hello`, each the median of 42 timed runs (21
rounds in each of two passes).
"""
import os
import re
import sys
import urllib.request
from xml.sax.saxutils import escape

PAPER = "cig-script docs/BENCHMARKS-2026-11-26.md"
SANS = "ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

HEADLINE = [  # (figure, what it is, over what)
    ("0.94×", "Lua 5.4's time", "18 programs, stage c"),
    ("0.45×", "CPython 3.12's time", "stage c, faster on 20 of 21"),
    ("0.62×", "CPython's, under cig run", "faster on 19 of 21"),
    ("2.0 ms", "hello, compiled", "CPython 7.7, Node 48.8"),
]

START_UP = [  # (side, median ms, cig's own)
    ("Lua 5.4", 1.6, False),
    ("Rust", 1.6, False),
    ("LuaJIT 2.1", 1.6, False),
    ("cig, compiled (stage c)", 2.0, True),
    ("cig run", 2.4, True),
    ("CPython 3.12", 7.7, False),
    ("Node 18", 48.8, False),
]

GAINS = [  # (the change, what was measured, cycles after ÷ before, the changelog's entry)
    ("machine code calls machine code", "twelve programs of Are We Fast Yet, three smaller changes with it", 0.45,
     "cig-compile: Machine code calls machine code, and a module has one plan"),
    ("machine code from a picture of the whole frame", "the same twelve", 0.71,
     "cig-compile: Machine code is made from a picture of the frame"),
    ("methods called straight from an object", "the same twelve, one more change with it", 0.86,
     "cig-compile: Machine code calls a function that lies in a map"),
    ("lists and maps made by machine code", "the same twelve, one more change with it", 0.82,
     "cig-compile: Machine code fills lists and maps by itself"),
    ("larger functions written where they're called", "Bounce", 0.64,
     "cig-compile: Larger functions are written where they are called"),
    ("a try that costs nothing until something is raised", "a script that turns texts into numbers", 0.63,
     "cig-script: A try costs nothing until something is raised"),
    ("texts compared in the machine code", "a program that parses JSON", 0.52,
     "cig-compile: Texts are compared and loaded by machine code"),
    ("a place learns the shape it makes", "an object that gets eight fields", 0.31,
     "cig-script: A field that's added costs what one that's changed does"),
    ("JSON read in one pass of cig's own", "six kinds of texts", 0.55,
     "cig-script: cig reads JSON by itself"),
    ("texts compared eight bytes at a time", "== and < of names of 47 characters", 0.40,
     "cig-script: Two texts are compared eight bytes at a time in every release for Linux"),
    ("JSON written straight from the values", "a list of records", 0.31,
     "cig-script: json.stringify and json.save write the text from the values"),
    ("a list sorted by numbers that stand for its keys", "ten thousand numbers or names", 0.24,
     "cig-script: A long list is sorted in a quarter of the time"),
    ("a function handed to map, called in one go", "ten items through x + 1", 0.44,
     "cig-script: A builtin makes its calls of a function in one go"),
    ("a finally written out on every way", "a loop with one in each turn", 0.18,
     "cig-script: A finally costs nothing beside what it does"),
    ("the fields of an object in its own block", "seven programs of Are We Fast Yet", 0.85,
     "cig-compile: The fields of an object lie in its block"),
    ("a number that may be of two kinds, taken for a float", "two tables multiplied", 0.62,
     "cig-compile: A number that may be an int or a float is taken for a float"),
    ("a text made longer where it lies", "a script that reads a table by its characters", 0.70,
     "cig-compile: A text that grows is made longer by machine code"),
    ("a list's last item handed over", "a script that finds its ways through a graph", 0.82,
     "cig-compile: xs.pop() is machine code's"),
    ("an object gets its fields one after the other", "one of three fields", 0.17,
     "cig-compile: An object gets its fields without the runtime"),
    ("map and filter are loops where they're called", "a script that fills a template", 0.81,
     "cig-compile: map and filter are loops in machine code"),
    ("a key is found with one look", "counts.inc(word)", 0.81,
     "cig-script: A key is found with one look"),
    ("a build holds what the runs met, and no more", "the first runs of 27 programs", 0.93,
     "cig-compile: A build from a profile holds what the runs met"),
    ("a question that only chooses, made without a jump", "a script that finds its ways through a graph", 0.87,
     "cig-compile: A question that only chooses is no jump"),
    ("what stays the same in a loop, read once", "NBody of Are We Fast Yet", 0.86,
     "cig-compile: What stays the same in a loop is read once"),
    ("a function made on the way, with no frame for it", "an object with two functions, made, used and let go", 0.61,
     "cig-compile: A function that a script makes on the way costs much less"),
    ("a large program reads the machine code that it calls", "cig-orchestrator help, compiled", 0.58,
     "cig-script: A large compiled program starts sooner"),
    ("a value that moves takes its holder along", "Towers of Are We Fast Yet", 0.62,
     "cig-compile: A value that moves takes its holder along"),
    ("who knows the answer goes past the question", "Json of Are We Fast Yet", 0.95,
     "cig-compile: Who knows the answer goes past the question"),
    ("what every function needs has a register for good", "Towers of Are We Fast Yet", 0.84,
     "cig-compile: Functions call each other for less"),
    ("a list of n times the same, made once", "rows of a computed length", 0.79,
     "cig-compile: [0].repeat(n) makes one list"),
]

OBVIOUS = [  # (how the README's row begins, its two figures, what the changelog says, the changelog's entry)
    ("| `out += \"ab\"` |", "| 855 ms | 9 ms |", "took 855 ms and takes 9",
     "cig-script: A text that grows in a loop is no longer copied each time"),
    ("| `out = \"${out}${price},\"`", "| 7.1 s | 0.02 s |", "80,000 times took 7.1 seconds and takes 0.02",
     "cig-script: Six more things that took time by the square of their length don't any more"),
    ("| `xs = xs + [x]` |", "| 3.5 s | 0.004 s |", "80,000 times took 3.5 seconds and takes 0.004",
     "cig-script: Six more things that took time by the square of their length don't any more"),
    ("| `xs.unique()` |", "| 1.7 s | 0.002 s |", "16,000 records took 1.7 seconds and take 0.002",
     "cig-script: Six more things that took time by the square of their length don't any more"),
    ("| `text[i]`", "| 46 ms | 1.3 ms |", "took 46 ms and takes 1.3",
     "cig-script: Six more things that took time by the square of their length don't any more"),
    ("| `xs.remove(0)`", "| 1.1 s | 0.003 s |", "Emptying a list of 80,000 from the front took 1.1 seconds and takes 3 milliseconds",
     "cig-script: A list that loses its first item moves nothing"),
    ("| `xs.insert(0, x)`", "| 1.1 s | 0.005 s |", "building one from the front 1.1 seconds and takes 5 milliseconds",
     "cig-script: A list that loses its first item moves nothing"),
    ("| `text.matches(word, pattern)`", "| 2 µs | 0.04 µs |", "which took two microseconds. It's lent now, and a search in a short text takes 43 nanoseconds",
     "cig-script: A pattern is found in a fiftieth of the time, and text functions copy only what they change"),
    ("| `exhale line`", "| 136 ms | 41 ms |", "200,000 of them into a pipe took 136 ms and take 41",
     "cig-script: What a script says goes out in blocks"),
]

SENTENCES = [  # (a sentence of the README's, what the changelog says, the changelog's entry)
    ("ten items go through `x + 1` in 100 cycles, where they took 737",
     "4 cycles an item, and ten items in 100 cycles where they took 737",
     "cig-compile: map and filter are loops in machine code"),
    ("an object with two functions, made, used and let go of, takes 0.61 of the cycles",
     "An object with two functions, made, used and let go of, takes 0.61 of the cycles",
     "cig-compile: A function that a script makes on the way costs much less"),
    ("NBody of Are We Fast Yet, which is written the plain way, now takes 0.86 of its cycles",
     "NBody takes 0.86 of its cycles",
     "cig-compile: What stays the same in a loop is read once"),
    ("Towers of Are We Fast Yet, which does little but move disks, takes 0.62 of its cycles",
     "Towers of Are We Fast Yet, whose disks are such chains, takes 0.62 of its cycles",
     "cig-compile: A value that moves takes its holder along"),
    ("Json of the same suite takes 0.95 of its cycles",
     "Json of Are We Fast Yet takes 0.95 of its cycles",
     "cig-compile: Who knows the answer goes past the question"),
    ("Of Are We Fast Yet, List takes 0.87 of its cycles for that, Permute 0.88 and Towers 0.84",
     "Of Are We Fast Yet, List takes 0.87 of its cycles, Permute 0.88 and Towers 0.84",
     "cig-compile: Functions call each other for less"),
    ("it takes 0.58 of its cycles, and 22 MB of memory where it took 46",
     "takes 0.58 of its cycles, and 22 MB of memory where it took 46",
     "cig-script: A large compiled program starts sooner"),
    ("An object that gets eight fields so takes a tenth of the cycles it took",
     "An object of eight fields that are written one after the other takes a tenth of the cycles",
     "cig-compile: An object gets its fields without the runtime"),
    ("Two lists of a million texts, one after the other, take 69 MB at the peak and not 99",
     "Two lists of a million texts one after the other take 69 MB at the peak where they took 99",
     "cig-script: What a function had goes soon after it returned"),
    ("with an object of two functions that was half of all the work",
     "with an object of two functions that was half of all the work",
     "cig-script: An object goes with its last holder, and its functions with it"),
    ("Making one with two functions, calling both and letting it go takes 0.60 of the time compiled and 0.72 on the VM",
     "calling both and letting it go takes 0.72 of the time on the VM and 0.60 compiled",
     "cig-script: An object goes with its last holder, and its functions with it"),
    ("a function that reads them in a loop takes 0.29 of its cycles in machine code",
     "takes 0.29 of its cycles with machine code",
     "cig-script: A merged record stays a record"),
    ("19 of those starts ran 1.7 to 12 times slower than the others",
     "19 of 90 starts of three programs ran 1.7 to 12 times slower than the others, and now none of 90 does",
     "cig-script: On a busy machine a script's first run gets its machine code, too"),
    ("what a power cut can leave at any point of a run is tried, state by state",
     "what a power cut at any point of a run can leave is tried now, state by state",
     "cig-script: A run waits for the disk half as often"),
    ("four hundred million turns over a list take 12.8 billion instructions with a `try` in each and without one, where the `try` alone made it 112 billion",
     "Four hundred million turns over a list take 12.8 billion instructions either way. With a try they took 112 billion",
     "cig-compile: A loop with a try costs exactly what it costs without one"),
]

FOOTNOTES = [
    "cig and cigcompile built from main, four weeks before the releases that have it (1.26.0, 0.6.0);",
    "one 2025 laptop on mains power, every run on one performance core, 26 Nov 2026.",
    "Lua 5.4.9, LuaJIT 2.1, CPython 3.12.3, Node 18.19.1, Rust 1.99.1.",
    f"Every number: {PAPER}.",
]

# GitHub's dark and light grounds; the orange is cig's own, darkened on white so it can be read.
THEMES = {
    "": {"hot": "#f97316", "hot_from": "#c2410c", "label": "#c9d1d9", "muted": "#8b949e",
         "box": "#3d444d", "bar": "#6e7681"},
    "-light": {"hot": "#c2410c", "hot_from": "#ea580c", "label": "#1f2328", "muted": "#59636e",
               "box": "#d0d7de", "bar": "#8c959f"},
}


def style(t):
    return f"""
    .h {{ font: 700 15px {MONO}; fill: {t['hot']}; }}
    .big {{ font: 700 34px {MONO}; fill: {t['hot']}; }}
    .l {{ font: 400 14px {SANS}; fill: {t['label']}; }}
    .lh {{ font: 700 14px {SANS}; fill: {t['hot']}; }}
    .k {{ font: 400 12px {SANS}; fill: {t['muted']}; }}
    .v {{ font: 400 13px {MONO}; fill: {t['muted']}; }}
    .vh {{ font: 700 13px {MONO}; fill: {t['hot']}; }}
    .box {{ fill: none; stroke: {t['box']}; stroke-width: 1.5; }}
    .hot {{ fill: none; stroke: {t['hot']}; stroke-width: 2; }}
    .bar {{ transform-box: fill-box; transform-origin: left center; animation: grow 0.9s cubic-bezier(0.2, 0.8, 0.2, 1) backwards; }}
    .rise {{ animation: rise 0.6s ease-out backwards; }}
    .val {{ animation: fade 0.4s ease-out backwards; }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(8px); }} }}
    @keyframes fade {{ from {{ opacity: 0; }} }}
    @media (prefers-reduced-motion: reduce) {{ .bar, .rise, .val {{ animation: none; }} }}
"""


def svg(width, height, label, title, body, t):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label, {chr(34): "&quot;"})}">\n'
            f'<title>{escape(title)}</title>\n'
            f'<defs>\n  <linearGradient id="ember" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{t["hot_from"]}"/><stop offset="1" stop-color="{t["hot"]}"/></linearGradient>\n'
            f'  <style>{style(t)}  </style>\n</defs>\n{body}\n</svg>\n')


def headline(t):
    width, gap, tile_h = 820, 14, 124
    tile_w = (width - 2 - gap * (len(HEADLINE) - 1)) / len(HEADLINE)
    body = []
    for i, (figure, what, over) in enumerate(HEADLINE):
        x = 1 + i * (tile_w + gap)
        mid = x + tile_w / 2
        body.append(f'<g class="rise" style="animation-delay: {150 + i * 150}ms">'
                    f'<rect x="{x:.1f}" y="1" width="{tile_w:.1f}" height="{tile_h}" rx="10" class="{"hot" if i == 0 else "box"}"/>'
                    f'<text x="{mid:.1f}" y="56" class="big" text-anchor="middle">{escape(figure)}</text>'
                    f'<text x="{mid:.1f}" y="84" class="l" text-anchor="middle">{escape(what)}</text>'
                    f'<text x="{mid:.1f}" y="104" class="k" text-anchor="middle">{escape(over)}</text></g>')
    label = "; ".join(f"{figure} {what}, {over}" for figure, what, over in HEADLINE) + f". From {PAPER}."
    return svg(width, tile_h + 2, label, "cig against Lua, CPython and Node", "\n".join(body), t)


def start_up(t):
    width, top, step, bar_x, bar_max = 820, 82, 34, 240, 470
    longest = max(ms for _, ms, _ in START_UP)
    foot = top + step * len(START_UP) + 18
    height = foot + 20 * (len(FOOTNOTES) - 1) + 14
    body = ['<text x="20" y="30" class="h">hello, start to exit</text>',
            '<text x="20" y="54" class="k">median of 42 timed runs each, in milliseconds, start-up included; shorter is faster</text>']
    for i, (side, ms, hot) in enumerate(START_UP):
        y = top + i * step
        w = max(bar_max * ms / longest, 3)
        delay = 200 + i * 120
        fill = 'fill="url(#ember)"' if hot else f'fill="{t["bar"]}"'
        body.append(f'<text x="{bar_x - 14}" y="{y + 14}" class="{"lh" if hot else "l"}" text-anchor="end">{escape(side)}</text>'
                    f'<rect class="bar" style="animation-delay: {delay}ms" x="{bar_x}" y="{y}" width="{w:.1f}" height="19" rx="4" {fill}/>'
                    f'<text class="val {"vh" if hot else "v"}" style="animation-delay: {delay + 500}ms" '
                    f'x="{bar_x + w + 10:.1f}" y="{y + 14}">{ms:.1f} ms</text>')
    for i, note in enumerate(FOOTNOTES):
        body.append(f'<text x="20" y="{foot + 20 * i}" class="k">{escape(note)}</text>')
    label = ("hello, from start to exit, median milliseconds: "
             + ", ".join(f"{side} {ms}" for side, ms, _ in START_UP) + f". From {PAPER}.")
    return svg(width, height, label, "hello, start to exit", "\n".join(body), t)


def gains(t):
    width, top, step, bar_x, bar_max = 820, 84, 44, 400, 330
    foot = top + step * len(GAINS) + 16
    notes = ["Each was measured against the build before it, on x86-64 Linux, so they don't multiply.",
             "On main, in the next release. From the changelogs of cig-script and cig-compile."]
    height = foot + 20 * (len(notes) - 1) + 14
    body = ['<text x="20" y="30" class="h">what one change left of the cycles</text>',
            f'<text x="20" y="54" class="k">the whole bar is the build before it, 1.00; shorter is faster</text>']
    for i, (change, on, ratio, _) in enumerate(GAINS):
        y = top + i * step
        w = bar_max * ratio
        delay = 200 + i * 120
        body.append(f'<text x="20" y="{y + 10}" class="l">{escape(change)}</text>'
                    f'<text x="20" y="{y + 27}" class="k">{escape(on)}</text>'
                    f'<rect x="{bar_x}" y="{y + 1}" width="{bar_max}" height="19" rx="4" class="box"/>'
                    f'<rect class="bar" style="animation-delay: {delay}ms" x="{bar_x}" y="{y + 1}" width="{w:.1f}" height="19" rx="4" fill="url(#ember)"/>'
                    f'<text class="val vh" style="animation-delay: {delay + 500}ms" x="{bar_x + bar_max + 14}" y="{y + 15}">{ratio:.2f}</text>')
    for i, note in enumerate(notes):
        body.append(f'<text x="20" y="{foot + 20 * i}" class="k">{escape(note)}</text>')
    label = ("Cycles after a change, over those before it: "
             + "; ".join(f"{change}, {ratio:.2f} ({on})" for change, on, ratio, _ in GAINS) + ". " + " ".join(notes))
    return svg(width, height, label, "what one change left of the cycles", "\n".join(body), t)


def check():
    """Every gain's and every row's entry is in its repository's changelog, with the figure in it. The names of what's wrong."""
    wrong, logs = [], {}
    plain = lambda s: re.sub(r"\s+", " ", s.replace("`", ""))
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "README.md"), encoding="utf-8") as f:
        page = f.read()
    rows = [line.strip() for line in page.split("\n") if line.startswith("| `")]
    said = [(change, f"{ratio:.2f}", source) for change, _, ratio, source in GAINS]
    for begins, figures, words, source in OBVIOUS:
        said.append((begins, words, source))
        if not any(row.startswith(begins) and row.endswith(figures) for row in rows):
            wrong.append(f"the README has no row that begins {begins} and ends {figures}")
    for sentence, words, source in SENTENCES:
        said.append((sentence, words, source))
        if sentence not in page:
            wrong.append(f"the README doesn't say {sentence}")
    for change, words, source in said:
        repo, title = source.split(": ", 1)
        if repo not in logs:
            url = f"https://raw.githubusercontent.com/otmof-ops/{repo}/HEAD/CHANGELOG.md"
            with urllib.request.urlopen(url, timeout=60) as resp:
                logs[repo] = [plain(entry) for entry in re.split(r"^(?=- \*\*|#)", resp.read().decode(), flags=re.M)]
        entry = next((e for e in logs[repo] if e.startswith(f"- **{title}")), None)
        if entry is None:
            wrong.append(f"{change}: {repo}'s changelog has no entry {title!r}")
        # (An entry may say 0.7 where the picture has 0.70.)
        elif words not in entry and not re.search(rf"(?<![\d.]){re.escape(re.sub(r'0$', '', words))}(?![\d.]\d|\d)", entry):
            wrong.append(f"{change}: the entry {title!r} doesn't say {words}")
    return wrong


def main():
    if sys.argv[1:] == ["--check"]:
        wrong = check()
        print("\n".join(wrong) or f"{len(GAINS) + len(OBVIOUS) + len(SENTENCES)} figures are what the changelogs say")
        sys.exit(1 if wrong else 0)
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    os.makedirs(sys.argv[1], exist_ok=True)
    for suffix, t in THEMES.items():
        for name, draw in (("headline", headline), ("start-up", start_up), ("gains", gains)):
            with open(os.path.join(sys.argv[1], f"{name}{suffix}.svg"), "w", encoding="utf-8") as f:
                f.write(draw(t))


if __name__ == "__main__":
    main()
