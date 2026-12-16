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


# Temporary diagnostic: emit the exact course and lesson source after patches.
for marker in ("function CourseDetail", "function Lesson", "function App()"):
    start = source.find(marker)
    if start >= 0:
        end = source.find("\nfunction ", start + len(marker))
        if end < 0: end = len(source)
        print("\\n===== DIAGNOSTIC " + marker + " =====\\n" + source[start:end][:14000])
path.write_text(source, encoding="utf-8")
print("Maharatino MVP behavior patch applied.")
