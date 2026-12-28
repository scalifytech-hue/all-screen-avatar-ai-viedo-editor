from pathlib import Path
import html
import json
import math
import struct
import wave

ROOT = Path(__file__).resolve().parents[1]
DURATION = 78.2
story = json.loads((ROOT / "processed/storyboard.json").read_text(encoding="utf-8-sig"))


def cue(seconds, content, effect="lift"):
    return f'<div class="cue" data-at="{seconds}" data-effect="{effect}">{content}</div>'


def number(text):
    return '<span dir="ltr" class="number">' + "".join(f"<i>{html.escape(char)}</i>" for char in text) + "</span>"


def badge(text):
    return f'<span class="badge" dir="rtl">{text}</span>'


def line_row(*cells):
    return '<div class="table-row">' + "".join(f"<span>{cell}</span>" for cell in cells) + "</div>"


def window(title, body, extra=""):
    return (f'<div class="window {extra}"><div class="window-bar" dir="ltr">'
            f'<i></i><i></i><i></i><b>{title}</b></div>{body}</div>')


def record(name, score):
    return f'<div class="record"><b dir="ltr">{name}</b><strong dir="ltr">{score}</strong></div>'


def node(text, extra=""):
    return f'<div class="node {extra}">{text}</div>'


def wire(extra=""):
    return f'<div class="wire {extra}" aria-hidden="true"><i></i></div>'


def tiles():
    return '<div class="tile-grid">' + '<i></i>' * 15 + "</div>"


def stat(value, label):
    return f'<div class="stat">{number(value)}<small dir="rtl">{label}</small></div>'


brokerage = '<span dir="rtl">משרדי תיווך</span>'
vancouver = '<span dir="ltr">Vancouver</span>'
screens = {
    "benchmark": (
        '<div class="benchmark-label" dir="rtl">אותו מבחן</div>'
        '<div class="benches"><div class="lane"><b dir="ltr">Claude Sonnet</b><div class="page-line"><i></i><i></i><i></i></div>'
        + cue(3.64, '<span class="lane-signal"></span>', "pulse")
        + cue(6.30, '<strong dir="ltr">$1.50</strong><small dir="rtl">אומדן</small>')
        + '</div><div class="lane challenger"><b dir="ltr">Leadzilla</b><div class="page-line"><i></i><i></i><i></i></div>'
        + cue(7.44, '<strong dir="ltr">$0.0078</strong>') + '</div></div>'
        + '<div class="bench-source" aria-hidden="true"><i></i></div>'
        + '<div class="bench-result">' + cue(9.06, stat("≈200×", "פער עלות"), "digits") + '</div>'
        + '<div class="bench-open">' + cue(10.5, badge("קוד פתוח")) + '</div>'
    ),
    "engine": (
        '<div class="flow large-flow">' + node("אתרים") + wire("amber") + node("Jev", "accent") + wire("lime")
        + node("החלטות") + '</div>'
        + '<div class="low-verdict">' + cue(13.96, '<span class="verdict">✓</span>', "stamp") + '</div>'
    ),
    "run": (
        window("Leadzilla", '<div class="run-query">' + cue(17.44, brokerage, "wipe") 
               + cue(18.47, vancouver, "wipe") + '</div>'
               + '<div class="run-output">' + tiles() 
               + '<div class="run-metrics">'
               + cue(19.37, '<div class="elapsed"><b data-from="0" data-count="60" data-length="1.12">60</b>'
                            '<small dir="rtl">שניות</small></div>')
               + cue(20.83, '<div class="elapsed pink"><b data-from="0" data-count="15" data-length=".94">15</b>'
                            '<small dir="rtl">לידים</small></div>')
               + '</div></div>', "dash")
        + '<div class="run-payoff">' + cue(22.36, stat("$0.002", "עלות בדוגמה"), "digits") + '</div>'
        + '<div class="contact-detail">' + cue(24.39, '<b dir="ltr">Northline Realty</b>', "slide")
        + cue(24.59, line_row('<span dir="rtl">מייל</span>', 'info@example.com'), "wipe")
        + cue(25.2, line_row('<span dir="rtl">טלפון</span>', '+1 604 555 0100'), "wipe")
        + cue(25.61, line_row('<span dir="rtl">רשתות</span>', 'LinkedIn'), "wipe") + '</div>'
    ),
    "ranking": (
        '<div class="rank-list">' + record("Northline Realty", "9.2 / 10") + record("Harbor Realty", "6.8 / 10")
        + cue(29.16, badge("פעיל באזור המבוקש"), "slide") + '</div>'
    ),
    "pricing": (
        '<div class="price-link">Claude Platform Docs</div><div class="price-table"><i class="row-focus"></i></div>'
        + '<div class="price-path">' + cue(34.1, node("עמוד שלם") + wire("amber") + node("Claude", "accent"), "wipe") + '</div>'
        + '<div class="price-result">' + cue(35.57, stat("$2", "למיליון טוקנים בקלט"), "digits") + '</div>'
    ),
    "extract": (
        '<div class="extract-top flow">' + node("עמוד שלם") + wire("amber") + node("Jev", "accent") + '</div>'
        + '<div class="extract-detail">' + cue(37.37, window("Parser", '<div class="monocode">extract(page)<br><b>→ email, phone</b></div>'), "wipe")
        + '</div><div class="extract-question">' + cue(39.93, node("עסק אמיתי?", "question"), "slide")
        + cue(42.40, '<span class="verdict">✓</span>', "stamp") + '</div>'
    ),
    "repositories": (
        '<div class="repo-surface"></div><div class="repo-key">'
        + cue(44.40, node("Scrapling", "chip-name"), "slide")
        + cue(45.15, node("ScrapeGraphAI", "chip-name"), "slide")
        + cue(45.95, node("OpenOutreach", "chip-name"), "slide")
        + '</div><div class="repo-total">' + cue(48.70, '<div class="stat"><strong dir="ltr" data-from="0" data-count="120000" '
          'data-length=".82" data-suffix="+">120,000+</strong><small dir="rtl">כוכבים בשלושה מאגרים</small></div>', "pop") + '</div>'
    ),
    "rerun": (
        window("Leadzilla · saved search", '<div class="settings">'
               + cue(50.26, vancouver)
               + cue(51.19, '<span dir="rtl">מעצבי פנים</span>', "wipe")
               + cue(52.44, '<span dir="ltr">Montréal</span>', "wipe") + '</div><div class="rerun-rows">'
               + cue(54.28, badge("מחר"), "pop")
               + cue(54.72, record("Studio Nord", "✓") , "slide")
               + cue(56.53, record("Maison Ligne", "+"), "slide") + '</div>', "dash")
    ),
    "export": (
        window("Google Sheets", '<div class="spreadsheet">' 
               + line_row("Company", "Channel", "Fit")
               + cue(58.86, line_row("Northline Realty", "Email", "9.2"), "wipe")
               + cue(59.27, line_row("Harbor Realty", "Profile", "6.8"), "wipe")
               + cue(60.08, line_row("Cedar Homes", "Email", "8.1"), "wipe") + '</div>', "export-window")
        + '<div class="export-destinations">' + cue(61.95, node("מייל קר"), "slide")
        + cue(63.18, node("LinkedIn", "chip-name"), "slide") + '</div>'
    ),
    "install": (
        window("Claude Code", '<div class="monocode"><span class="prompt">&gt;</span>'
               + cue(65.61, '<b dir="ltr">Install Leadzilla</b>', "wipe")
               + cue(67.15, '<span dir="ltr">✓ Set up project</span>', "slide") + '</div>', "terminal")
        + '<div class="terminal-badge">' + cue(64.77, badge("קוד חינמי"), "pop") + '</div>'
    ),
    "signoff": (
        '<div class="sign-flow flow">' + node("AI", "accent") + wire("lime")
        + '<div class="sign-branches">' + cue(69.18, node("אווטאר"))
        + cue(71.51, node("סוכנים"), "slide") + cue(73.24, node("סדנאות"), "slide") + '</div></div>'
    ),
    "close": (
        '<div class="closing-fold"><div class="comment">' + cue(75.24, '<b dir="rtl">ליד</b>', "wipe")
        + '<span class="send" aria-hidden="true">↗</span></div>'
        + cue(75.92, '<div class="resource"><i></i><strong dir="rtl">המאמר המלא</strong></div>', "slide") + '</div>'
    ),
}


def scene(chapter):
    key = chapter["id"]
    start = chapter["start"]
    length = chapter["end"] - start
    proof = " proof" if key in ("pricing", "repositories") else ""
    return (f'<section id="stage-{key}" class="clip stage{proof}" data-chapter="{key}" '
            f'data-start="{start}" data-duration="{length:.3f}" data-track-index="1" data-layout-allow-overlap>'
            f'<div class="plate"><div class="art">{screens[key]}</div></div></section>')


captions = (ROOT / "src/captions.html").read_text(encoding="utf8").strip()
styles = (ROOT / "src/design.css").read_text(encoding="utf8")
motion = (ROOT / "src/motion.js").read_text(encoding="utf8")
scene_html = "\n".join(map(scene, story))
output = f"""<!doctype html>
<html lang="he" data-resolution="portrait">
<head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920">
<script src="assets/gsap.min.js"></script><style>{styles}</style></head>
<body>
<main id="root" dir="rtl" data-composition-id="main" data-start="0" data-duration="{DURATION}" data-width="1080" data-height="1920" data-fps="30">
<div class="ground-grid"></div>
{scene_html}
<video id="presenter" class="clip avatar" src="processed/avatar_keyed.webm" data-start="0" data-duration="{DURATION}" data-track-index="2" data-layout-allow-overlap muted playsinline></video>
<audio id="dialogue" class="clip" src="processed/dialogue.wav" data-start="0" data-duration="{DURATION}" data-track-index="3" data-volume="1"></audio>
{captions}
<audio id="sfx" class="clip" src="assets/sfx/cues.wav" data-start="0" data-duration="{DURATION}" data-track-index="5" data-volume="0.1"></audio>
</main><script>{motion}</script></body></html>
"""
(ROOT / "index.html").write_text(output, encoding="utf8")

sample_rate = 24000
samples = bytearray(round(sample_rate * DURATION) * 2)
for chapter in story:
    for beat in chapter["beats"]:
        if not beat["sound"] or not beat["start"]:
            continue
        start = round(beat["start"] * sample_rate)
        length = round(.11 * sample_rate)
        for index in range(length):
            progress = index / length
            time = index / sample_rate
            envelope = math.sin(math.pi * progress) ** 1.5 * (1 - .7 * progress)
            sweep = math.sin(math.tau * (290 * time + 3700 * time * time))
            struct.pack_into("<h", samples, (start + index) * 2, round(22000 * envelope * sweep))
with wave.open(str(ROOT / "assets/sfx/cues.wav"), "wb") as wav:
    wav.setparams((1, 2, sample_rate, 0, "NONE", "Uncompressed"))
    wav.writeframes(samples)
