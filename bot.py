from pathlib import Path
from datetime import datetime, timezone
import ast

ROOT = Path(__file__).parent
REPORT_DIR = ROOT / "reports"
REPORT_DIR.mkdir(exist_ok=True)

# Check Python source files, excluding Git and virtual environments.
excluded = {".git", ".venv", "venv", "__pycache__"}
python_files = [
    path for path in ROOT.rglob("*.py")
    if not any(part in excluded for part in path.parts)
]





valid_files = []
errors = []

for path in python_files:
    try:
        ast.parse(path.read_text(encoding="utf-8"))
        valid_files.append(path)
    except (SyntaxError, UnicodeDecodeError) as error:
        errors.append(f"{path.relative_to(ROOT)}: {error}")

now = datetime.now(timezone.utc)
report = f"""# Daily Project Maintenance

- Date (UTC): {now.strftime('%Y-%m-%d')}
- Python files checked: {len(python_files)}
- Valid Python files: {len(valid_files)}
- Files with errors: {len(errors)}

## Validation results
"""

if errors:
    report += "\n".join(f"- {error}" for error in errors)
else:
    report += "\nAll Python files passed syntax validation."

report += "\n"
report_path = REPORT_DIR / "daily-report.md"
report_path.write_text(report, encoding="utf-8")

print(f"Checked {len(python_files)} Python file(s).")
print(f"Report written to {report_path.relative_to(ROOT)}.")
