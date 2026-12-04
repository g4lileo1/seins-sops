#!/usr/bin/env python3
"""Check an SOP Markdown file, or render it to standalone HTML.

  python3 sop_tool.py check SOP.md [SOP2.md ...]
      Structure and hygiene check. Exit code 1 if any ERROR; WARNs are judgment calls.

  python3 sop_tool.py html SOP.md [-o OUT.html] [--no-embed]
      Standalone HTML (images embedded as base64 unless --no-embed). Use it to
      preview image placement and to copy/paste into Google Docs or Notion.

Only the Markdown the SOP template uses is supported: headings, numbered and
bulleted lists (with indented continuation lines, images and sub-bullets),
paragraphs, **bold**, *italic*, `code`, [links](url) and ![images](path).
Standard library only.
"""
import argparse
import base64
import html
import mimetypes
import re
import sys
from pathlib import Path

REQUIRED = ["purpose", "step by step", "kpis"]
NON_VERB_STARTS = {"the", "this", "a", "an", "you", "it", "there", "we", "please", "note", "our",
                   "your", "when", "after", "before", "once", "if"}
# "When/After/Before/Once/If" openers are fine for exceptions, but a step should still lead with
# the action; they're reported as a soft hint only when the whole step has no imperative clause.
SOFT_STARTS = {"when", "after", "before", "once", "if"}
KPI_SIGNAL = re.compile(r"\d|%|\bevery\b|\ball\b|\bbefore\b|\bwithin\b|\bsame[- ]day\b|\bdaily\b|\bweekly\b|"
                        r"\bby\b|\beach\b|\bno\b|\bzero\b|\bnone\b", re.I)
PLACEHOLDER = re.compile(r"\[(?:Task name|One sentence[^\]]*|Start in[^\]]*|Use the exact[^\]]*|Verify the result[^\]]*|"
                         r"If a handoff[^\]]*|Observable[^\]]*)\]|\bTODO\b|\bTBD\b|\bXXX\b|lorem ipsum", re.I)
IMAGE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
LINK = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(?<![\w/])\+?\d[\d\s().-]{8,}\d(?![\w/])")
SECRET = re.compile(r"\b(password|passwd|api[_ ]?key|secret|token)\b\s*[:=]|\b(sk|pk|rk)_(live|test)_\w{8,}|"
                    r"\bAKIA[0-9A-Z]{16}\b|\beyJ[\w-]{20,}\.", re.I)


# ---------------------------------------------------------------- parsing

def split_sections(lines):
    """Return title, [(heading_lower, heading_raw, start_idx, end_idx)] for ## sections."""
    title = None
    sections = []
    for i, line in enumerate(lines):
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if not m:
            continue
        level, text = len(m.group(1)), m.group(2)
        if level == 1 and title is None:
            title = (i, text)
        elif level == 2:
            sections.append([text.rstrip(":").strip().lower(), text, i, None])
    for k, s in enumerate(sections):
        s[3] = sections[k + 1][2] if k + 1 < len(sections) else len(lines)
    return title, sections


def numbered_steps(lines, start, end):
    """Return [(line_no, first_line_text, [continuation lines])] for top-level numbered items."""
    steps = []
    for i in range(start, end):
        line = lines[i]
        m = re.match(r"^(\d+)[.)]\s+(.*)$", line)
        if m:
            steps.append((i, m.group(2), []))
        elif steps and (line.startswith("  ") or not line.strip()):
            steps[-1][2].append((i, line))
        elif line.strip() and steps:
            steps.append((i, None, []))  # top-level non-list content breaks the list
    return [s for s in steps if s[1] is not None]


# ---------------------------------------------------------------- check

def check(path):
    p = Path(path)
    text = p.read_text(encoding="utf-8")
    lines = text.splitlines()
    errors, warns = [], []

    def err(n, msg):
        errors.append("%s:%s: ERROR %s" % (p.name, n, msg))

    def warn(n, msg):
        warns.append("%s:%s: WARN  %s" % (p.name, n, msg))

    title, sections = split_sections(lines)
    if not title:
        err(1, "no '# <Task> SOP' title")
    elif not title[1].lower().endswith("sop"):
        warn(title[0] + 1, "title %r doesn't end with 'SOP'" % title[1])

    names = [s[0] for s in sections]
    for req in REQUIRED:
        if req not in names:
            err("-", "missing '## %s' section" % req.title().replace("Kpis", "KPIs").replace("By", "by"))
    present = [n for n in names if n in REQUIRED]
    if present != [r for r in REQUIRED if r in present]:
        err("-", "sections out of order: expected Purpose, Step by step, KPIs")
    extra = [s[1] for s in sections if s[0] not in REQUIRED]
    if extra:
        warn("-", "extra sections %s: keep only if the team's format uses them" % extra)

    sec = {s[0]: s for s in sections}

    if "purpose" in sec:
        _, _, a, b = sec["purpose"]
        body = " ".join(l.strip() for l in lines[a + 1:b] if l.strip())
        sentences = [s for s in re.split(r"(?<=[.!?])\s+", body) if s]
        if not body:
            err(a + 1, "Purpose is empty")
        else:
            if len(sentences) > 2 or len(body.split()) > 40:
                warn(a + 1, "Purpose is %d sentences / %d words: aim for one outcome sentence"
                     % (len(sentences), len(body.split())))
            if re.match(r"^(this|the)\s+(sop|guide|document|page)\b", body, re.I):
                warn(a + 1, "Purpose describes the document; start with the outcome verb instead")

    if "step by step" in sec:
        _, _, a, b = sec["step by step"]
        steps = numbered_steps(lines, a + 1, b)
        if not steps:
            err(a + 1, "no numbered steps under Step by step")
        for n, (i, first, _) in enumerate(steps, 1):
            word = re.sub(r"[^a-z']", "", (first.split() or [""])[0].lower())
            if word in NON_VERB_STARTS and word not in SOFT_STARTS:
                warn(i + 1, "step %d starts with %r; lead with the action verb" % (n, word))
        # images at top level (not indented under a step) inside Step by step
        for i in range(a + 1, b):
            if IMAGE.search(lines[i]) and not lines[i].startswith("   "):
                warn(i + 1, "image is not indented under a step (indent 3 spaces so it stays inside the item)")

    if "kpis" in sec:
        _, _, a, b = sec["kpis"]
        bullets = [(i, l) for i, l in enumerate(lines[a + 1:b], a + 1) if re.match(r"^\s*[-*]\s+", l)]
        if not bullets:
            err(a + 1, "KPIs has no bullet list")
        for i, l in bullets:
            if not KPI_SIGNAL.search(l):
                warn(i + 1, "KPI has no number, scope or deadline: %s" % l.strip())
            if re.search(r"\[\s*\d+\s*%\s*\]", l):
                warn(i + 1, "bracketed target looks unconfirmed; move it to the review note unless approved")

    for i, line in enumerate(lines, 1):
        for m in IMAGE.finditer(line):
            alt, src = m.group(1).strip(), m.group(2)
            if not alt:
                err(i, "image %s has no alt text (name the control)" % src)
            elif alt.lower() in {"image", "screenshot", "img", "picture"} or len(alt) < 6:
                warn(i, "alt text %r doesn't name the control" % alt)
            if re.match(r"^(https?:|data:)", src):
                warn(i, "image is remote/inline (%s...); prefer a relative assets/ path" % src[:40])
            elif src.startswith("/") or re.match(r"^[A-Za-z]:\\", src) or src.startswith("~"):
                err(i, "image path %s is absolute; use a relative path like assets/x.png" % src)
            else:
                target = (p.parent / src.split("#")[0]).resolve()
                if not target.exists():
                    err(i, "image file not found: %s" % src)
                if "/raw/" in "/" + src:
                    warn(i, "links a raw capture (%s); link the annotated crop instead" % src)
        for m in LINK.finditer(line):
            href = m.group(2)
            if re.match(r"^(https?:|mailto:|#)", href):
                continue
            target = (p.parent / href.split("#")[0]).resolve()
            if not target.exists():
                err(i, "local link target not found: %s" % href)
        if PLACEHOLDER.search(line):
            err(i, "template placeholder left in: %s" % line.strip()[:80])
        if EMAIL.search(line):
            warn(i, "contains an email address; make sure it's a team/test address, not a customer")
        if PHONE.search(line):
            warn(i, "looks like a phone number; keep real contact details out of SOPs")
        if SECRET.search(line):
            err(i, "looks like a credential or secret; remove it")

    for e in errors:
        print(e)
    for w in warns:
        print(w)
    status = "FAIL" if errors else "OK"
    print("%s: %s (%d errors, %d warnings)" % (p.name, status, len(errors), len(warns)))
    return not errors


# ---------------------------------------------------------------- html

def inline(text, base, embed):
    out = html.escape(text, quote=False)

    def img(m):
        alt, src = m.group(1), m.group(2)
        url = src
        if embed and not re.match(r"^(https?:|data:)", src):
            f = (base / src).resolve()
            if f.exists():
                mime = mimetypes.guess_type(str(f))[0] or "image/png"
                url = "data:%s;base64,%s" % (mime, base64.b64encode(f.read_bytes()).decode())
            else:
                print("warning: image not found, left as link: %s" % src, file=sys.stderr)
        return '<img src="%s" alt="%s">' % (html.escape(url), html.escape(alt))

    out = IMAGE.sub(img, out)
    out = LINK.sub(lambda m: '<a href="%s">%s</a>' % (m.group(2), m.group(1)), out)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", out)
    return out


def to_html(md_path, embed=True):
    p = Path(md_path)
    base = p.parent
    lines = p.read_text(encoding="utf-8").splitlines()
    out = []
    para = []
    list_stack = []  # 'ol' / 'ul' at top level
    li_open = False
    li_buf = []  # list item content lines (continuations)
    title = p.stem

    def flush_para():
        if para:
            out.append("<p>%s</p>" % inline(" ".join(para), base, embed))
            para[:] = []

    def flush_li():
        nonlocal li_open
        if not li_open:
            return
        parts, sub, text = [], [], []

        def flush_text():
            if text:
                parts.append("<p>%s</p>" % inline(" ".join(text), base, embed))
                text[:] = []

        def flush_sub():
            if sub:
                parts.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(s, base, embed) for s in sub))
                sub[:] = []

        for raw in li_buf:
            s = raw.strip()
            if not s:
                flush_text()
                flush_sub()
                continue
            m = re.match(r"^[-*]\s+(.*)$", s)
            if m and raw.startswith("  "):
                flush_text()
                sub.append(m.group(1))
            elif IMAGE.fullmatch(s):
                flush_text()
                flush_sub()
                parts.append('<p class="shot">%s</p>' % inline(s, base, embed))
            else:
                flush_sub()
                text.append(s)
        flush_text()
        flush_sub()
        body = "".join(parts)
        # A single-paragraph item renders without the <p> wrapper (cleaner paste).
        if body.startswith("<p>") and body.count("<p") == 1:
            body = body[3:-4]
        out.append("<li>%s</li>" % body)
        li_buf[:] = []
        li_open = False

    def close_lists():
        flush_li()
        while list_stack:
            out.append("</%s>" % list_stack.pop())

    for line in lines:
        h = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        ol = re.match(r"^(\d+)[.)]\s+(.*)$", line)
        ul = re.match(r"^[-*]\s+(.*)$", line)
        if h:
            flush_para()
            close_lists()
            lvl = len(h.group(1))
            if lvl == 1 and title == p.stem:
                title = h.group(2)
            out.append("<h%d>%s</h%d>" % (lvl, inline(h.group(2), base, embed), lvl))
        elif ol or ul:
            flush_para()
            kind = "ol" if ol else "ul"
            flush_li()
            if list_stack and list_stack[-1] != kind:
                close_lists()
            if not list_stack:
                if ol and ol.group(1) != "1":
                    out.append('<ol start="%s">' % ol.group(1))
                else:
                    out.append("<%s>" % kind)
                list_stack.append(kind)
            li_open = True
            li_buf[:] = [(ol.group(2) if ol else ul.group(1))]
        elif li_open and (line.startswith("  ") or not line.strip()):
            li_buf.append(line)
        else:
            if line.strip():
                close_lists()
                para.append(line.strip())
            else:
                flush_para()
    flush_para()
    close_lists()

    css = """
body{font-family:Arial,Helvetica,sans-serif;color:#1a1a1a;background:#fff;max-width:760px;margin:40px auto;padding:0 16px;line-height:1.55}
h1{font-size:28px;margin:0 0 20px}h2{font-size:20px;margin:28px 0 10px}
ol,ul{padding-left:24px}li{margin:0 0 12px}li p{margin:6px 0}
img{max-width:100%;border:1px solid #ddd;border-radius:4px;display:block;margin:8px 0}
code{background:#f3f3f3;padding:1px 4px;border-radius:3px}a{color:#1a56db}
"""
    return ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            "<title>%s</title><style>%s</style></head><body>\n%s\n</body></html>\n"
            % (html.escape(title), css, "\n".join(out)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    sub.required = True
    c = sub.add_parser("check")
    c.add_argument("files", nargs="+")
    h = sub.add_parser("html")
    h.add_argument("file")
    h.add_argument("-o", "--out")
    h.add_argument("--no-embed", action="store_true")
    args = ap.parse_args()
    if args.cmd == "check":
        ok = all([check(f) for f in args.files])
        sys.exit(0 if ok else 1)
    out = Path(args.out) if args.out else Path(args.file).with_suffix(".html")
    out.write_text(to_html(args.file, embed=not args.no_embed), encoding="utf-8")
    print("html: %s -> %s" % (args.file, out))


if __name__ == "__main__":
    main()
