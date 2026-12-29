#!/usr/bin/env python3
"""Print live pages of Apple's Human Interface Guidelines as plain text.

The HIG site needs a browser; Apple also serves each page as JSON, which this reads.

    python3 hig.py layout digital-crown
    python3 hig.py --list

Page names are the last part of the address:
https://developer.apple.com/design/human-interface-guidelines/<page>
"""

import json
import subprocess
import sys

DATA = "https://developer.apple.com/tutorials/data"
BASE = "/design/human-interface-guidelines"


def get(url):
    r = subprocess.run(
        ["curl", "-sSf", "--max-time", "30", url], capture_output=True, check=False, text=True
    )
    if r.returncode:
        raise SystemExit(f"could not read {url}: {r.stderr.strip()}")
    return json.loads(r.stdout)


def inl(x, refs):
    o = ""
    for i in x or []:
        t = i.get("type")
        if t == "text":
            o += i["text"]
        elif t in (
            "strong",
            "emphasis",
            "newTerm",
            "strikethrough",
            "superscript",
            "subscript",
        ):
            s = inl(i.get("inlineContent"), refs)
            o += f"**{s}**" if t == "strong" else s
        elif t == "codeVoice":
            o += "`" + i["code"] + "`"
        elif t == "reference":
            o += i.get("overridingTitle") or refs.get(i["identifier"], {}).get(
                "title", ""
            )
        elif t == "image":
            a = refs.get(i["identifier"], {}).get("alt")
            o += f"[img: {a}]" if a else ""
        elif t == "link":
            o += i.get("title", "")
        else:
            o += inl(i.get("inlineContent"), refs)
    return o


def blk(c, refs, ind=""):
    o = []
    for b in c or []:
        t = b.get("type")
        if t == "heading":
            o.append("\n" + "#" * b["level"] + " " + b["text"])
        elif t == "paragraph":
            s = inl(b["inlineContent"], refs)
            if s.strip():
                o.append(ind + s)
        elif t in ("unorderedList", "orderedList"):
            for it in b["items"]:
                o.append(ind + "- " + blk(it["content"], refs, "").replace("\n", " "))
        elif t == "aside":
            o.append(
                ind + f"[{b.get('name') or b.get('style')}] " + blk(b["content"], refs)
            )
        elif t == "table":
            for r in b["rows"]:
                o.append(
                    ind + "| " + " | ".join(blk(x, refs).replace("\n", " ") for x in r)
                )
        elif t == "row":
            for col in b["columns"]:
                o.append(blk(col["content"], refs, ind))
        elif t == "tabNavigator":
            for tb in b["tabs"]:
                o.append(f"<{tb['title']}>\n" + blk(tb["content"], refs, ind))
        elif t == "termList":
            for it in b["items"]:
                o.append(
                    "- "
                    + inl(it["term"]["inlineContent"], refs)
                    + ": "
                    + blk(it["definition"]["content"], refs)
                )
        elif t == "small":
            x = inl(b.get("inlineContent"), refs)
            if x.strip():
                o.append(ind + "(note) " + x)
        elif t == "codeListing":
            o.append("\n".join(b["code"]))
        elif t in ("links", "video", "image", "thematicBreak"):
            a = refs.get(b.get("identifier", ""), {}).get("alt")
            if a:
                o.append(f"[{t}: {a}]")
        elif b.get("content"):
            o.append(blk(b["content"], refs, ind))
        else:
            o.append(f"[[unhandled {t}]]")
    return "\n".join(x for x in o if x)


def render(d):
    refs = d.get("references", {})
    m = d["metadata"]
    cm = m.get("customMetadata", {})
    text = "\n".join(
        blk(s.get("content"), refs) for s in d.get("primaryContentSections", [])
    )
    return f"# {m['title']}\n{inl(d.get('abstract'), refs)}\nlast change: {cm.get('alert-date', '-')} {cm.get('alert-text', '')}\n{text}\n"


def names(node, out):
    if isinstance(node, dict):
        p = (node.get("path") or "").lower()
        if p.startswith(BASE + "/"):
            out.add(p[len(BASE) + 1 :])
        for v in node.values():
            names(v, out)
    elif isinstance(node, list):
        for v in node:
            names(v, out)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
    elif args[0] == "--list":
        print(
            "\n".join(
                sorted(
                    names(
                        get(f"{DATA}/index/design--human-interface-guidelines"), set()
                    )
                )
            )
        )
    else:
        for a in args:
            print(render(get(f"{DATA}{BASE}/{a.lower()}.json")))
