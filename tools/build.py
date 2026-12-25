"""Makes dist/seognosis.zip (skill), dist/seognosis-gemini.zip (skill for Gemini in Chrome), dist/seognosis-plugin.zip (plugin) and dist/seognosis.txt from the skill. Run: python3 tools/build.py"""
import re, zipfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent
K = R / "plugins/seognosis/skills/seognosis"
ORDER = ["reading-pages", "access", "technical", "ai-built-sites", "content", "ai-answers", "research", "engines", "report-template"]
files = [K / "SKILL.md"] + [K / f"references/{n}.md" for n in ORDER]
D = R / "dist"; D.mkdir(exist_ok=True)
# Gemini in Chrome wants SKILL.md at the top of the ZIP, others want it inside a folder.
for name, top in [("seognosis.zip", "seognosis/"), ("seognosis-gemini.zip", "")]:
    with zipfile.ZipFile(D / name, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            i = zipfile.ZipInfo(f"{top}{f.relative_to(K)}", (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16
            z.writestr(i, f.read_bytes())
P = R / "plugins/seognosis"
with zipfile.ZipFile(D / "seognosis-plugin.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in [P / ".claude-plugin/plugin.json", P / ".claude-plugin/icon.png", P / "README.md", P / "LICENSE"] + files:
        i = zipfile.ZipInfo(str(f.relative_to(P)), (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o644 << 16
        z.writestr(i, f.read_bytes())
out = ["SEOGNOSIS: INSTRUCTIONS FOR AN AI ASSISTANT\n\nThe person who gave you this file wants you to check their website. Follow the instructions below. "
       "Where the text names a file such as references/access.md, use the part with that name in this same file. Start with step 1.\n"]
for f in files:
    body = re.sub(r"^---\n.*?\n---\n", "", f.read_text(), flags=re.S).strip()
    out.append(f"\n===== PART: {f.relative_to(K)} =====\n\n{body}\n")
(D / "seognosis.txt").write_text("".join(out))
print("built", *(f"{p.name} {p.stat().st_size // 1024} KB" for p in sorted(D.iterdir())))
