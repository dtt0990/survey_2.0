#!/usr/bin/env python3
"""
Apply THT Survey v11 UX patch to a downloaded copy of dtt0990/survey_2.0.

Run this script from the extracted GitHub repository root, beside index.html.
It preserves the existing Apps Script API contract, survey logic, admin workflow,
branding assets, CNAME and all other repository files.
"""
from pathlib import Path
import re
import shutil
import zipfile
import sys

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index.html"
CSS = ROOT / "mobile-ux-v11.css"
JS = ROOT / "mobile-ux-v11.js"
OUTPUT = ROOT / "THT_Customer_Survey_v11_GitHub_Ready.zip"
BUILD_DIR = ROOT / "_UPLOAD_THT_SURVEY_V11"
BACKUP = ROOT / "index.html.pre-v11.bak"

def fail(message):
    print("ERROR:", message)
    sys.exit(1)

if not INDEX.exists():
    fail("Không tìm thấy index.html. Hãy đặt apply_v11.py tại thư mục gốc repository.")
if not CSS.exists() or not JS.exists():
    fail("Thiếu mobile-ux-v11.css hoặc mobile-ux-v11.js. Giải nén toàn bộ Upgrade Kit vào root repository.")

html = INDEX.read_text(encoding="utf-8")
required_markers = [
    "const DRAFT_KEY=\"tht_survey_likert_2026_v6\"",
    "const API_URL",
    'id="mobileActions"',
    "function saveDraft()",
    "function restoreDraft()",
]
for marker in required_markers:
    if marker not in html:
        fail(f"Source hiện tại không khớp bản nền đã kiểm tra: thiếu {marker!r}. Không sửa file để tránh làm hỏng logic.")

css_tag = '<link rel="stylesheet" href="mobile-ux-v11.css" data-tht-v11="css">'
js_tag = '<script src="mobile-ux-v11.js" defer data-tht-v11="js"></script>'
migration_tag = """<script data-tht-v11="session-draft">
/* One-time migration: move any unfinished draft from persistent localStorage
   to sessionStorage, then keep subsequent drafts within this browser tab. */
(() => {
  const key = "tht_survey_likert_2026_v6";
  try {
    const oldDraft = localStorage.getItem(key);
    if (oldDraft && !sessionStorage.getItem(key)) sessionStorage.setItem(key, oldDraft);
    localStorage.removeItem(key);
  } catch (error) {
    console.warn("Session-only draft storage is unavailable.", error);
  }
})();
</script>"""

# Make the draft temporary to reduce long-lived storage of respondent name/email.
storage_pattern = re.compile(r'localStorage\.(getItem|removeItem)\(DRAFT_KEY\)')
storage_matches = storage_pattern.findall(html)
set_pattern = re.compile(r'localStorage\.setItem\(DRAFT_KEY,')
set_matches = set_pattern.findall(html)
if len(storage_matches) != 5 or len(set_matches) != 1:
    fail(f"Số lệnh lưu bản nháp không khớp source đã kiểm tra (get/remove={len(storage_matches)}, set={len(set_matches)}). Dừng để kiểm tra thủ công.")
html = storage_pattern.sub(r'sessionStorage.\1(DRAFT_KEY)', html)
html = set_pattern.sub('sessionStorage.setItem(DRAFT_KEY,', html)

# Update browser chrome colour to match the approved THT navy identity.
html = re.sub(
    r'(<meta\s+name="theme-color"\s+content=")[^"]+(")',
    r'\g<1>#1b2058\2',
    html,
    count=1
)

# Remove only our own prior tags if the script is rerun.
html = re.sub(r'\s*<link rel="stylesheet" href="mobile-ux-v11\.css"[^>]*>', '', html)
html = re.sub(r'\s*<script src="mobile-ux-v11\.js"[^>]*></script>', '', html)
html = re.sub(r'\s*<script data-tht-v11="session-draft">[\s\S]*?</script>', '', html)

if "</head>" not in html or "</body>" not in html:
    fail("Không tìm thấy thẻ đóng head/body hợp lệ.")

html = html.replace("</head>", f"  {css_tag}\n  {migration_tag}\n</head>", 1)
html = html.replace("</body>", f"  {js_tag}\n</body>", 1)

if not BACKUP.exists():
    shutil.copy2(INDEX, BACKUP)
INDEX.write_text(html, encoding="utf-8")
print("Updated:", INDEX.name)
print("Draft storage:", "sessionStorage (tab-scoped)")
print("API endpoint:", "preserved")

# Copy the complete website root into a clean upload folder.
if BUILD_DIR.exists():
    shutil.rmtree(BUILD_DIR)
BUILD_DIR.mkdir(parents=True)

excluded_names = {
    ".git", "__pycache__", BUILD_DIR.name,
    OUTPUT.name, BACKUP.name, "apply_v11.py", "UPGRADE_KIT_README.md"
}
for item in ROOT.iterdir():
    if item.name in excluded_names or item.name == ".DS_Store":
        continue
    if item.is_dir():
        shutil.copytree(item, BUILD_DIR / item.name, ignore=shutil.ignore_patterns(".git", "__pycache__", ".DS_Store"))
    elif item.is_file() and item.suffix.lower() not in {".zip", ".bak"}:
        shutil.copy2(item, BUILD_DIR / item.name)

# Include an implementation note and a manual test checklist in the upload.
(BUILD_DIR / "RELEASE_NOTES_V11.md").write_text(
"""# THT Customer Survey — v11

- Preserves the existing survey, scoring, customer lookup, clarification, dashboard, Smart Insights and Issue/Action workflow.
- Keeps the existing Apps Script API URL and Google Sheets Master.
- Adds a mobile-first THT navy/teal digital visual layer, glass/bento surfaces, better touch targets, fixed safe-area-aware mobile navigation and responsive admin navigation.
- Moves unfinished respondent drafts from persistent localStorage to tab-scoped sessionStorage. Existing unfinished drafts are migrated once, then removed from localStorage.
- No Apps Script deployment or Library version change is required for this frontend-only release.
""", encoding="utf-8"
)
(BUILD_DIR / "MOBILE_QA_CHECKLIST.md").write_text(
"""# Mobile QA checklist

Test at 360px, 390px, 430px and tablet width, in both Vietnamese and English.

## Customer survey
- [ ] Home page: logo, language switch and both entry choices fit without horizontal scrolling.
- [ ] Start survey: company search suggestions are tappable and not hidden behind the keyboard.
- [ ] Respondent name/email fields use readable 16px text and do not trigger iOS zoom.
- [ ] Each Likert option is easy to tap; selected state is obvious.
- [ ] Required clarification for low ratings and N/A paths still work.
- [ ] Sticky progress stays visible while scrolling.
- [ ] Fixed bottom navigation does not cover the last field or submit button; safe-area padding works.
- [ ] Back/Continue/Submit work on every step; double tapping Submit does not create duplicate responses.
- [ ] Draft survives a page reload in the same tab; closing the tab ends the draft session.
- [ ] VI/EN switching preserves answers.

## Internal workspace
- [ ] Super Admin login and department login.
- [ ] Dashboard tabs scroll horizontally.
- [ ] KPI cards fit in two columns on mobile.
- [ ] Tables scroll horizontally without breaking the page width.
- [ ] Issue assignment, department response, review and evidence upload still work.

## Production checks
- [ ] API `/exec` responds with `success: true` and version `2026-12-10-customer-review-v9`.
- [ ] Submit one controlled test response and verify the expected Google Sheets tabs.
- [ ] Confirm no duplicate rows after retry/error scenarios.
""", encoding="utf-8"
)

# Build a ZIP whose contents are the repository root files (no extra wrapper folder).
if OUTPUT.exists():
    OUTPUT.unlink()
with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=8) as zf:
    for path in sorted(BUILD_DIR.rglob("*")):
        if path.is_file():
            zf.write(path, path.relative_to(BUILD_DIR).as_posix())

print("Created:", OUTPUT)
print("Upload folder:", BUILD_DIR)
print("Files:", sum(1 for p in BUILD_DIR.rglob("*") if p.is_file()))
print("Next: upload the contents of _UPLOAD_THT_SURVEY_V11 to the GitHub main branch in one commit.")
