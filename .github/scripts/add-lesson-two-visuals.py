from pathlib import Path
import re

path = Path("app/src/App.tsx")
source = path.read_text(encoding="utf-8")

pattern = r'\{lessonIndex === 1 && <section className="lesson-video"[\s\S]*?</section>\}'
gallery = r'''{lessonIndex === 1 && <section aria-label="تصاویر آموزشی درس دوم" style={{ margin: "20px 0", padding: 18, borderRadius: 22, background: "linear-gradient(145deg,#f5f2ff,#eef8ff)", border: "1px solid #e4defa" }}>
  <span style={{ display: "inline-block", padding: "5px 11px", borderRadius: 20, background: "#e5ddff", color: "#5636a6", fontSize: 12, fontWeight: 700 }}>یادگیری تصویری مهارتینو</span>
  <h2 style={{ margin: "10px 0 5px", color: "#292044", fontSize: 21 }}>هوش مصنوعی را در زندگی روزمره پیدا کن</h2>
  <p style={{ margin: "0 0 16px", color: "#5e5870", lineHeight: 1.9 }}>چهار تصویر ساده و کاربردی؛ هر تصویر را ببین و توضیحش را بخوان.</p>
  <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit,minmax(220px,1fr))", gap: 14 }}>
    <article style={{ background: "white", borderRadius: 17, padding: 12, border: "1px solid #e8e3f2" }}>
      <div style={{ borderRadius: 13, background: "linear-gradient(135deg,#d9e8ff,#eee2ff)", padding: 10 }}>
        <svg viewBox="0 0 260 140" role="img" aria-label="مغز و تراشه هوشمند" style={{ width: "100%", height: 125 }}>
          <circle cx="75" cy="68" r="42" fill="#fff" opacity=".8"/><path d="M75 35 C52 25 38 47 48 63 C30 77 48 101 66 93 C78 109 99 95 94 79 C110 63 96 41 82 44Z" fill="#8b72dc"/><path d="M72 45 V88 M54 60 L91 77 M56 82 L89 54" stroke="#fff" strokeWidth="4" strokeLinecap="round"/>
          <rect x="145" y="35" width="72" height="66" rx="13" fill="#fff" stroke="#5576c9" strokeWidth="4"/><text x="181" y="77" textAnchor="middle" fontSize="22" fontWeight="bold" fill="#5368b5">AI</text><path d="M132 68 H145 M181 20 V35 M181 101 V117 M217 48 H232 M217 89 H232" stroke="#5576c9" strokeWidth="4" strokeLinecap="round"/>
        </svg>
      </div>
      <h3 style={{ margin: "12px 0 5px", color: "#30264c", fontSize: 16 }}>۱. هوش مصنوعی چیست؟</h3>
      <p style={{ margin: 0, color: "#5f5a6e", lineHeight: 1.9, fontSize: 13 }}>فناوری‌ای است که به رایانه کمک می‌کند از داده‌ها الگو پیدا کند و کارهایی مثل تشخیص تصویر یا فهم پرسش را انجام دهد.</p>
    </article>
    <article style={{ background: "white", borderRadius: 17, padding: 12, border: "1px solid #e8e3f2" }}>
      <div style={{ borderRadius: 13, background: "linear-gradient(135deg,#d9f6ec,#dceeff)", padding: 10 }}>
        <svg viewBox="0 0 260 140" role="img" aria-label="نمونه‌های هوش مصنوعی در تلفن همراه" style={{ width: "100%", height: 125 }}>
          <rect x="91" y="6" width="78" height="128" rx="15" fill="#fff" stroke="#438d85" strokeWidth="5"/><rect x="101" y="23" width="58" height="91" rx="7" fill="#eaf8f5"/><circle cx="130" cy="48" r="13" fill="#69b7a5"/><path d="M112 83 Q130 63 148 83" fill="none" stroke="#69b7a5" strokeWidth="7" strokeLinecap="round"/>
          <circle cx="34" cy="43" r="20" fill="#fff"/><path d="M24 43 H44 M34 33 V53" stroke="#4c9d8c" strokeWidth="4" strokeLinecap="round"/><circle cx="226" cy="43" r="20" fill="#fff"/><path d="M216 43 Q226 28 236 43 Q226 58 216 43Z" fill="#e7a34e"/><circle cx="37" cy="111" r="18" fill="#fff"/><rect x="28" y="104" width="18" height="14" rx="3" fill="#8b78d5"/><circle cx="224" cy="111" r="18" fill="#fff"/><path d="M215 111 L224 101 L233 111 L224 121Z" fill="#e27f8c"/>
        </svg>
      </div>
      <h3 style={{ margin: "12px 0 5px", color: "#30264c", fontSize: 16 }}>۲. در زندگی روزمره کجاست؟</h3>
      <p style={{ margin: 0, color: "#5f5a6e", lineHeight: 1.9, fontSize: 13 }}>پیشنهاد فیلم و موسیقی، ترجمه، نقشه‌های هوشمند و مرتب‌کردن عکس‌ها می‌توانند از هوش مصنوعی کمک بگیرند.</p>
    </article>
    <article style={{ background: "white", borderRadius: 17, padding: 12, border: "1px solid #e8e3f2" }}>
      <div style={{ borderRadius: 13, background: "linear-gradient(135deg,#fff0d9,#ffe2e8)", padding: 10 }}>
        <svg viewBox="0 0 260 140" role="img" aria-label="سپر محافظ و استفاده امن" style={{ width: "100%", height: 125 }}>
          <path d="M130 8 L199 33 V73 Q194 113 130 135 Q66 113 61 73 V33Z" fill="#fff" stroke="#e49a68" strokeWidth="5"/><path d="M130 24 L183 43 V73 Q178 101 130 119 Q82 101 77 73 V43Z" fill="#f9d5a9"/><path d="M101 72 L121 91 L162 50" fill="none" stroke="#bd704e" strokeWidth="10" strokeLinecap="round" strokeLinejoin="round"/><circle cx="39" cy="39" r="9" fill="#e49a68"/><circle cx="220" cy="103" r="7" fill="#e49a68"/>
        </svg>
      </div>
      <h3 style={{ margin: "12px 0 5px", color: "#30264c", fontSize: 16 }}>۳. هوشمندانه و امن استفاده کن</h3>
      <p style={{ margin: 0, color: "#5f5a6e", lineHeight: 1.9, fontSize: 13 }}>رمز عبور، نشانی خانه و اطلاعات خصوصی را وارد ابزارهای ناشناس نکن؛ پاسخ‌های مهم را هم از منبع معتبر بررسی کن.</p>
    </article>
    <article style={{ background: "white", borderRadius: 17, padding: 12, border: "1px solid #e8e3f2" }}>
      <div style={{ borderRadius: 13, background: "linear-gradient(135deg,#e8e0ff,#dff3ff)", padding: 10 }}>
        <svg viewBox="0 0 260 140" role="img" aria-label="گفت‌وگو با دستیار هوش مصنوعی" style={{ width: "100%", height: 125 }}>
          <path d="M25 25 Q25 13 39 13 H132 Q146 13 146 27 V70 Q146 84 132 84 H74 L48 106 V84 H39 Q25 84 25 70Z" fill="#fff" stroke="#8a75ce" strokeWidth="4"/><circle cx="58" cy="49" r="5" fill="#8a75ce"/><circle cx="86" cy="49" r="5" fill="#8a75ce"/><circle cx="114" cy="49" r="5" fill="#8a75ce"/><path d="M118 84 Q118 73 131 73 H215 Q229 73 229 87 V114 Q229 128 215 128 H184 L164 140 V128 H131 Q118 128 118 114Z" fill="#d5f2e9" stroke="#5aa58c" strokeWidth="4"/><path d="M145 97 H202 M145 109 H188" stroke="#5aa58c" strokeWidth="4" strokeLinecap="round"/>
        </svg>
      </div>
      <h3 style={{ margin: "12px 0 5px", color: "#30264c", fontSize: 16 }}>۴. سؤال خوب بپرس</h3>
      <p style={{ margin: 0, color: "#5f5a6e", lineHeight: 1.9, fontSize: 13 }}>موضوع، هدف و شکل پاسخ را روشن بنویس؛ مثلاً بخواه یک مفهوم را ساده و با دو مثال توضیح دهد.</p>
    </article>
  </div>
  <div style={{ marginTop: 14, padding: "12px 14px", borderRadius: 13, background: "#fff", color: "#51466f", lineHeight: 1.9, fontSize: 13 }}><strong>یادت بماند:</strong> هوش مصنوعی یک ابزار کمکی است؛ فکر کردن، تصمیم نهایی و بررسی پاسخ‌ها همچنان با توست.</div>
</section>}'''
updated, count = re.subn(pattern, lambda _: gallery, source, count=1)
if count != 1:
    raise SystemExit(f"Expected one lesson-two video block, found {count}")
source = updated
old = '{["آموزش اختصاصی", ...(lessonIndex === 0 ? ["ویدیوی کوتاه"] : []), "تمرین عملی"].map((item, i) =>'
new = '{["آموزش اختصاصی", ...(lessonIndex === 1 ? ["۴ تصویر آموزشی"] : lessonIndex === 0 ? ["ویدیوی کوتاه"] : []), "تمرین عملی"].map((item, i) =>'
if source.count(old) != 1:
    raise SystemExit(f"Expected one lesson sidebar item list, found {source.count(old)}")
source = source.replace(old, new, 1)
path.write_text(source, encoding="utf-8")
print("Lesson two now uses four Persian educational illustrations instead of the English video.")
