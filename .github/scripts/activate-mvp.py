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



replace_once(
    '              {(item.id === "chat" && plan === "bronze") || (item.id === "mentoring" && plan !== "gold") ? <Icon name="lock" size={14} /> : null}',
    '',
    "Remove plan-lock icon from demo navigation",
)

# Add a persistent, user-visible mentoring reminder after a time is selected.
import re
mentoring_pattern = r'function Mentoring\(\) \{[\s\S]*?\n\}\n\nfunction Pricing'
mentoring_replacement = r'''function Mentoring() {
  const mentors = [["سارا جلیلی", "طراحی محصول و وب", "س"], ["امیرحسین رضایی", "برنامه‌نویسی و هوش مصنوعی", "ا"], ["نگار کیانی", "گرافیک و تولید محتوا", "ن"]];
  const times = ["۱۰:۰۰", "۱۲:۰۰", "۱۵:۳۰", "۱۸:۰۰"];
  const [selected, setSelected] = useState<number | null>(null);
  const [selectedTime, setSelectedTime] = useState("");
  const [selectedDate, setSelectedDate] = useState(() => new Date().toISOString().slice(0, 10));
  const [reservation, setReservation] = useState<any>(() => {
    try { return JSON.parse(localStorage.getItem("maharatino_mentoring_reminder") || "null"); } catch { return null; }
  });
  const [reminderOpen, setReminderOpen] = useState(false);
  const [confirmation, setConfirmation] = useState("");
  const saveReservation = () => {
    if (selected === null || !selectedTime || !selectedDate) return;
    const booking = { mentor: mentors[selected][0], date: selectedDate, time: selectedTime, student: "عرشیا", createdAt: new Date().toISOString() };
    localStorage.setItem("maharatino_mentoring_reminder", JSON.stringify(booking));
    setReservation(booking);
    setSelected(null);
    setSelectedTime("");
    setConfirmation("زمان انتخابی در این مرورگر ذخیره شد و یادآوری آن فعال است.");
    window.setTimeout(() => setConfirmation(""), 6000);
  };
  const formattedDate = reservation ? new Intl.DateTimeFormat("fa-IR", { dateStyle: "full" }).format(new Date(reservation.date + "T12:00:00")) : "";
  return (
    <>
      <PageHeader eyebrow="منتورینگ شخصی" title="برای قدم بعدی، تنها نیستی" text="منتور مورد علاقه‌ات را انتخاب کن و زمان جلسه را مشخص کن." />
      {confirmation && <div role="status" style={{ position: "relative", margin: "0 0 18px", padding: "16px 52px 16px 18px", borderRadius: 16, background: "#e9f8ef", color: "#17633b", border: "1px solid #b9e8ca" }}><span style={{ position: "absolute", right: 18, top: 16 }}>✓</span><strong>{confirmation}</strong><p style={{ margin: "6px 0 0", fontSize: 13 }}>عرشیا جان، جزئیات زمان انتخابی در زنگوله یادآوری ذخیره شد.</p></div>}
      <div className="mentoring-summary">
        <div><div className="hours-ring"><strong>۱۴</strong><span>ساعت</span></div><div><span className="eyebrow light">اعتبار این ماه</span><h2>۱۴ ساعت باقی مانده</h2><p>زمان جلسه پس از هماهنگی نهایی تأیید می‌شود.</p></div></div>
        <div className="next-session"><span>یادآوری جلسه</span><strong>{reservation ? formattedDate + " • " + reservation.time : "هنوز زمانی انتخاب نکرده‌ای"}</strong><small>{reservation ? "با " + reservation.mentor : "پس از انتخاب منتور و زمان، یادآوری اینجا نمایش داده می‌شود."}</small></div>
      </div>
      <section className="section-block">
        <div className="section-title"><div><span className="eyebrow">منتورهای پیشنهادی</span><h2>همراهت را انتخاب کن</h2></div></div>
        <div className="mentor-grid">
          {mentors.map((mentor, i) => (
            <article className="mentor-card" key={mentor[0]}><span className={"mentor-avatar large tone-" + i}>{mentor[2]}</span><div><h3>{mentor[0]}</h3><p>{mentor[1]}</p><span className="rating"><Icon name="star" size={15} /> ۴.۹ • {32 + i * 8} جلسه</span></div><Button variant="secondary" onClick={() => { setSelected(i); setSelectedTime(""); }}>انتخاب زمان</Button></article>
          ))}
        </div>
      </section>
      <button type="button" aria-label="یادآوری جلسه منتورینگ" onClick={() => setReminderOpen(!reminderOpen)} style={{ position: "fixed", right: 22, bottom: 24, zIndex: 50, width: 58, height: 58, borderRadius: "50%", border: "none", background: "#6847d9", color: "white", boxShadow: "0 8px 26px #39208055", cursor: "pointer", fontSize: 24 }}>
        🔔{reservation && <span style={{ position: "absolute", top: 2, left: 2, width: 12, height: 12, borderRadius: "50%", background: "#20b66b", border: "2px solid white" }} />}
      </button>
      {reminderOpen && <aside role="dialog" aria-label="جزئیات یادآوری" style={{ position: "fixed", right: 22, bottom: 92, zIndex: 51, width: "min(340px, calc(100vw - 44px))", padding: 18, borderRadius: 18, background: "white", color: "#25213a", boxShadow: "0 12px 40px #1e163333", border: "1px solid #e8e4f2" }}>
        <strong>یادآوری منتورینگ</strong>
        {reservation ? <><p>عرشیا جان، زمان انتخابی شما با <b>{reservation.mentor}</b></p><p>{formattedDate}</p><p>ساعت {reservation.time}</p><small>این یادآوری در همین مرورگر ذخیره شده است؛ هنوز رزرو به سامانه منتورها ارسال نمی‌شود.</small></> : <p>هنوز زمانی برای یادآوری ثبت نشده است. ابتدا یک منتور و زمان را انتخاب کن.</p>}
        {reservation && <button type="button" onClick={() => { localStorage.removeItem("maharatino_mentoring_reminder"); setReservation(null); }} style={{ display: "block", marginTop: 12, border: 0, background: "transparent", color: "#a33", cursor: "pointer" }}>حذف یادآوری</button>}
      </aside>}
      {selected !== null && <div className="modal-backdrop"><div className="booking-modal"><button className="modal-close" onClick={() => setSelected(null)}><Icon name="close" /></button><span className="eyebrow">انتخاب زمان جلسه</span><h2>جلسه با {mentors[selected][0]}</h2><p>مدت جلسه: ۴۵ دقیقه</p><label style={{ display: "block", margin: "14px 0 8px" }}>تاریخ جلسه</label><input aria-label="تاریخ جلسه" type="date" min={new Date().toISOString().slice(0, 10)} value={selectedDate} onChange={(event) => setSelectedDate(event.target.value)} style={{ width: "100%", padding: 12, border: "1px solid #ddd7eb", borderRadius: 10, marginBottom: 14 }} /><div className="time-grid">{times.map((time) => <button type="button" key={time} className={selectedTime === time ? "active" : ""} aria-pressed={selectedTime === time} onClick={() => setSelectedTime(time)}>{time}</button>)}</div><Button className="full" disabled={!selectedDate || !selectedTime} onClick={saveReservation}>ثبت زمان و ایجاد یادآوری</Button></div></div>}
    </>
  );
}

function Pricing'''
if len(re.findall(mentoring_pattern, source)) != 1:
    raise SystemExit('Mentoring component match was not unique; no changes made')
source, count = re.subn(mentoring_pattern, mentoring_replacement, source, count=1)
if count != 1:
    raise SystemExit('Mentoring reminder patch failed')

replace_once(
    'function Lesson({ go }: { go: (page: Page) => void }) {',
    'function Lesson({ go, lessonIndex, setLessonIndex }: { go: (page: Page) => void; lessonIndex: number; setLessonIndex: (index: number) => void }) {',
    "Pass lesson navigation state into lesson page",
)
replace_once(
    '        <span>درس ۳ از ۱۲</span>',
    '        <span>درس {lessonIndex + 1} از ۱۲</span>',
    "Show current lesson number",
)
replace_once(
    '<div className="lesson-heading"><span className="eyebrow">بخش اول • آشنایی با هوش مصنوعی</span><h1>چطور سؤال درست بپرسیم؟</h1><p>در این درس یاد می‌گیری یک درخواست شفاف بنویسی تا پاسخ دقیق‌تری بگیری.</p></div>',
    '<div className="lesson-heading"><span className="eyebrow">بخش اول • آشنایی با هوش مصنوعی</span><h1>{lessonIndex === 1 ? "هوش مصنوعی دور و بر ما" : lessonIndex === 0 ? "هوش مصنوعی واقعاً چیست؟" : "چطور سؤال درست بپرسیم؟"}</h1><p>{lessonIndex === 1 ? "در این درس نمونه‌های هوش مصنوعی در زندگی روزمره، مدرسه و ابزارهای دیجیتال را می‌شناسی." : lessonIndex === 0 ? "در این درس با مفهوم هوش مصنوعی و توانایی‌های اصلی آن آشنا می‌شوی." : "در این درس یاد می‌گیری یک درخواست شفاف بنویسی تا پاسخ دقیق‌تری بگیری."}</p></div>',
    "Display the selected lesson title and description",
)
replace_once(
    '<article className="lesson-note">\n            <div className="note-icon"><Icon name="spark" /></div>\n            <div><strong>فرمول طلایی یک پرامپت خوب</strong><p><b>نقش + هدف + جزئیات + شکل خروجی</b>؛ هرچه درخواستت روشن‌تر باشد، پاسخ کاربردی‌تر می‌شود.</p></div>\n          </article>',
    '<article className="lesson-note">\n            <div className="note-icon"><Icon name="spark" /></div>\n            <div><strong>{lessonIndex === 1 ? "هوش مصنوعی را کجا می‌بینیم؟" : lessonIndex === 0 ? "هوش مصنوعی چه کاری انجام می‌دهد؟" : "فرمول طلایی یک پرامپت خوب"}</strong><p>{lessonIndex === 1 ? "پیشنهاد فیلم، دستیارهای صوتی، ترجمه خودکار و ابزارهای آموزشی از نمونه‌های هوش مصنوعی در زندگی روزمره هستند." : lessonIndex === 0 ? "هوش مصنوعی به رایانه کمک می‌کند از داده‌ها الگو پیدا کند و کارهایی مانند تشخیص تصویر یا پاسخ به پرسش‌ها را انجام دهد." : <><b>نقش + هدف + جزئیات + شکل خروجی</b>؛ هرچه درخواستت روشن‌تر باشد، پاسخ کاربردی‌تر می‌شود.</>}</p></div>\n          </article>',
    "Show lesson-specific learning content",
)
replace_once(
    '<Button variant="secondary">درس قبلی</Button>',
    '<Button variant="secondary" disabled={lessonIndex === 0} onClick={() => { setLessonIndex(Math.max(0, lessonIndex - 1)); setCompleted(false); setAnswer(""); }}>درس قبلی</Button>',
    "Make previous lesson navigation functional",
)
replace_once(
    '  const [selectedPlan, setSelectedPlan] = useState<Plan>("silver");',
    '  const [selectedPlan, setSelectedPlan] = useState<Plan>("silver");\n  const [lessonIndex, setLessonIndex] = useState(2);',
    "Track the selected lesson",
)
replace_once(
    '    if (page === "lesson") return <Lesson go={go} />;',
    '    if (page === "lesson") return <Lesson go={go} lessonIndex={lessonIndex} setLessonIndex={setLessonIndex} />;',
    "Connect selected lesson state to lesson page",
)
replace_once(
    '  }, [page, plan, selectedPlan]);',
    '  }, [page, plan, selectedPlan, lessonIndex]);',
    "Refresh lesson page when lesson selection changes",
)



# Rebuild course navigation and lesson pages from one consistent 12-lesson catalog.
course_replacement = r'''function CourseDetail({ go, setLessonIndex }: { go: (page: Page) => void; setLessonIndex: (index: number) => void }) {
  const lessons = [
    ["هوش مصنوعی واقعاً چیست؟", "۱۲ دقیقه", true],
    ["هوش مصنوعی دور و بر ما", "۱۵ دقیقه", true],
    ["هوش مصنوعی چگونه یاد می‌گیرد؟", "۱۸ دقیقه", false],
    ["داده چیست و چرا مهم است؟", "۱۶ دقیقه", false],
    ["هوش مصنوعی چه کارهایی می‌تواند انجام دهد؟", "۱۴ دقیقه", false],
    ["محدودیت‌ها و خطاهای هوش مصنوعی", "۱۷ دقیقه", false],
    ["چطور سؤال دقیق بپرسیم؟", "۱۸ دقیقه", false],
    ["ساخت یک پرامپت مرحله‌به‌مرحله", "۲۰ دقیقه", false],
    ["استفاده امن و مسئولانه از هوش مصنوعی", "۱۵ دقیقه", false],
    ["ساخت تصویر با هوش مصنوعی", "۲۲ دقیقه", false],
    ["ساخت یک برنامه مطالعه هوشمند", "۲۲ دقیقه", false],
    ["پروژه پایانی: دستیار شخصی من", "۳۵ دقیقه", false],
  ];
  return (
    <>
      <button className="back-link" onClick={() => go("courses")}><Icon name="arrow" size={17} /> بازگشت به دوره‌ها</button>
      <section className="course-hero">
        <div className="course-hero-copy">
          <div className="chips"><span>هوش مصنوعی</span><span>سطح مبتدی</span></div>
          <h1>هوش مصنوعی برای<br />زندگی روزمره</h1>
          <p>با زبان ساده یاد بگیر هوش مصنوعی چطور کار می‌کند و از آن برای درس، خلاقیت و کارهای روزانه کمک بگیر.</p>
          <div className="hero-meta"><span><Icon name="book" /> ۱۲ درس کوتاه</span><span><Icon name="clock" /> ۴ ساعت</span><span><Icon name="star" /> امتیاز ۴.۹</span></div>
          <Button icon="play" onClick={() => { setLessonIndex(2); go("lesson"); }}>ادامه یادگیری</Button>
        </div>
        <div className="hero-visual"><div className="ai-core"><Icon name="bot" size={58} /></div><span className="float-tag tag-one">پرامپت</span><span className="float-tag tag-two">ایده‌پردازی</span><span className="float-tag tag-three">پروژه</span></div>
      </section>
      <section className="course-detail-grid">
        <div>
          <div className="section-title compact"><div><span className="eyebrow">سرفصل دوره</span><h2>قدم‌به‌قدم تا اولین پروژه</h2></div><span>۱۲ درس</span></div>
          <div className="lesson-list">
            {lessons.map((lesson, index) => (
              <button key={lesson[0]} onClick={() => { setLessonIndex(index); go("lesson"); }} className={index === 2 ? "current" : ""}>
                <span className={"lesson-index " + (lesson[2] ? "done" : "")}>{lesson[2] ? <Icon name="check" size={17} /> : index + 1}</span>
                <span className="lesson-name"><strong>{lesson[0]}</strong><small>{index === 11 ? "پروژه عملی" : index === 0 ? "ویدیوی کوتاه + آموزش + تمرین" : "آموزش + تمرین کوتاه"}</small></span>
                <span className="lesson-time">{lesson[1]}</span>
                <Icon name={index === 2 ? "play" : "chevron"} size={18} />
              </button>
            ))}
          </div>
        </div>
        <aside className="instructor-card">
          <span className="eyebrow">مربی دوره</span>
          <div className="mentor-row"><span className="mentor-avatar">ن</span><div><strong>نیلوفر کرمی</strong><small>متخصص محصول و هوش مصنوعی</small></div></div>
          <p>«قرار نیست فقط تماشا کنی؛ در هر درس چیزی می‌سازی که واقعاً به کارت می‌آید.»</p>
          <div className="course-progress-box"><div><strong>مسیر یادگیری</strong><span>۱۲ درس</span></div><Progress value={0} /><small>با تکمیل هر درس، پیشرفتت ثبت می‌شود.</small></div>
        </aside>
      </section>
    </>
  );
}'''
course_pattern = r'function CourseDetail\(\{ go \}: \{ go: \(page: Page\) => void \}\) \{[\s\S]*?\n\}\n\nfunction '
if len(re.findall(course_pattern, source)) != 1:
    raise SystemExit("CourseDetail component was not found exactly once")
source = re.sub(course_pattern, lambda m: course_replacement + "\n\nfunction ", source, count=1)

lesson_replacement = r'''function Lesson({ go, lessonIndex, setLessonIndex }: { go: (page: Page) => void; lessonIndex: number; setLessonIndex: (index: number) => void }) {
  const catalog = [
    { title: "هوش مصنوعی واقعاً چیست؟", intro: "با مفهوم هوش مصنوعی و تفاوت آن با یک برنامه معمولی آشنا شو.", heading: "هوش مصنوعی یعنی چه؟", body: "هوش مصنوعی شاخه‌ای از فناوری است که به رایانه کمک می‌کند کارهایی را انجام دهد که معمولاً به توانایی‌هایی مثل تشخیص الگو، فهم زبان یا تصمیم‌گیری نیاز دارند. هوش مصنوعی ذهن و احساس انسانی ندارد؛ بر اساس داده‌ها و الگوها پاسخ می‌سازد.", example: "مثلاً وقتی یک برنامه عکس گربه را از سگ تشخیص می‌دهد، از الگوهایی که در نمونه‌های زیادی یاد گرفته استفاده می‌کند.", exercise: "دو نمونه از کارهایی بنویس که فکر می‌کنی هوش مصنوعی می‌تواند انجام دهد و یکی را هم بنویس که هنوز به قضاوت انسان نیاز دارد.", prompt: "برای یک نوجوان توضیح بده هوش مصنوعی چیست و با مثال ساده تفاوت آن را با یک نرم‌افزار معمولی نشان بده." },
    { title: "هوش مصنوعی دور و بر ما", intro: "نمونه‌های هوش مصنوعی را در مدرسه، خانه و ابزارهای روزمره پیدا کن.", heading: "کجا با هوش مصنوعی روبه‌رو می‌شویم؟", body: "پیشنهاد فیلم و موسیقی، ترجمه خودکار، دستیارهای صوتی، مرتب‌سازی عکس‌ها و بعضی ابزارهای آموزشی از نمونه‌های استفاده از هوش مصنوعی هستند. هر بار که یک برنامه بر اساس رفتار قبلی تو پیشنهادی می‌دهد، ممکن است از مدل‌های هوشمند کمک گرفته باشد.", example: "وقتی یک اپلیکیشن موسیقی آهنگ‌هایی شبیه سلیقه‌ات پیشنهاد می‌دهد، از انتخاب‌های قبلی تو الگو می‌گیرد.", exercise: "سه برنامه یا وسیله اطرافت را نام ببر و مشخص کن کدام‌یک ممکن است از هوش مصنوعی استفاده کند.", prompt: "یک تمرین سرگرم‌کننده طراحی کن تا نوجوان‌ها کاربردهای هوش مصنوعی را در خانه و مدرسه پیدا کنند." },
    { title: "هوش مصنوعی چگونه یاد می‌گیرد؟", intro: "با ایده یادگیری از نمونه‌ها و پیدا کردن الگو آشنا شو.", heading: "یادگیری از مثال‌ها", body: "بسیاری از سامانه‌های هوش مصنوعی با دیدن نمونه‌های فراوان آموزش می‌بینند. در فرایند آموزش، مدل تلاش می‌کند الگوهای تکرارشونده را پیدا کند و بعد برای نمونه‌های تازه حدس بزند. کیفیت و تنوع نمونه‌ها روی نتیجه اثر می‌گذارد.", example: "اگر به یک مدل عکس‌های زیادی از گربه و سگ نشان بدهیم و برچسب درست هرکدام را بدهیم، می‌تواند یاد بگیرد در عکس جدید چه حیوانی دیده می‌شود.", exercise: "فرض کن می‌خواهی به یک ربات یاد بدهی میوه‌ها را تشخیص دهد؛ چه پنج نمونه و اطلاعاتی به آن می‌دهی؟", prompt: "یادگیری ماشین را با یک بازی ساده و مرحله‌ای برای نوجوان توضیح بده." },
    { title: "داده چیست و چرا مهم است؟", intro: "بفهم داده‌ها چه نقشی در آموزش و پاسخ هوش مصنوعی دارند.", heading: "داده، مواد اولیه یادگیری", body: "داده می‌تواند متن، تصویر، صدا، عدد یا اطلاعات دیگری باشد. مدل‌ها از داده‌ها برای پیدا کردن الگو استفاده می‌کنند. اگر داده‌ها ناقص، اشتباه یا یک‌طرفه باشند، نتیجه هم ممکن است اشتباه یا ناعادلانه شود.", example: "اگر یک سامانه فقط با عکس‌های یک نوع نور آموزش ببیند، شاید در نور متفاوت عملکرد ضعیف‌تری داشته باشد.", exercise: "برای آموزش تشخیص گیاهان، سه نوع داده مفید پیشنهاد بده و بگو چرا به آن‌ها نیاز داریم.", prompt: "با یک مثال ساده توضیح بده داده چیست و داده نامناسب چطور باعث خطای هوش مصنوعی می‌شود." },
    { title: "هوش مصنوعی چه کارهایی می‌تواند انجام دهد؟", intro: "توانایی‌های رایج هوش مصنوعی را با مثال‌های واقعی بشناس.", heading: "از تشخیص تا تولید", body: "هوش مصنوعی می‌تواند در دسته‌بندی، پیش‌بینی، خلاصه‌سازی، ترجمه، پاسخ‌گویی و تولید متن یا تصویر کمک کند. اما نتیجه همیشه نیازمند بررسی است و ابزارها در همه موضوع‌ها به یک اندازه دقیق نیستند.", example: "می‌توانی از یک ابزار بخواهی متن طولانی را خلاصه کند؛ بعد باید نکته‌های مهم را با متن اصلی مقایسه کنی.", exercise: "یک کار درسی انتخاب کن و بنویس هوش مصنوعی در کدام بخش می‌تواند کمک کند و کدام بخش باید با خودت باشد.", prompt: "برای هرکدام از توانایی‌های تشخیص، پیش‌بینی و تولید محتوا یک مثال نوجوانانه بساز." },
    { title: "محدودیت‌ها و خطاهای هوش مصنوعی", intro: "یاد بگیر چرا نباید هر پاسخ هوش مصنوعی را بدون بررسی قبول کنی.", heading: "هوش مصنوعی همیشه درست نمی‌گوید", body: "مدل‌های هوش مصنوعی ممکن است اطلاعات نادرست، قدیمی یا ساختگی ارائه کنند. گاهی پاسخ را با اطمینان بیان می‌کنند، حتی وقتی اشتباه است. برای موضوع‌های مهم باید اطلاعات را با منابع معتبر بررسی کنی.", example: "اگر ابزار هوش مصنوعی تاریخ یک رویداد را گفت، آن را با کتاب درسی یا یک منبع معتبر دیگر مقایسه کن.", exercise: "یک سؤال واقعی بنویس که قبل از اعتماد به پاسخ آن، لازم باشد جواب را از منبع دیگری بررسی کنی.", prompt: "سه مثال از خطاهای احتمالی هوش مصنوعی و روش بررسی هرکدام را برای نوجوان توضیح بده." },
    { title: "چطور سؤال دقیق بپرسیم؟", intro: "درخواست مبهم را به یک سؤال روشن و قابل اجرا تبدیل کن.", heading: "درخواست خوب، پاسخ بهتر", body: "برای دریافت پاسخ مفید، موضوع، هدف، سطح دانش و شکل خروجی را مشخص کن. به جای «درباره فضا بگو»، بگو «من دانش‌آموز پایه هشتم هستم؛ منظومه شمسی را در پنج نکته ساده و با یک مثال توضیح بده».", example: "به جای «برنامه بده»، بنویس «برای امتحان علوم پنج روز دیگر، روزی ۴۵ دقیقه برنامه مطالعه جدولی بساز».", exercise: "این درخواست مبهم را بهتر کن: «درباره برنامه‌نویسی توضیح بده».", prompt: "سه درخواست مبهم را به پرامپت‌های دقیق و مناسب دانش‌آموز تبدیل کن." },
    { title: "ساخت یک پرامپت مرحله‌به‌مرحله", intro: "با نقش، هدف، زمینه و قالب خروجی یک پرامپت کامل بساز.", heading: "چهار بخش یک پرامپت کاربردی", body: "یک پرامپت روشن می‌تواند چهار بخش داشته باشد: نقش (از ابزار چه نقشی می‌خواهی؟)، هدف (چه کاری انجام دهد؟)، زمینه (چه اطلاعاتی لازم دارد؟) و قالب خروجی (پاسخ را چگونه نمایش دهد؟).", example: "«مثل یک معلم ریاضی رفتار کن؛ کسرها را برای دانش‌آموز مبتدی توضیح بده؛ دو مثال حل‌شده و در پایان سه سؤال تمرینی در فهرست بنویس.»", exercise: "با چهار بخش گفته‌شده، یک پرامپت برای یادگیری زبان انگلیسی بنویس.", prompt: "یک کارگاه کوتاه طراحی کن تا نوجوان‌ها با چهار بخش یک پرامپت خوب تمرین کنند." },
    { title: "استفاده امن و مسئولانه از هوش مصنوعی", intro: "حریم خصوصی، احترام و بررسی اطلاعات را در استفاده از AI رعایت کن.", heading: "هوشمندانه و مسئولانه استفاده کن", body: "اطلاعات شخصی مثل رمز عبور، نشانی خانه، شماره تماس و عکس خصوصی را در ابزارهای ناشناس وارد نکن. محتوای تولیدشده را بررسی کن، منبع کار دیگران را رعایت کن و از هوش مصنوعی برای تقلب یا آسیب زدن به دیگران استفاده نکن.", example: "برای گرفتن کمک در تکلیف، موضوع را توضیح بده اما نام کامل، شماره تلفن یا اطلاعات خصوصی خودت را ننویس.", exercise: "از بین اطلاعاتی مثل نام مدرسه، رمز عبور، موضوع تحقیق و نشانی خانه، مشخص کن کدام را نباید در چت‌بات ناشناس وارد کرد.", prompt: "یک فهرست پنج‌موردی از قوانین استفاده امن از هوش مصنوعی برای نوجوانان بنویس." },
    { title: "ساخت تصویر با هوش مصنوعی", intro: "یاد بگیر برای ساخت تصویر، موضوع و جزئیات بصری را دقیق توصیف کنی.", heading: "از ایده تا تصویر", body: "برای درخواست ساخت تصویر، سوژه، محیط، سبک، رنگ‌ها و کادر را توضیح بده. هرچه جزئیات مهم روشن‌تر باشند، خروجی به خواسته تو نزدیک‌تر می‌شود. از ساخت تصویر گمراه‌کننده یا بدون رعایت حقوق دیگران خودداری کن.", example: "«یک ربات کوچک مهربان در کتابخانه آینده‌نگر، رنگ‌های آبی و بنفش، سبک تصویرسازی کارتونی، قاب افقی» یک توصیف روشن‌تر از «یک ربات بکش» است.", exercise: "برای پوستر یک جشنواره علمی مدرسه، یک پرامپت تصویری با سوژه، فضا، رنگ و سبک بنویس.", prompt: "به من کمک کن برای پوستر جشنواره علمی مدرسه یک پرامپت تصویری دقیق طراحی کنم." },
    { title: "ساخت یک برنامه مطالعه هوشمند", intro: "با کمک هوش مصنوعی یک برنامه مطالعه واقع‌بینانه طراحی کن.", heading: "برنامه‌ای متناسب با زمان تو", body: "برای ساخت برنامه مطالعه، نام درس‌ها، تاریخ امتحان، زمان آزاد روزانه و میزان دشواری هر درس را مشخص کن. بعد برنامه را بررسی کن تا زمان استراحت و مرور هم داشته باشد.", example: "اگر پنج روز تا امتحان مانده و روزی ۴۵ دقیقه وقت داری، از ابزار بخواه زمان را بین مرور، حل تمرین و استراحت تقسیم کند.", exercise: "برای یک امتحان فرضی، درس، زمان باقی‌مانده و مدت مطالعه روزانه را بنویس و درخواست برنامه کن.", prompt: "بر اساس پنج روز زمان و روزی ۴۵ دقیقه مطالعه، یک برنامه علوم با زمان مرور و استراحت در جدول بساز." },
    { title: "پروژه پایانی: دستیار شخصی من", intro: "آموخته‌هایت را ترکیب کن و یک دستیار ساده برای یک نیاز واقعی طراحی کن.", heading: "یک دستیار کوچک طراحی کن", body: "یک نیاز واقعی انتخاب کن؛ مثلاً برنامه‌ریزی تکلیف‌ها یا پیشنهاد ایده برای پروژه مدرسه. مشخص کن دستیار چه ورودی‌هایی می‌گیرد، چه کمکی می‌کند، چه خروجی می‌دهد و چه اطلاعاتی نباید از کاربر بخواهد.", example: "دستیار تکلیف می‌تواند نام درس، زمان تحویل و مدت آزاد را بگیرد و یک فهرست اولویت‌بندی‌شده پیشنهاد دهد.", exercise: "برای دستیار خود نام، هدف، سه ورودی و شکل خروجی را بنویس و یک پرامپت کامل برای آن طراحی کن.", prompt: "به من کمک کن یک پروژه دستیار شخصی ساده طراحی کنم؛ مرحله‌به‌مرحله سؤال بپرس و در پایان طرح پروژه را خلاصه کن." }
  ];
  const miniTasks = [
    "بدون استفاده از ابزار هوش مصنوعی، یک وسیله یا برنامه هوشمند اطرافت را انتخاب کن و در دو جمله توضیح بده چه ورودی می‌گیرد و چه خروجی می‌دهد.",
    "در تلفن یا رایانه‌ات یک نمونه از پیشنهاد خودکار پیدا کن؛ بنویس برنامه بر اساس چه رفتار قبلی ممکن است آن پیشنهاد را داده باشد.",
    "برای آموزش یک ربات تشخیص میوه، سه نمونه از هر دو میوه انتخاب کن و ویژگی‌هایی را که باید به ربات نشان بدهی یادداشت کن.",
    "یک مجموعه کوچک از پنج داده درباره وضعیت هوا بساز؛ برای هر مورد نوع داده و مقدار آن را بنویس.",
    "یک کار درسی را انتخاب کن و آن را به سه مرحله تقسیم کن؛ مشخص کن کدام مرحله را می‌توان به ابزار هوشمند سپرد و کدام را خودت باید بررسی کنی.",
    "یک پاسخ نادرست احتمالی درباره یک موضوع درسی را تصور کن؛ دو منبع معتبر بنویس که برای بررسی آن استفاده می‌کنی.",
    "این سؤال را دقیق‌تر کن: «درباره حیوانات بگو». مخاطب، هدف و شکل پاسخ را مشخص کن.",
    "برای درخواست ساخت یک برنامه ورزشی ساده، چهار بخش نقش، هدف، زمینه و قالب خروجی را در چهار خط بنویس.",
    "یک پیام فرضی برای یک چت‌بات بنویس که در آن هیچ اطلاعات شخصی یا محرمانه‌ای وجود نداشته باشد.",
    "برای یک پوستر مدرسه، سوژه، مکان، سبک هنری و سه رنگ اصلی را مشخص کن و توصیف تصویر را بنویس.",
    "برای فردا سه کار درسی بنویس و آن‌ها را بر اساس زمان لازم و نزدیک بودن موعد تحویل اولویت‌بندی کن.",
    "یک دستیار برای مرتب‌کردن تکالیف طراحی کن؛ سه ورودی، یک خروجی و یک قانون حفظ حریم خصوصی آن را مشخص کن."
  ];
  const current = catalog[Math.min(Math.max(lessonIndex, 0), catalog.length - 1)];
  const [completed, setCompleted] = useState(() => localStorage.getItem("maharatino_lesson_" + lessonIndex + "_done") === "true");
  const [answer, setAnswer] = useState(() => localStorage.getItem("maharatino_practice_" + lessonIndex) || "");
  const [feedback, setFeedback] = useState("");
  const [miniAnswer, setMiniAnswer] = useState(() => localStorage.getItem("maharatino_minitask_" + lessonIndex) || "");
  const [miniFeedback, setMiniFeedback] = useState("");
  useEffect(() => {
    setMiniAnswer(localStorage.getItem("maharatino_minitask_" + lessonIndex) || "");
    setMiniFeedback("");
  }, [lessonIndex]);
  const saveMiniTask = () => {
    if (!miniAnswer.trim()) { setMiniFeedback("اول نتیجه فعالیتت را بنویس."); return; }
    localStorage.setItem("maharatino_minitask_" + lessonIndex, miniAnswer.trim());
    setMiniFeedback("فعالیت عملی در همین مرورگر ذخیره شد.");
  };
  useEffect(() => {
    setCompleted(localStorage.getItem("maharatino_lesson_" + lessonIndex + "_done") === "true");
    setAnswer(localStorage.getItem("maharatino_practice_" + lessonIndex) || "");
    setFeedback("");
  }, [lessonIndex]);
  const moveTo = (index: number) => { setLessonIndex(Math.max(0, Math.min(11, index))); };
  const submitPractice = () => {
    if (!answer.trim()) { setFeedback("اول پاسخ تمرینت را بنویس."); return; }
    localStorage.setItem("maharatino_practice_" + lessonIndex, answer.trim());
    setFeedback("پاسخت در همین مرورگر ذخیره شد.");
  };
  const completeLesson = () => {
    localStorage.setItem("maharatino_lesson_" + lessonIndex + "_done", "true");
    setCompleted(true);
    setFeedback("آفرین! تکمیل این درس در همین مرورگر ثبت شد.");
  };
  return (
    <>
      <div className="lesson-topline">
        <button className="back-link" onClick={() => go("course")}><Icon name="arrow" size={17} /> بازگشت به دوره</button>
        <span>درس {lessonIndex + 1} از ۱۲</span>
      </div>
      <div className="lesson-layout">
        <main className="lesson-main">
          <div className="lesson-heading"><span className="eyebrow">بخش اول • آشنایی با هوش مصنوعی</span><h1>{current.title}</h1><p>{current.intro}</p></div>
          {lessonIndex === 0 && <section className="lesson-video" style={{ margin: "20px 0", borderRadius: 16, overflow: "hidden", background: "#111827" }}>
            <div style={{ padding: "12px 16px", color: "white", fontWeight: 700 }}>ویدیوی کوتاه: هوش مصنوعی برای نوجوانان</div>
            <div style={{ position: "relative", width: "100%", aspectRatio: "16 / 9" }}><iframe src="https://www.youtube.com/embed/dCLiM01CtA4?rel=0" title="هوش مصنوعی برای کودکان و نوجوانان - فیکولند" style={{ position: "absolute", inset: 0, width: "100%", height: "100%", border: 0 }} allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowFullScreen loading="lazy" /></div>
            <div style={{ display: "flex", flexWrap: "wrap", alignItems: "center", justifyContent: "space-between", gap: 8, padding: "8px 14px", color: "#e5e7eb" }}><small>ویدیوی آموزشی از کانال فیکولند</small><a href="https://www.youtube.com/watch?v=dCLiM01CtA4" target="_blank" rel="noopener noreferrer" style={{ color: "#93c5fd", textDecoration: "underline" }}>اگر ویدیو پخش نشد، تماشای مستقیم در YouTube</a></div>
          </section>}
          <article className="lesson-note">
            <div className="note-icon"><Icon name="book" /></div>
            <div><strong>{current.heading}</strong><p>{current.body}</p><p><b>مثال:</b> {current.example}</p></div>
          </article>
          <article className="practice-card">
            <div className="practice-head"><span className="practice-number">تمرین {lessonIndex + 1}</span><span>۲ امتیاز تجربه</span></div>
            <h2>حالا نوبت توست!</h2>
            <p>{current.exercise}</p>
            <textarea value={answer} onChange={(e) => setAnswer(e.target.value)} placeholder="پاسخت را اینجا بنویس..." />
            <div className="practice-footer"><small>{answer.length} کاراکتر</small><Button variant="secondary" onClick={() => setAnswer(current.example)}>استفاده از مثال درس</Button><Button onClick={submitPractice}>ثبت پاسخ تمرین</Button></div>
            {feedback && <p className="practice-feedback" role="status">{feedback}</p>}
          </article>
          <div className="lesson-actions" style={{ display: "flex", flexWrap: "wrap", gap: 10 }}>
            <Button variant="secondary" disabled={lessonIndex === 0} onClick={() => moveTo(lessonIndex - 1)}>درس قبلی</Button>
            <Button variant="secondary" disabled={lessonIndex === 11} onClick={() => moveTo(lessonIndex + 1)}>درس بعدی</Button>
            <Button icon={completed ? "check" : "check"} onClick={completeLesson}>{completed ? "درس تکمیل شده" : "تکمیل درس"}</Button>
          </div>
          <section className="practice-card" style={{ marginTop: 16 }}>
            <div className="practice-head"><span className="practice-number">چالش عملی کوتاه</span><span>۳ دقیقه</span></div>
            <h2>یادگیری با انجام دادن</h2>
            <p>{miniTasks[lessonIndex]}</p>
            <textarea value={miniAnswer} onChange={(e) => setMiniAnswer(e.target.value)} placeholder="نتیجه فعالیتت را اینجا بنویس..." />
            <div className="practice-footer"><small>{miniAnswer.length} کاراکتر</small><Button onClick={saveMiniTask}>ذخیره فعالیت</Button></div>
            {miniFeedback && <p className="practice-feedback" role="status">{miniFeedback}</p>}
          </section>
        </main>
        <aside className="lesson-sidebar">
          <span className="eyebrow">این درس</span>
          {["آموزش اختصاصی", ...(lessonIndex === 0 ? ["ویدیوی کوتاه"] : []), "تمرین عملی"].map((item, i) => <div className="done" key={item}><span><Icon name="check" size={15} /></span><strong>{item}</strong></div>)}
          <div className="xp-box"><Icon name="star" /><span><strong>+۱۰ امتیاز</strong><small>با تکمیل این درس</small></span></div>
        </aside>
      </div>
    </>
  );
}'''
lesson_pattern = r'function Lesson\(\{ go, lessonIndex, setLessonIndex \}: \{[\s\S]*?\n\}\n\nfunction '
if len(re.findall(lesson_pattern, source)) != 1:
    raise SystemExit("Lesson component was not found exactly once")
source = re.sub(lesson_pattern, lambda m: lesson_replacement + "\n\nfunction ", source, count=1)

replace_once(
    '    if (page === "course") return <CourseDetail go={go} />;',
    '    if (page === "course") return <CourseDetail go={go} setLessonIndex={setLessonIndex} />;',
    "Connect course lesson selection to App state",
)

path.write_text(source, encoding="utf-8")
print("Maharatino: 12 unique lessons, lesson navigation, first-lesson video and practice content applied.")
