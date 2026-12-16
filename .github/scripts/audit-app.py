from pathlib import Path
import json

root = Path("app")
src = root / "src"
print("=== MAHARATINO MVP AUDIT ===")
print("Source files:")
for p in sorted(src.rglob("*")):
    if p.is_file():
        print(f"- {p.relative_to(root)} ({p.stat().st_size} bytes)")

pkg = root / "package.json"
if pkg.exists():
    data = json.loads(pkg.read_text(encoding="utf-8"))
    print()
    print("Package scripts:", json.dumps(data.get("scripts", {}), ensure_ascii=False))
    print("Dependencies:", json.dumps(data.get("dependencies", {}), ensure_ascii=False))

files = [p for p in src.rglob("*") if p.suffix in (".tsx", ".ts", ".jsx", ".js")]
checks = {
    "React state": ["useState("],
    "API / network calls": ["fetch(", "axios."],
    "Navigation / routes": ["BrowserRouter", "Routes", "<Route", "navigate(", "window.location"],
    "Forms": ["<form", "onSubmit", "<input", "<textarea"],
    "Buttons / interactions": ["<button", "onClick=", "onChange="],
    "Persistence": ["localStorage", "sessionStorage", "indexedDB"],
    "Video / audio": ["<video", "<audio", ".mp4", ".webm", "youtube", "vimeo"],
    "Backend / auth / payments": ["supabase", "firebase", "signIn", "signUp", "checkout", "stripe", "database"],
    "Incomplete markers": ["TODO", "FIXME", "coming soon", "به زودی", "در حال توسعه", "نمونه آزمایشی"],
}
for title, needles in checks.items():
    print()
    print("=== " + title + " ===")
    found = 0
    for p in files:
        for number, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            lower = line.lower()
            if any(needle.lower() in lower for needle in needles):
                print(f"{p.relative_to(root)}:{number}: {line.strip()[:220]}")
                found += 1
                if found >= 60:
                    print("... output capped ...")
                    break
        if found >= 60:
            break
    if not found:
        print("(none found)")

print()
print("=== COMPONENT / PAGE FUNCTIONS ===")
for p in files:
    for number, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith("function ") or stripped.startswith("export default function "):
            print(f"{p.relative_to(root)}:{number}: {stripped[:200]}")

app_file = src / "App.tsx"
if app_file.exists():
    lines = app_file.read_text(encoding="utf-8", errors="replace").splitlines()
    for start, end in [(1, 108), (176, 240), (306, 434), (434, 498), (530, 650)]:
        print()
        print(f"=== App.tsx lines {start}-{end} ===")
        for number in range(start, min(end, len(lines)) + 1):
            print(f"{number}: {lines[number - 1]}")

# Temporary diagnostics for the previous-lesson navigation issue.
for p in files:
    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    for i, line in enumerate(lines):
        if any(term in line for term in ("درس قبلی", "ادامه یادگیری", "ادامه مسیر")):
            print(f"=== NAV DIAGNOSTIC {p.relative_to(root)}:{i+1} ===")
            for j in range(max(0, i-8), min(len(lines), i+10)):
                print(f"{j+1}: {lines[j]}")
