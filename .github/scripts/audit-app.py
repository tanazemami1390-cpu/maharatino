from pathlib import Path
import json
import re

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
    print("\\nPackage scripts:")
    print(json.dumps(data.get("scripts", {}), ensure_ascii=False))
    print("\\nDependencies:")
    print(json.dumps(data.get("dependencies", {}), ensure_ascii=False))

patterns = {
    "Components / pages": r"(?m)^\\s*(?:export\\s+)?(?:default\\s+)?function\\s+([A-Z][A-Za-z0-9_]*)\\s*\\(",
    "React state": r"useState\\s*\\(",
    "API / network calls": r"fetch\\s*\\(|axios\\.",
    "Navigation / routes": r"react-router|BrowserRouter|Routes|Route|navigate\\(|window\\.location",
    "Forms": r"<form|onSubmit|<input|<textarea",
    "Buttons / interactions": r"<button|onClick=|onChange=",
    "Persistence": r"localStorage|sessionStorage|indexedDB",
    "Video / audio": r"<video|<audio|\.mp4|\.webm|youtube|vimeo",
    "Backend / auth / payments": r"supabase|firebase|auth|signIn|signUp|checkout|payment|stripe|database",
    "Incomplete markers": r"TODO|FIXME|coming soon|به زودی|در حال توسعه|نمونه آزمایشی",
}
files = list(src.rglob("*.tsx")) + list(src.rglob("*.ts")) + list(src.rglob("*.jsx")) + list(src.rglob("*.js"))
for title, pattern in patterns.items():
    print(f"\\n=== {title} ===")
    found = 0
    rx = re.compile(pattern, re.I)
    for p in files:
        lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
        for n, line in enumerate(lines, 1):
            if rx.search(line):
                print(f"{p.relative_to(root)}:{n}: {line.strip()[:220]}")
                found += 1
                if found >= 80:
                    print("... output capped ...")
                    break
        if found >= 80:
            break
    if not found:
        print("(none found)")
