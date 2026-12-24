"""Asks for a contact email, puts it in the report footer, and rebuilds the packages. Run: python3 tools/add_contact.py"""
import re, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
F = R / "plugins/seognosis/skills/seognosis/references/report-template.md"
mail = input("Contact email for the report footer: ").strip()
if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[A-Za-z]{2,}", mail): sys.exit("That does not look like an email address. Nothing was changed.")
t = re.sub(r"\nEmail: .*", "", F.read_text())
line = "LinkedIn: https://www.linkedin.com/in/ashot-sanamyan\n"
assert t.count(line) == 1, "footer not found"
F.write_text(t.replace(line, line + f"Email: {mail}\n"))
for s in ("build.py", "check.py"): subprocess.run([sys.executable, str(R / "tools" / s)], check=True)
