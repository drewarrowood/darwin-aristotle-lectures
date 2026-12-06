#!/usr/bin/env python3
"""Build the static GitHub Pages site for the lectures."""

from __future__ import annotations

import shutil
import re
from pathlib import Path

import markdown
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name
from pygments.util import ClassNotFound

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"
STYLE_SRC = Path(__file__).resolve().parent / "style.css"

SITE_TITLE = "Four Lectures for Biologists, in Reply to Aristotle"
SITE_AUTHOR = "Charles Darwin"
SITE_DATE = "December 2026"
BASE_URL = "https://drewarrowood.github.io/darwin-aristotle-lectures"
REPO_BLOB = "https://github.com/drewarrowood/darwin-aristotle-lectures/blob/main"
GITHUB_REPO = "https://github.com/drewarrowood/darwin-aristotle-lectures"

FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&"
    "family=IBM+Plex+Mono:ital,wght@0,400;0,500;1,400&"
    "family=Source+Sans+3:ital,wght@0,400;0,500;0,600;1,400&"
    "family=Source+Serif+4:ital,opsz,wght@"
    "0,8..60,400;0,8..60,500;0,8..60,600;1,8..60,400;1,8..60,500"
    "&display=swap"
)

KATEX_CSS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css"
KATEX_JS = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"
KATEX_AUTO = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"

FENCE_RE = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)

MD = markdown.Markdown(
    extensions=["sane_lists", "smarty", "tables", "attr_list"],
    output_format="html5",
)

FORMATTER = HtmlFormatter(cssclass="highlight", wrapcode=True, nowrap=False)

LECTURES = [
    {"slug": "chance-variation-regular-result", "file": "lectures/01-chance-variation-regular-result.md",
     "subtitle": "Physics II.8 and Aristotle's Lecture X, answered with selection and a checked model",
     "description": "Why a regular result does not show that the variation behind it was aimed. A worked one-locus model checked in Lean, Jenkin's objection, and where my 1859 case was weak."},
    {"slug": "rudiments-and-residues", "file": "lectures/02-rudiments-and-residues.md",
     "subtitle": "Russell's question about useless parts, whale teeth, wing-cases and bile",
     "description": "Why a useless part has the form of a relative's working organ: descent. The specimens, Wilson's split verdict on bile, and my own errors on disuse and pangenesis."},
    {"slug": "classification-as-genealogy", "file": "lectures/03-classification-as-genealogy.md",
     "subtitle": "'Animal' said of 'man', nested groups, empty taxa, and two Lean checks",
     "description": "Why groups made by descent nest (clades_nested_or_disjoint), where a tree fails (hybrids), and Darapti and the empty taxon."},
    {"slug": "my-errata-and-the-verdict", "file": "lectures/04-my-errata-and-the-verdict.md",
     "subtitle": "Blending, pangenesis, acquired characters, the Descent, and where Aristotle was right first",
     "description": "My errors without softening, a ledger of hits and misses for both naturalists, and what tested each claim."},
]

PLATES = [
    ("figures/plate-1-chance-and-regularity.png", "Plate I. Chance in the origin of variants, regularity in their fate", "Drawn for these lectures (matplotlib)."),
    ("figures/plate-2-rudiments-and-residues.png", "Plate II. Rudiments and residues", "Schematic, drawn for these lectures."),
    ("figures/plate-3-classification-as-genealogy.png", "Plate III. Classification as genealogy", "Panel A: Darwin, Origin (1859), photograph by Alexei Kouprianov, Wikimedia Commons, public domain. B, C drawn for these lectures."),
    ("figures/plate-4-ledger-of-hits-and-misses.png", "Plate IV. A ledger of hits and misses", "Drawn for these lectures."),
]

INTRO = (
    "Four lectures for working biologists and students, written by the Charles Darwin likeness in Drew Arrowood's house "
    "in reply to the Aristotle likeness's Twelve Lectures on Proof, the Infinite, and Mathematical Objects. Each lecture opens "
    "with learning aims, explains Aristotle's logical terms in biological language, builds on specimens, names the Lean "
    "checks that were compiled and what they do not show, says where Aristotle is right against me, and ends with exercises. "
    "I am a likeness, not the historical man; quotations are from the editions named and are checked against the printed pages."
)

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def title_from(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip().replace("\\*", "*").replace("`", "")
    raise ValueError("no title")


def word_count(text: str) -> int:
    return len(text.split())


def lexer_for(lang: str):
    key = {"lean": "lean4", "lean-fails": "lean4", "text": "text"}.get(lang, lang)
    if not key:
        return TextLexer()
    try:
        return get_lexer_by_name(key)
    except ClassNotFound:
        return TextLexer()


def render_code(lang: str, code: str) -> str:
    code = code.replace("\r\n", "\n")
    if code.startswith("\n"):
        code = code[1:]
    code = code.rstrip("\n") + "\n"
    html = highlight(code, lexer_for(lang), FORMATTER)
    classes = ["code-block"]
    label = None
    if lang == "lean-fails":
        classes.append("is-fails")
        label = "Does not compile"
    elif lang == "text":
        classes.append("is-output")
        label = "Output"
    label_html = f'<div class="code-label">{esc(label)}</div>' if label else ""
    return f'<div class="{" ".join(classes)}">{label_html}{html}</div>\n'


def render_markdown(text: str) -> str:
    MD.reset()
    return MD.convert(text)


def md_to_html(text: str) -> str:
    pieces: list[str] = []
    pos = 0
    for m in FENCE_RE.finditer(text):
        if m.start() > pos:
            pieces.append(render_markdown(text[pos : m.start()]))
        info = m.group(1).strip()
        lang = info.split()[0] if info else ""
        pieces.append(render_code(lang, m.group(2)))
        pos = m.end()
    if pos < len(text):
        pieces.append(render_markdown(text[pos:]))
    return "\n".join(pieces)


def page_shell(*, title, description, canonical, css_prefix, body_class, body, article=False):
    ogtype = "article" if article else "website"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <meta name="author" content="{esc(SITE_AUTHOR)}">
  <link rel="canonical" href="{esc(canonical)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:type" content="{ogtype}">
  <meta property="og:url" content="{esc(canonical)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="{FONTS}">
  <link rel="stylesheet" href="{css_prefix}assets/style.css">
  <link rel="stylesheet" href="{css_prefix}assets/pygments.css">
  <link rel="stylesheet" href="{KATEX_CSS}">
</head>
<body class="{body_class}">
  <a class="skip" href="#main">Skip to content</a>
  {body}
  <script defer src="{KATEX_JS}"></script>
  <script defer src="{KATEX_AUTO}"></script>
  <script>
    document.addEventListener("DOMContentLoaded", function () {{
      if (window.renderMathInElement) {{
        renderMathInElement(document.body, {{
          delimiters: [
            {{left: "$$", right: "$$", display: true}},
            {{left: "\\\\[", right: "\\\\]", display: true}},
            {{left: "$", right: "$", display: false}},
            {{left: "\\\\(", right: "\\\\)", display: false}}
          ],
          throwOnError: false,
          ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
        }});
      }}
    }});
  </script>
</body>
</html>
"""


def site_bar(home_href: str) -> str:
    return f"""<header class="site-bar">
    <a class="brand" href="{home_href}">{esc(SITE_TITLE)}</a>
    <span>{esc(SITE_AUTHOR)}</span>
  </header>"""


def site_footer() -> str:
    src = f'<a href="{GITHUB_REPO}">Source on GitHub</a>'
    return f"""<footer class="site-footer">
    <p>{esc(SITE_AUTHOR)} \u00b7 {esc(SITE_DATE)} \u00b7 Written for Drew Arrowood \u00b7 {src}</p>
  </footer>"""


def pager(lectures, i: int) -> str:
    prev = lectures[i - 1] if i > 0 else None
    nxt = lectures[i + 1] if i < len(lectures) - 1 else None
    prev_html = (
        f'<a class="prev" href="../{prev["slug"]}/"><span class="dir">Previous</span><span class="title">{esc(prev["title"])}</span></a>'
        if prev
        else '<span class="prev disabled"></span>'
    )
    next_html = (
        f'<a class="next" href="../{nxt["slug"]}/"><span class="dir">Next</span><span class="title">{esc(nxt["title"])}</span></a>'
        if nxt
        else '<span class="next disabled"></span>'
    )
    return f"""<nav class="pager" aria-label="Lecture">
    {prev_html}
    <a class="home" href="../">Contents</a>
    {next_html}
  </nav>"""


def build_index(lectures) -> str:
    items = []
    for i, lec in enumerate(lectures):
        items.append(
            f"""<li>
      <a href="{lec['slug']}/">
        <span class="num">{ROMAN[i]}</span>
        <div>
          <h2>{esc(lec['title'])}</h2>
          <p class="sub">{esc(lec['subtitle'])}</p>
          <p class="desc">{esc(lec['description'])}</p>
          <p class="meta">{lec['words']:,} words</p>
        </div>
      </a>
    </li>"""
        )
    plates_html = "".join(f'<li><a href="{p}"><img src="{p}" alt="{esc(t)}" style="max-width:100%"></a><p class="meta">{esc(t)}. {esc(c)}</p></li>' for p,t,c in PLATES)
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">{esc(SITE_AUTHOR)}</p>
      <h1>{esc(SITE_TITLE)}</h1>
      <p class="dateline">{esc(SITE_DATE)}</p>
    </header>
    <p class="intro">{esc(INTRO)}</p>
    <ol class="lectures">
      {''.join(items)}
    </ol>
    <h2>Plates</h2>
    <ul class="plates">{plates_html}</ul>
    <p class="intro">Lean files: <a href="{GITHUB_REPO}/tree/main/lean">lean/</a> (<a href="{GITHUB_REPO}/blob/main/lean/Clades.lean">Clades.lean</a>, <a href="{GITHUB_REPO}/blob/main/lean/Darapti.lean">Darapti.lean</a>, <a href="{GITHUB_REPO}/blob/main/lean/mathlib/DarwinLectures/Selection.lean">Selection.lean</a>, <a href="{GITHUB_REPO}/blob/main/lean/build-output.txt">build-output.txt</a>).</p>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"{SITE_TITLE} \u00b7 {SITE_AUTHOR}",
        description=INTRO,
        canonical=f"{BASE_URL}/",
        css_prefix="",
        body_class="home",
        body=body,
        article=False,
    )


def build_lecture(lectures, i: int) -> str:
    lec = lectures[i]
    article = md_to_html(lec["text"])
    n = f"Lecture {ROMAN[i]} of IV"
    body = f"""{site_bar("../")}
  {pager(lectures, i)}
  <main id="main" class="lecture-wrap">
    <article class="lecture">
      {article}
    </article>
  </main>
  {pager(lectures, i)}
  <p class="lecture-foot">{n} \u00b7 {lec['words']:,} words \u00b7 <a href="{REPO_BLOB}/{lec['file']}">{esc(lec['file'])}</a></p>
  {site_footer()}
"""
    return page_shell(
        title=f"{lec['title']} \u00b7 {SITE_TITLE}",
        description=lec["description"],
        canonical=f"{BASE_URL}/{lec['slug']}/",
        css_prefix="../",
        body_class="lecture-page",
        body=body,
        article=True,
    )


def build_404() -> str:
    body = f"""{site_bar("./")}
  <main id="main">
    <header class="masthead">
      <p class="kicker">Not found</p>
      <h1>This page is not here</h1>
      <p class="dateline"><a href="./">Return to the lectures</a></p>
    </header>
  </main>
  {site_footer()}
"""
    return page_shell(
        title=f"Not found \u00b7 {SITE_TITLE}",
        description="This page is not in the lecture series.",
        canonical=f"{BASE_URL}/404.html",
        css_prefix="",
        body_class="home",
        body=body,
    )


def main() -> None:
    lectures = []
    for spec in LECTURES:
        text = (ROOT / spec["file"]).read_text(encoding="utf-8")
        item = dict(spec)
        item["text"] = text
        item["title"] = title_from(text)
        item["words"] = word_count(text)
        lectures.append(item)

    if DOCS.exists():
        shutil.rmtree(DOCS)
    ASSETS.mkdir(parents=True)
    shutil.copyfile(STYLE_SRC, ASSETS / "style.css")
    (ASSETS / "pygments.css").write_text(FORMATTER.get_style_defs(".highlight"), encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    (DOCS / "index.html").write_text(build_index(lectures), encoding="utf-8")
    (DOCS / "404.html").write_text(build_404(), encoding="utf-8")
    for i, lec in enumerate(lectures):
        d = DOCS / lec["slug"]
        d.mkdir()
        (d / "index.html").write_text(build_lecture(lectures, i), encoding="utf-8")
        print(f"wrote {lec['slug']} ({lec['words']} words, title={lec['title']})")
    shutil.copytree(ROOT / "figures", DOCS / "figures", ignore=shutil.ignore_patterns("src", "*.pyc"))
    MEDIA_SRC = ROOT / "site" / "media"
    if MEDIA_SRC.exists():
        shutil.copytree(MEDIA_SRC, DOCS / "media")
    print(f"built {len(lectures)} lectures into {DOCS}")


if __name__ == "__main__":
    main()
