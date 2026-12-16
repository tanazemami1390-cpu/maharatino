from pathlib import Path

path = Path("app/src/App.tsx")
source = path.read_text(encoding="utf-8")
old = '          {lessonIndex === 0 && <section className="lesson-video" style={{ margin: "20px 0", borderRadius: 16, overflow: "hidden", background: "#111827" }}>\n            <div style={{ padding: "12px 16px", color: "white", fontWeight: 700 }}>ویدیوی کوتاه: هوش مصنوعی برای نوجوانان</div>'
new = '          {lessonIndex === 0 && <section className="lesson-video" style={{ margin: "20px 0", borderRadius: 16, overflow: "hidden", background: "#111827" }}>\n            <div role="note" style={{ margin: "12px 12px 0", padding: "11px 14px", borderRadius: 12, background: "#fff7df", border: "1px solid #f0d58a", color: "#704d08", lineHeight: 1.9, fontSize: 13 }}>عرشیا جان، برای تماشای راحت این ویدیو، لطفاً قبل از پخش، فیلترشکن یا VPN خودت رو روشن کن.</div>\n            <div style={{ padding: "12px 16px", color: "white", fontWeight: 700 }}>ویدیوی کوتاه: هوش مصنوعی برای نوجوانان</div>'
if source.count(old) != 1:
    raise SystemExit(f"Video notice insertion expected one match, found {source.count(old)}")
path.write_text(source.replace(old, new, 1), encoding="utf-8")
print("Added a visible VPN reminder above the first lesson video.")


# Add a separate, topic-matched four-minute video to lesson two.
source = path.read_text(encoding="utf-8")
anchor = '          </section>}\n          <article className="lesson-note">'
replacement = '''          </section>}
          {lessonIndex === 1 && <section className="lesson-video" style={{ margin: "20px 0", borderRadius: 16, overflow: "hidden", background: "#111827" }}>
            <div role="note" style={{ margin: "12px 12px 0", padding: "11px 14px", borderRadius: 12, background: "#fff7df", border: "1px solid #f0d58a", color: "#704d08", lineHeight: 1.9, fontSize: 13 }}>عرشیا جان، برای تماشای راحت این ویدیو، لطفاً قبل از پخش، فیلترشکن یا VPN خودت رو روشن کن.</div>
            <div style={{ padding: "12px 16px", color: "white", fontWeight: 700 }}>ویدیوی درس دوم: هوش مصنوعی در زندگی روزمره • ۴ دقیقه</div>
            <div style={{ position: "relative", width: "100%", aspectRatio: "16 / 9" }}><iframe src="https://www.youtube.com/embed/bfZWazZF0xM?start=0&end=240&rel=0" title="هوش مصنوعی در زندگی روزمره - BBC Persian" style={{ position: "absolute", inset: 0, width: "100%", height: "100%", border: 0 }} allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowFullScreen loading="lazy" /></div>
            <div style={{ display: "flex", flexWrap: "wrap", alignItems: "center", justifyContent: "space-between", gap: 8, padding: "8px 14px", color: "#e5e7eb" }}><small>منبع: BBC Persian • پخش چهار دقیقه نخست ویدیو</small><a href="https://www.youtube.com/watch?v=bfZWazZF0xM&t=0s" target="_blank" rel="noopener noreferrer" style={{ color: "#93c5fd", textDecoration: "underline" }}>اگر ویدیو پخش نشد، تماشای مستقیم در YouTube</a></div>
          </section>}
          <article className="lesson-note">'''
if source.count(anchor) != 1:
    raise SystemExit(f"Second lesson video insertion expected one anchor, found {source.count(anchor)}")
path.write_text(source.replace(anchor, replacement, 1), encoding="utf-8")
print("Added a four-minute BBC Persian daily-AI video and VPN reminder to lesson two.")
