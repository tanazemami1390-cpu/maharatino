from pathlib import Path

path = Path("app/src/App.tsx")
source = path.read_text(encoding="utf-8")

anchor = '          <article className="lesson-note">'
if source.count(anchor) != 1:
    raise SystemExit(f"Expected one lesson teaching-note anchor, found {source.count(anchor)}")

lesson_three = r'''          {lessonIndex === 2 && <section aria-label="ویدیوی آموزشی درس سوم" style={{ margin: "20px 0", padding: 16, borderRadius: 22, background: "linear-gradient(145deg,#f3f0ff,#eef8ff)", border: "1px solid #e3def7" }}>
            <span style={{ display: "inline-block", padding: "5px 11px", borderRadius: 20, background: "#e5ddff", color: "#5636a6", fontSize: 12, fontWeight: 700 }}>ویدیوی آموزشی فارسی • مهارتینو</span>
            <h2 style={{ margin: "10px 0 6px", color: "#292044", fontSize: 21 }}>ماشین‌ها چطور یاد می‌گیرند؟</h2>
            <p style={{ margin: "0 0 14px", color: "#5e5870", lineHeight: 1.9 }}>در این ویدیو با زبان ساده با ایدهٔ یادگیری ماشین و تفاوت آن با برنامه‌نویسی معمولی آشنا می‌شوی.</p>
            <div style={{ position: "relative", width: "100%", aspectRatio: "16 / 9", overflow: "hidden", borderRadius: 15, background: "#111827" }}>
              <iframe src="https://www.youtube.com/embed/4ELYbYoUvmU?rel=0" title="هوش مصنوعی به زبان ساده: ماشین‌ها چطور یاد می‌گیرند؟" style={{ position: "absolute", inset: 0, width: "100%", height: "100%", border: 0 }} allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowFullScreen loading="lazy" />
            </div>
            <div style={{ display: "flex", flexWrap: "wrap", alignItems: "center", justifyContent: "space-between", gap: 8, padding: "10px 2px 2px", color: "#51466f" }}>
              <small>ویدیوی فارسی از کانال Staiblocks</small>
              <a href="https://www.youtube.com/watch?v=4ELYbYoUvmU" target="_blank" rel="noopener noreferrer" style={{ color: "#5d48b5", textDecoration: "underline", fontSize: 13 }}>تماشای مستقیم در YouTube</a>
            </div>
            <div role="note" style={{ marginTop: 10, padding: "9px 12px", borderRadius: 12, background: "#fff8e8", color: "#76521c", fontSize: 12, lineHeight: 1.8 }}>اگر ویدیو در این صفحه پخش نشد، اتصال VPN را روشن کن یا از پیوند تماشای مستقیم استفاده کن.</div>
            <div style={{ marginTop: 18 }}>
              <h3 style={{ margin: "0 0 10px", color: "#30264c", fontSize: 16 }}>چرخهٔ سادهٔ یادگیری ماشین</h3>
              <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit,minmax(145px,1fr))", gap: 9 }}>
                <div style={{ padding: 12, borderRadius: 13, background: "#fff", border: "1px solid #e8e3f2" }}><strong style={{ color: "#624bb3" }}>۱. نمونه‌ها</strong><p style={{ margin: "5px 0 0", color: "#625d70", fontSize: 12, lineHeight: 1.8 }}>نمونه‌های متنوع و برچسب درست به مدل می‌دهیم.</p></div>
                <div style={{ padding: 12, borderRadius: 13, background: "#fff", border: "1px solid #e8e3f2" }}><strong style={{ color: "#397d79" }}>۲. پیدا کردن الگو</strong><p style={{ margin: "5px 0 0", color: "#625d70", fontSize: 12, lineHeight: 1.8 }}>مدل ویژگی‌های مشترک نمونه‌ها را بررسی می‌کند.</p></div>
                <div style={{ padding: 12, borderRadius: 13, background: "#fff", border: "1px solid #e8e3f2" }}><strong style={{ color: "#b16b3f" }}>۳. آزمایش</strong><p style={{ margin: "5px 0 0", color: "#625d70", fontSize: 12, lineHeight: 1.8 }}>یک نمونهٔ تازه می‌بیند و نتیجه را پیش‌بینی می‌کند.</p></div>
                <div style={{ padding: 12, borderRadius: 13, background: "#fff", border: "1px solid #e8e3f2" }}><strong style={{ color: "#a34f75" }}>۴. اصلاح</strong><p style={{ margin: "5px 0 0", color: "#625d70", fontSize: 12, lineHeight: 1.8 }}>نتیجه با پاسخ درست مقایسه می‌شود تا مدل بهتر شود.</p></div>
              </div>
              <p style={{ margin: "12px 0 0", color: "#51466f", fontSize: 13, lineHeight: 1.9 }}><strong>مثال:</strong> با نشان‌دادن عکس‌های برچسب‌خوردهٔ سیب و پرتقال، مدل کم‌کم الگوهایی مثل رنگ و شکل را یاد می‌گیرد؛ اما اگر عکس‌ها کم یا یک‌طرفه باشند، ممکن است در تشخیص عکس تازه اشتباه کند.</p>
            </div>
          </section>}
'''
source = source.replace(anchor, lesson_three + anchor, 1)
old = '{["آموزش اختصاصی", ...(lessonIndex === 1 ? ["۴ تصویر آموزشی"] : lessonIndex === 0 ? ["ویدیوی کوتاه"] : []), "تمرین عملی"].map((item, i) =>'
new = '{["آموزش اختصاصی", ...(lessonIndex === 1 ? ["۴ تصویر آموزشی"] : lessonIndex === 0 || lessonIndex === 2 ? ["ویدیوی آموزشی"] : []), "تمرین عملی"].map((item, i) =>'
if source.count(old) != 1:
    raise SystemExit(f"Expected one lesson sidebar list, found {source.count(old)}")
source = source.replace(old, new, 1)

path.write_text(source, encoding="utf-8")
print("Lesson three now includes a Persian machine-learning video and a four-step visual explanation.")
