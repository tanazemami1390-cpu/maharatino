from pathlib import Path

path = Path("app/src/App.tsx")
source = path.read_text(encoding="utf-8")

def replace_once(old, new, label):
    global source
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one match, found {count}")
    source = source.replace(old, new, 1)

replace_once(
    'import { FormEvent, ReactNode, useMemo, useState } from "react";',
    'import { FormEvent, ReactNode, useEffect, useMemo, useState } from "react";',
    "Import useEffect",
)

replace_once(
    '  const [parentApproved, setParentApproved] = useState(false);\n  const submit = (event: FormEvent) => {\n    event.preventDefault();\n    onEnter();\n  };',
    '  const [parentApproved, setParentApproved] = useState(false);\n  const [authError, setAuthError] = useState("");\n  const submit = (event: FormEvent<HTMLFormElement>) => {\n    event.preventDefault();\n    const formData = new FormData(event.currentTarget);\n    const normalizeDigits = (value: string) => value.replace(/[۰-۹]/g, (digit) => String("۰۱۲۳۴۵۶۷۸۹".indexOf(digit))).replace(/[٠-٩]/g, (digit) => String("٠١٢٣٤٥٦٧٨٩".indexOf(digit)));\n    let phone = normalizeDigits(String(formData.get("phone") || "")).replace(/[\\s()-]/g, "");\n    const password = normalizeDigits(String(formData.get("password") || "")).trim();\n    if (phone.startsWith("+98")) phone = "0" + phone.slice(3);\n    else if (phone.startsWith("0098")) phone = "0" + phone.slice(4);\n    if (!/^09[0-9]{9}$/.test(phone)) { setAuthError("شماره موبایل معتبر نیست؛ شماره باید ۱۱ رقم و با ۰۹ شروع شود."); return; }\n    if (!/^[0-9]{6,}$/.test(password)) { setAuthError("رمز عبور باید فقط شامل عدد و حداقل ۶ رقم باشد."); return; }\n    setAuthError("");\n    onEnter();\n  };',
    "Validate mobile number and six-digit numeric password",
)

replace_once(
    '<input required inputMode="numeric" placeholder="۰۹۱۲ ۱۲۳ ۴۵۶۷" />',
    '<input required name="phone" type="tel" inputMode="tel" autoComplete="tel" maxLength={16} placeholder="۰۹۱۲ ۱۲۳ ۴۵۶۷" />',
    "Name and configure mobile input",
)
replace_once(
    '<input required type="password" placeholder="حداقل ۶ کاراکتر" />',
    '<input required name="password" type="password" inputMode="numeric" autoComplete={signup ? "new-password" : "current-password"} placeholder="حداقل ۶ رقم" />',
    "Name and configure password input",
)
replace_once(
    '          <Button type="submit" icon="arrow" className="full">{signup ? "ساخت حساب و شروع" : "ورود به مهارتینو"}</Button>',
    '          {authError && <p className="auth-error" role="alert">{authError}</p>}\n          <Button type="submit" icon="arrow" className="full">{signup ? "ساخت حساب آزمایشی" : "ورود"}</Button>',
    "Show validation errors and clarify demo action",
)
replace_once(
    '          <button type="button" className="demo-link" onClick={onEnter}>ورود سریع به نسخه نمایشی</button>',
    '',
    "Remove validation bypass",
)

replace_once(
    '<p>{signup ? "فقط چند قدم تا شروع یادگیری فاصله داری." : "وارد شو و مسیر یادگیریت رو ادامه بده."}</p>',
    '<p>{signup ? "فقط چند قدم تا شروع مسیر آزمایشی یادگیری فاصله داری." : "برای مشاهده امکانات، وارد نسخه آزمایشی مهارتینو شو."}</p><small className="demo-mode-note">این نسخه برای ارائه و آزمایش است؛ ثبت‌نام و ورود واقعی هنوز به سامانه حساب کاربری متصل نیست.</small>',
    "Auth demo disclosure",
)
replace_once(
    'function Lesson({ go }: { go: (page: Page) => void }) {\n  const [completed, setCompleted] = useState(false);\n  const [answer, setAnswer] = useState("");',
    'function Lesson({ go }: { go: (page: Page) => void }) {\n  const [completed, setCompleted] = useState(() => localStorage.getItem("maharatino_lesson_3_done") === "true");\n  const [answer, setAnswer] = useState("");\n  const [feedback, setFeedback] = useState("");\n  const submitPractice = () => {\n    if (!answer.trim()) { setFeedback("اول پاسخ تمرینت را بنویس."); return; }\n    localStorage.setItem("maharatino_practice_answer", answer.trim());\n    setFeedback("پاسخت در همین مرورگر ذخیره شد. برای دریافت بازخورد هوشمند، از بخش همیار مهارتینو استفاده کن.");\n  };',
    "Lesson local progress and practice",
)
replace_once(
    '          <div className="video-frame">\n            <div className="video-pattern"></div>\n            <button className="play-button" aria-label="پخش ویدیو"><Icon name="play" size={28} /></button>\n            <span>۰۶:۴۰ / ۱۸:۰۰</span>\n          </div>',
    '          <article className="lesson-note">\n            <div className="note-icon"><Icon name="book" /></div>\n            <div><strong>محتوای آموزشی این درس</strong><p>برای اینکه هوش مصنوعی پاسخ دقیق‌تری بدهد، درخواستت را با چهار بخش بنویس: نقش، هدف، جزئیات و شکل خروجی.</p><p><b>مثال:</b> «تو یک مربی برنامه‌نویسی هستی. مفهوم متغیر را برای یک نوجوان مبتدی با یک مثال ساده توضیح بده و در پایان یک تمرین کوتاه بده.»</p></div>\n          </article>',
    "Replace fake video player with real lesson content",
)
replace_once(
    '<div className="practice-footer"><small>{answer.length} / ۳۰۰ کاراکتر</small><Button variant="secondary" onClick={() => setAnswer("تو یک مشاور درسی هستی. برای امتحان علوم من یک برنامه ۵ روزه و روزی ۴۵ دقیقه‌ای به شکل جدول بساز.")}>دیدن نمونه</Button></div>',
    '<div className="practice-footer"><small>{answer.length} / ۳۰۰ کاراکتر</small><Button variant="secondary" onClick={() => setAnswer("تو یک مشاور درسی هستی. برای امتحان علوم من یک برنامه ۵ روزه و روزی ۴۵ دقیقه‌ای به شکل جدول بساز.")}>دیدن نمونه</Button><Button onClick={submitPractice}>ثبت پاسخ تمرین</Button></div>{feedback && <p className="practice-feedback">{feedback}</p>}',
    "Practice submit",
)
replace_once(
    'onClick={() => { setCompleted(true); setTimeout(() => go("course"), 700); }}',
    'onClick={() => { localStorage.setItem("maharatino_lesson_3_done", "true"); setCompleted(true); setTimeout(() => go("course"), 700); }}',
    "Persist lesson completion",
)

replace_once(
    '<div className="pricing-note"><Icon name="lock" size={17} /><span>پرداخت امن • ۷ روز ضمانت بازگشت وجه • پشتیبانی خانواده‌ها</span></div>',
    '<div className="pricing-note"><Icon name="check" size={17} /><span>قیمت‌ها و بسته‌ها در نسخه نمایشی هستند؛ درگاه پرداخت واقعی هنوز متصل نشده است.</span></div>',
    "Pricing disclosure",
)
replace_once(
    '<Button className="full" icon="lock" onClick={complete}>پرداخت امن و شروع یادگیری</Button>',
    '<Button className="full" icon="check" onClick={complete}>فعال‌سازی آزمایشی پکیج</Button><small className="demo-mode-note">این عملیات فقط دسترسی نمایشی را در همین مرورگر فعال می‌کند و هیچ مبلغی دریافت نمی‌شود.</small>',
    "Checkout demo action",
)
replace_once(
    '<Button variant="dark">ویرایش پروفایل</Button>',
    '<span className="demo-mode-note">پروفایل نمونه • ویرایش حساب در نسخه بعدی فعال می‌شود</span>',
    "Remove inert profile button",
)

replace_once(
    '  const [plan, setPlan] = useState<Plan>("bronze");',
    '  const [plan, setPlan] = useState<Plan>(() => { const saved = localStorage.getItem("maharatino_plan"); return saved === "silver" || saved === "gold" ? saved : "bronze"; });',
    "Load plan from local storage",
)
replace_once(
    '  const [notice, setNotice] = useState("");\n\n  const content = useMemo(() => {',
    '  const [notice, setNotice] = useState("");\n\n  useEffect(() => { localStorage.setItem("maharatino_plan", plan); }, [plan]);\n\n  const content = useMemo(() => {',
    "Persist selected plan",
)


replace_once(
    '    if (page === "chat") return plan === "bronze" ? <LockedFeature type="chat" go={go} /> : <Chat />;\n    if (page === "mentoring") return plan !== "gold" ? <LockedFeature type="mentoring" go={go} /> : <Mentoring />;',
    '    if (page === "chat") return <Chat />;\n    if (page === "mentoring") return <Mentoring />;',
    "Unlock all sections for teacher demo",
)
replace_once(
    '    <Shell page={page} setPage={setPage} plan={plan} onLogout={() => setPage("auth")}>\n      {content}',
    '    <Shell page={page} setPage={setPage} plan={plan} onLogout={() => setPage("auth")}>\n      <div className="demo-mode-note">نسخه آزمایشی مهارتینو؛ همه بخش‌ها برای ارزیابی در دسترس هستند.</div>\n      {content}',
    "Show demo mode banner",
)
replace_once(
    '<PageHeader eyebrow="منتورینگ شخصی" title="برای قدم بعدی، تنها نیستی" text="با منتور مورد علاقه‌ات جلسه رزرو کن و بازخورد بگیر." />',
    '<PageHeader eyebrow="منتورینگ آزمایشی" title="برای قدم بعدی، تنها نیستی" text="در این نسخه نمایشی می‌توانی مسیر انتخاب منتور و زمان جلسه را بررسی کنی؛ رزرو واقعی هنوز متصل نیست." />',
    "Mentoring demo disclosure",
)
replace_once(
    'تأیید رزرو جلسه',
    'ثبت رزرو آزمایشی',
    "Mentoring demo button",
)

# Ensure any remaining quick-demo entry label is shown simply as "ورود".
source = source.replace("ورود سریع به نسخه آزمایشی", "ورود")
source = source.replace("ورود سریع به نسخه آزمایشی مهارتینو", "ورود")



# Temporary diagnostics: identify the actual sidebar lock implementation.
print("=== NAVIGATION LOCK DIAGNOSTICS ===")
for line_no, line in enumerate(source.splitlines(), 1):
    low = line.lower()
    if any(term in low for term in ("mentoring", "lockedfeature", "islocked", "locked", "قفل", "plan !==", "plan ===")):
        print(f"NAVDIAG {line_no}: {line[:500]}")
print("=== END NAVIGATION LOCK DIAGNOSTICS ===")

path.write_text(source, encoding="utf-8")
print("Maharatino MVP behavior patch applied.")
