#!/usr/bin/env python3
"""Convert a Notion "Markdown & CSV" export into an Obsidian vault.

usage: convert.py <export_root_dir> <vault_out_dir>
"""
import csv, json, os, re, shutil, sys, urllib.parse
from datetime import datetime
from collections import defaultdict

SRC, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
ID_RE = re.compile(r" ([0-9a-f]{32})$")
HEX32 = re.compile(r"[0-9a-f]{32}")
UUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
BAD = re.compile(r'[\\/:*?"<>|#^\[\]]')

def norm(i): return i.replace("-", "").lower()

def sanitize(t, limit=140):
    t = BAD.sub(" ", t)
    t = re.sub(r"\s+", " ", t).strip().strip(".")
    if len(t) > limit:
        t = t[:limit].rsplit(" ", 1)[0].strip()
    return t or "Untitled"

# ---------- 1. inventory ----------
pages = {}      # id -> dict(src, title, stem, dir)
dbs = {}        # id -> dict(name, csv, all_csv, dir, header)
linked_views = {}  # id -> header (Untitled csv = linked view)
assets = []
for root, dirs, files in os.walk(SRC):
    for f in files:
        p = os.path.join(root, f)
        stem, ext = os.path.splitext(f)
        m = ID_RE.search(stem.replace("_all", ""))
        if ext == ".md" and m:
            with open(p, encoding="utf-8") as fh:
                first = fh.readline()
            title = first[2:].strip() if first.startswith("# ") else stem[:-33]
            pages[m.group(1)] = dict(src=p, title=title, stem=stem[:-33], dir=root)
        elif ext == ".csv" and m:
            i = m.group(1)
            name = stem.replace("_all", "")[:-33]
            d = dbs.setdefault(i, dict(name=name, dir=root, csv=None, all_csv=None))
            if stem.endswith("_all"): d["all_csv"] = p
            else: d["csv"] = p
        else:
            assets.append(p)

for i, d in list(dbs.items()):
    src = d["all_csv"] or d["csv"]
    with open(src, encoding="utf-8-sig") as fh:
        rows = list(csv.reader(fh))
    d["header"] = rows[0] if rows else []
    d["nrows"] = len(rows) - 1
    if d["name"] == "Untitled":
        linked_views[i] = d["header"]
        del dbs[i]

# A linked view points at the real database whose header is a superset, same title column
def resolve_view(header):
    best = None
    for i, d in dbs.items():
        if d["header"] and d["header"][0] == header[0] and set(header) <= set(d["header"]):
            if best is None or d["nrows"] > dbs[best]["nrows"]:
                best = i
    return best
view_target = {i: resolve_view(h) for i, h in linked_views.items()}

# rows: pages whose parent dir is a db dir (same name, sibling csv)
db_by_dir = {}
for i, d in dbs.items():
    db_by_dir[os.path.join(d["dir"], d["name"])] = i
for i, pg in pages.items():
    pg["db"] = db_by_dir.get(pg["dir"])

# ---------- 2. new paths ----------
used = set()
def unique(name):
    base, n = name, 2
    while name.lower() in used:
        name = f"{base} ({n})"; n += 1
    used.add(name.lower())
    return name

# directory mapping: src dir -> out dir (rename dirs after their page titles)
page_by_dirstem = {(pg["dir"], pg["stem"]): i for i, pg in pages.items()}
dirmap = {os.path.abspath(SRC): os.path.abspath(OUT)}
def out_dir(src_dir):
    src_dir = os.path.abspath(src_dir)
    if src_dir in dirmap: return dirmap[src_dir]
    parent, base = os.path.split(src_dir)
    po = out_dir(parent)
    pid = page_by_dirstem.get((parent, base))
    if pid: nm = pages[pid]["name_hint"]
    else:
        did = db_by_dir.get(src_dir)
        nm = sanitize(dbs[did]["name"]) if did else sanitize(base)
    dirmap[src_dir] = os.path.join(po, nm)
    return dirmap[src_dir]

# names first (so dir names can use page titles); db index notes reserve their names
for i, d in dbs.items():
    d["note"] = unique(sanitize(d["name"]))
for i, pg in sorted(pages.items(), key=lambda kv: (kv[1]["db"] is not None, kv[1]["src"])):
    pg["name"] = unique(sanitize(pg["title"]))
    pg["name_hint"] = pg["name"]
for i, pg in pages.items():
    src_dir = os.path.abspath(pg["dir"])
    child_dir = os.path.join(src_dir, pg["stem"])
    od = out_dir(src_dir)
    if os.path.isdir(child_dir):           # page has children -> folder note
        od = out_dir(child_dir)
    pg["out"] = os.path.join(od, pg["name"] + ".md")
for i, d in dbs.items():
    od = out_dir(os.path.join(d["dir"], d["name"]))
    d["out"] = os.path.join(od, d["note"] + ".md")

name_of = {i: pg["name"] for i, pg in pages.items()}
name_of.update({i: d["note"] for i, d in dbs.items()})
for v, t in view_target.items():
    if t: name_of[v] = dbs[t]["note"]

# collection:// ids -> database, learned from app.notion.com/ds/<ws>/<collection>?db=<db> urls
coll = {}
DS_RE = re.compile(r"notion\.(?:so|com)/ds/[0-9a-f]{32}/([0-9a-f]{32})\?db=([0-9a-f]{32})")
for pg in pages.values():
    with open(pg["src"], encoding="utf-8") as fh:
        for c, d in DS_RE.findall(fh.read()):
            if d in name_of: coll[c] = name_of[d]
name_of.update({c: n for c, n in coll.items() if c not in name_of})

# ---------- 3. value + link conversion ----------
def wl(name, text=None, in_table=False):
    sep = "\\|" if in_table else "|"
    if text and text.strip() and text.strip() != name:
        return f"[[{name}{sep}{text.strip()}]]"
    return f"[[{name}]]"

def ids_in(s):
    return [norm(x) for x in HEX32.findall(s.replace("-", ""))]

def resolve_target(target):
    """Return vault name for a link target, or None."""
    t = urllib.parse.unquote(target)
    if t.startswith(("http://", "https://")) and "notion." not in t:
        return None
    m = re.search(r"db=([0-9a-f]{32})", t)
    if m and m.group(1) in name_of: return name_of[m.group(1)]
    for x in reversed(HEX32.findall(t.replace("-", ""))):
        if x in name_of: return name_of[x]
    return None

AUTOFILE = re.compile(r"\[([\w.-]+\.(?:md|py|json|js|mjs|ts|tsx|html|css|txt|csv|ya?ml|toml|sh|jsonl|xml))\]\(https?://\1/?\)")
MDLINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+(?:\s[^)]*)?)\)")

def fix_asset(target, src_file, out_file):
    t = urllib.parse.unquote(target)
    if re.match(r"^[a-z]+://", t) or t.startswith(("#", "mailto:")): return None
    absrc = os.path.normpath(os.path.join(os.path.dirname(src_file), t))
    if not os.path.exists(absrc): return None
    newabs = asset_out.get(absrc)
    if not newabs: return None
    rel = os.path.relpath(newabs, os.path.dirname(out_file))
    return urllib.parse.quote(rel)

def convert_text(text, src_file, out_file):
    out, in_code = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code; out.append(line); continue
        if in_code: out.append(line); continue
        in_table = line.lstrip().startswith("|")
        def sub(m):
            bang, label, target = m.groups()
            target = target.split(" ")[0]
            a = fix_asset(target, src_file, out_file)
            if a: return f"{bang}[{label}]({a})"
            n = resolve_target(target)
            if n and not bang: return wl(n, label, in_table)
            return m.group(0)
        # protect inline code
        line = AUTOFILE.sub(lambda m: f"`{m.group(1)}`", line).replace("[[toc]]", "")
        parts = re.split(r"(`[^`]*`)", line)
        for k in range(0, len(parts), 2):
            seg = MDLINK.sub(sub, parts[k])
            # bare notion urls
            seg = re.sub(r"https?://(?:www\.|app\.)?notion\.(?:so|com)/[^\s)\]>|]+",
                         lambda m: (lambda n: wl(n, None, in_table) if n else m.group(0))(resolve_target(m.group(0))), seg)
            # bare ids (32-hex or uuid) of known pages
            def bare(m):
                n = name_of.get(norm(m.group(0)))
                return wl(n, None, in_table) if n else m.group(0)
            seg = UUID.sub(bare, seg)
            seg = re.sub(r"(?<![0-9a-f/=\[])[0-9a-f]{32}(?![0-9a-f])", bare, seg)
            parts[k] = seg
        out.append("".join(parts))
    return "\n".join(out)

DATE_FMTS = ["%B %d, %Y %I:%M %p", "%B %d, %Y"]
def conv_value(v, src_file):
    v = v.strip()
    if v in ("Yes", "No"): return v == "Yes"
    links = re.findall(r"([^,()]+?)\s*\(([^)]*?\.md)\)", v)
    if links:
        res = []
        for label, tgt in links:
            n = resolve_target(tgt)
            res.append(f"[[{n}]]" if n else label.strip())
        return res
    base = re.sub(r"\s*\((?:EST|EDT|UTC|GMT)\)$", "", v)
    for f in DATE_FMTS:
        try:
            dt = datetime.strptime(base, f)
            return dt.strftime("%Y-%m-%dT%H:%M" if "%I" in f else "%Y-%m-%d")
        except ValueError: pass
    n = resolve_target(v) if HEX32.search(v.replace("-", "")) and " " not in v else None
    if n: return f"[[{n}]]"
    def bare(m):
        n = name_of.get(norm(m.group(0)))
        return f"[[{n}]]" if n else m.group(0)
    v = re.sub(r"https?://(?:www\.|app\.)?notion\.(?:so|com)/[^\s)\]>|]+",
               lambda m: (lambda n: f"[[{n}]]" if n else m.group(0))(resolve_target(m.group(0))), v)
    v = UUID.sub(bare, v)
    return re.sub(r"(?<![0-9a-f/=\[])[0-9a-f]{32}(?![0-9a-f])", bare, v)

def yaml_key(k):
    return k if re.fullmatch(r"[A-Za-z][A-Za-z0-9 _-]*", k) else json.dumps(k)

def yaml_dump(d):
    lines = ["---"]
    for k, v in d.items():
        if isinstance(v, list):
            lines.append(f"{yaml_key(k)}:")
            lines += [f"  - {json.dumps(x, ensure_ascii=False)}" for x in v]
        elif isinstance(v, bool):
            lines.append(f"{yaml_key(k)}: {'true' if v else 'false'}")
        else:
            lines.append(f"{yaml_key(k)}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines)

# ---------- 4. copy assets ----------
asset_out = {}
for a in assets:
    a = os.path.abspath(a)
    od = out_dir(os.path.dirname(a))
    fn = os.path.basename(a)
    asset_out[a] = os.path.join(od, fn)

for a, dest in asset_out.items():
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copy2(a, dest)

# ---------- 5. write pages ----------
report = defaultdict(int)
for i, pg in pages.items():
    with open(pg["src"], encoding="utf-8") as fh:
        lines = fh.read().split("\n")
    if lines and lines[0].startswith("# "): lines = lines[1:]
    fm = {"title": pg["title"]}
    if pg["db"]:
        hdr = set(dbs[pg["db"]]["header"])
        fm["type"] = dbs[pg["db"]]["note"]
        j = 0
        while j < len(lines) and not lines[j].strip(): j += 1
        while j < len(lines):
            m = re.match(r"^([^:]{1,60}): (.*)$", lines[j])
            if m and m.group(1) in hdr:
                fm[m.group(1)] = conv_value(m.group(2), pg["src"]); j += 1
            else: break
        lines = lines[j:]
        report["rows"] += 1
    else:
        report["pages"] += 1
    fm["notion_id"] = i
    body = convert_text("\n".join(lines).strip("\n"), pg["src"], pg["out"])
    os.makedirs(os.path.dirname(pg["out"]), exist_ok=True)
    with open(pg["out"], "w", encoding="utf-8") as fh:
        fh.write(yaml_dump(fm) + "\n\n# " + pg["title"] + "\n\n" + body + "\n")

# ---------- 6. database index notes ----------
rows_by_db = defaultdict(list)
for i, pg in pages.items():
    if pg["db"]: rows_by_db[pg["db"]].append(pg)
for i, d in dbs.items():
    folder = os.path.relpath(os.path.dirname(d["out"]), OUT)
    rows = sorted(rows_by_db[i], key=lambda p: p["name"].lower())
    title_prop = d["header"][0] if d["header"] else "Title"
    body = [yaml_dump({"title": d["name"], "type": "database", "notion_id": i,
                       "fields": d["header"], "rows": len(rows)}), "",
            f"# {d['name']}", "",
            f"Database: one note per row in this folder. Fields live in each note's frontmatter (`type: {d['note']}`).",
            f"Title field: `{title_prop}`. Rows in export: {d['nrows']}; notes written: {len(rows)}.", "",
            "## Fields", "", ", ".join(f"`{h}`" for h in d["header"]), "",
            "## Live view (Dataview)", "", "```dataview",
            f'TABLE WITHOUT ID file.link AS "{title_prop}"' +
            "".join(f', {json.dumps(h) if " " in h else h}' for h in d["header"][1:6] if h in ("Status", "Date", "Area", "Assigned to", "Priority", "Level", "Publish date", "Bot", "Action", "Logged", "Verification", "Type", "Format")),
            f'FROM "{folder}"', f'WHERE type = "{d["note"]}"', "```", "",
            "## All rows", ""] + [f"- [[{p['name']}]]" for p in rows]
    os.makedirs(os.path.dirname(d["out"]), exist_ok=True)
    if os.path.exists(d["out"]):
        raise SystemExit(f"collision {d['out']}")
    with open(d["out"], "w", encoding="utf-8") as fh:
        fh.write("\n".join(body) + "\n")
    report["databases"] += 1

report["assets"] = len(asset_out)
report["linked_views"] = len(linked_views)
report["unresolved_views"] = sum(1 for v in view_target.values() if not v)
json.dump({"report": report,
           "dbs": {d["note"]: {"export_rows": d["nrows"], "notes": len(rows_by_db[i])} for i, d in dbs.items()},
           "collections": coll},
          open(os.path.join(OUT, ".migration-report.json"), "w"), indent=1)
print(json.dumps(report, indent=1))
