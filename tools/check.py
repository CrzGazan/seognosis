"""Checks that the skill and its packages follow the project rules. Run: python3 tools/check.py"""
import re, sys, json, zipfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent
K = R / "plugins/seognosis/skills/seognosis"
PARTS = ["reading-pages", "access", "technical", "ai-built-sites", "content", "ai-answers", "research", "engines", "report-template"]
bad = []
def need(ok, msg):
    if not ok: bad.append(msg)
skill = (K / "SKILL.md").read_text() if (K / "SKILL.md").is_file() else ""
need(skill, "SKILL.md is missing")
m = re.match(r"---\n(.*?)\n---\n", skill, re.S)
need(m, "no frontmatter")
if m:
    f = dict(l.split(": ", 1) for l in m[1].splitlines())
    need(set(f) == {"name", "description"}, f"frontmatter fields: {sorted(f)}")
    need(f.get("name") == K.name, "name must match the folder")
    d = f.get("description", "").strip('"'); need(0 < len(d) <= 1024, f"description length {len(d)}")
    need("<" not in d and ">" not in d and ": " not in d, "characters in description that can break some importers")
need(len(skill.splitlines()) < 300, "SKILL.md is too long")
for p in PARTS:
    need((K / f"references/{p}.md").is_file(), f"missing references/{p}.md")
    need(f"references/{p}.md" in skill, f"SKILL.md does not point to {p}")
for ref in set(re.findall(r"references/[\w-]+\.md", skill)):
    need((K / ref).is_file(), f"dead pointer {ref}")
files = [p for p in K.rglob("*") if p.is_file()]
need(all(p.suffix == ".md" for p in files), "only .md files are allowed in the skill")
public = files + [R / "README.md", R / "plugins/seognosis/README.md", R / "tests/answer-key.md"]
for p in public:
    t = p.read_text() if p.is_file() else ""
    need(t, f"{p.name} is missing or empty")
    need("\u2014" not in t and "\u2013" not in t, f"long dash in {p.name}")
for p in files:
    need(not re.search(r"mcp__|WebFetch|WebSearch|SendUserFile", p.read_text()), f"tool name of one AI in {p.name}")
for j in [".claude-plugin/marketplace.json", "plugins/seognosis/.claude-plugin/plugin.json"]:
    try: json.loads((R / j).read_text())
    except Exception as e: bad.append(f"{j}: {e}")
z, t = R / "dist/seognosis.zip", R / "dist/seognosis.txt"
if z.is_file():
    zf = zipfile.ZipFile(z)
    want = {f"seognosis/{p.relative_to(K)}": p for p in files}
    need(set(zf.namelist()) == set(want), "ZIP content differs from the skill")
    need(all(zf.read(n) == p.read_bytes() for n, p in want.items() if n in zf.namelist()), "ZIP is out of date, run tools/build.py")
else: bad.append("dist/seognosis.zip is missing")
pz = R / "dist/seognosis-plugin.zip"
if pz.is_file():
    zf = zipfile.ZipFile(pz); P = R / "plugins/seognosis"
    want = {str(p.relative_to(P)): p for p in P.rglob("*") if p.is_file()}
    need(set(zf.namelist()) == set(want), "plugin ZIP content differs from the plugin")
    need(all(zf.read(n) == p.read_bytes() for n, p in want.items() if n in zf.namelist()), "plugin ZIP is out of date")
else: bad.append("dist/seognosis-plugin.zip is missing")
gz = R / "dist/seognosis-gemini.zip"
if gz.is_file():
    zf = zipfile.ZipFile(gz)
    need({n: zf.read(n) for n in zf.namelist()} == {str(p.relative_to(K)): p.read_bytes() for p in files}, "Gemini ZIP is wrong or out of date")
else: bad.append("dist/seognosis-gemini.zip is missing")
txt = t.read_text() if t.is_file() else ""
for p in files:
    body = re.sub(r"^---\n.*?\n---\n", "", p.read_text(), flags=re.S).strip()
    need(body in txt, f"text file misses {p.name} or is out of date")
print("\n".join("FAIL " + b for b in bad) or f"OK: {len(files)} skill files, {sum(len(p.read_text().split()) for p in files)} words")
sys.exit(bool(bad))
