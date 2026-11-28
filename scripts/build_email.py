"""Validate LinkedIn drafts and build the review email (HTML + plain text).

Usage: python3 build_email.py drafts/file.json out_dir
Fails if any banned character is present.
"""
import html
import json
import sys
from pathlib import Path

BANNED = {"\u2014": "em-dash", "\u2013": "en-dash", "\u2015": "horizontal bar"}
MAX_CHARS = 3000  # LinkedIn post limit
REQUIRED_TAGS = ["#GenieOnHire", "#Delhi", "#Mumbai", "#Pune", "#Bengaluru"]


def validate(posts):
    errors = []
    for i, p in enumerate(posts, 1):
        text = p["post"]
        for ch, name in BANNED.items():
            if ch in text:
                errors.append(f"Post {i}: contains {name}")
        if " -- " in text:
            errors.append(f"Post {i}: contains '--' used as a dash")
        missing = [h for h in REQUIRED_TAGS if h not in text]
        if missing:
            errors.append(f"Post {i}: missing hashtags {missing}")
        if len(text) > MAX_CHARS:
            errors.append(f"Post {i}: {len(text)} chars, over {MAX_CHARS}")
    return errors


def build(p, n, total):
    esc = html.escape(p["post"])
    preview = esc.replace("\n", "<br>")
    htmlbody = f"""<div style="font-family:Arial,sans-serif;max-width:640px;color:#222">
<p style="color:#666;font-size:13px">Draft {n} of {total} | Audience: {html.escape(p['audience'])} | Pillar: {html.escape(p['pillar'])}<br>Facts from: {html.escape(p['source'])}</p>
<h3 style="margin:16px 0 8px">Preview</h3>
<div style="border:1px solid #ddd;border-radius:8px;padding:16px;line-height:1.5;background:#fafafa">{preview}</div>
<h3 style="margin:20px 0 8px">Copy and paste (select all inside the box)</h3>
<pre style="border:1px dashed #999;padding:12px;white-space:pre-wrap;font-family:Arial,sans-serif;font-size:14px">{esc}</pre>
<p style="color:#666;font-size:13px">Characters: {len(p['post'])} / {MAX_CHARS}</p>
</div>"""
    plain = (f"Draft {n} of {total} | Audience: {p['audience']} | Pillar: {p['pillar']}\n"
             f"Facts from: {p['source']}\n\n----- COPY BELOW -----\n\n{p['post']}\n\n----- END -----\n")
    return htmlbody, plain


def main():
    posts = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    errs = validate(posts)
    if errs:
        print("FAIL\n" + "\n".join(errs)); sys.exit(1)
    parts = []
    for n, p in enumerate(posts, 1):
        h, t = build(p, n, len(posts))
        h = h.replace(f"Draft {n} of {len(posts)}", f"<b>OPTION {n}</b>", 1)
        parts.append(h)
        (out / f"draft{n}.html").write_text(h); (out / f"draft{n}.txt").write_text(t)
    combined = ('<div style="font-family:Arial,sans-serif;max-width:640px">'
                '<p>Good morning! Here are today\'s 2 LinkedIn options. Pick the one you like, '
                'copy the text from its box and post it.</p></div>'
                + '<hr style="margin:28px 0">'.join(parts))
    (out / "email.html").write_text(combined)
    print(f"PASS: {len(posts)} posts, no banned dashes, all under {MAX_CHARS} chars")


if __name__ == "__main__":
    main()
