from pathlib import Path

path = Path("app/src/App.tsx")
source = path.read_text(encoding="utf-8")
old = '          {lessonIndex === 0 && <section className="lesson-video" style={{ margin: "20px 0", borderRadius: 16, overflow: "hidden", background: "#111827" }}>\n            <div style={{ padding: "12px 16px", color: "white", fontWeight: 700 }}>ویدیوی کوتاه: هوش مصنوعی برای نوجوانان</div>'
new = '          {lessonIndex === 0 && <section className="lesson-video" style={{ margin: "20px 0", borderRadius: 16, overflow: "hidden", background: "#111827" }}>\n            <div role="note" style={{ margin: "12px 12px 0", padding: "11px 14px", borderRadius: 12, background: "#fff7df", border: "1px solid #f0d58a", color: "#704d08", lineHeight: 1.9, fontSize: 13 }}>عرشیا جان، برای تماشای راحت این ویدیو، لطفاً قبل از پخش، فیلترشکن یا VPN خودت رو روشن کن.</div>\n            <div style={{ padding: "12px 16px", color: "white", fontWeight: 700 }}>ویدیوی کوتاه: هوش مصنوعی برای نوجوانان</div>'
if source.count(old) != 1:
    raise SystemExit(f"Video notice insertion expected one match, found {source.count(old)}")
path.write_text(source.replace(old, new, 1), encoding="utf-8")
print("Added a visible VPN reminder above the first lesson video.")
