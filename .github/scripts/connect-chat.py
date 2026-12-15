from pathlib import Path

path = Path("app/src/App.tsx")
source = path.read_text(encoding="utf-8")
start = source.index("function Chat() {")
end = source.index("\nfunction Mentoring()", start)

replacement = r'''function Chat() {
  const [messages, setMessages] = useState([{ from: "bot", text: "سلام عرشیا! من همیار مهارتینو هستم. امروز در یادگیری چه کمکی ازم می‌خوای؟" }]);
  const [text, setText] = useState("");
  const [sending, setSending] = useState(false);
  const [sessionId, setSessionId] = useState<string | null>(() => localStorage.getItem("maharatino_chat_session"));

  const send = async () => {
    const next = text.trim();
    if (!next || sending) return;
    setMessages((current) => [...current, { from: "user", text: next }]);
    setText("");
    setSending(true);
    try {
      const response = await fetch("https://green-haze-48ab.10tanaz885.workers.dev/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: next, sessionId }),
      });
      const data = await response.json();
      if (!response.ok) {
        const diagnostic = [
          data.error || "ارتباط با همیار برقرار نشد.",
          data.stage ? "مرحله: " + data.stage : "",
          data.upstreamStatus ? "کد متیس: " + data.upstreamStatus : "",
          data.detail ? "جزئیات: " + data.detail : "",
          data.responseFields ? "فیلدهای پاسخ: " + data.responseFields.join(", ") : "",
        ].filter(Boolean).join("\\n");
        throw new Error(diagnostic);
      }
      if (data.sessionId) {
        setSessionId(data.sessionId);
        localStorage.setItem("maharatino_chat_session", data.sessionId);
      }
      if (!data.reply || typeof data.reply !== "string") throw new Error("پاسخی از همیار دریافت نشد؛ دوباره تلاش کن.");
      setMessages((current) => [...current, { from: "bot", text: data.reply }]);
    } catch (error) {
      const message = error instanceof Error ? error.message : "مشکلی در ارتباط پیش آمد. لطفاً دوباره تلاش کن.";
      setMessages((current) => [...current, { from: "bot", text: message }]);
    } finally {
      setSending(false);
    }
  };

  return (
    <div className="chat-page">
      <PageHeader eyebrow="همیار هوشمند مهارتینو" title="هر جا گیر کردی، من اینجام" text="سؤال بپرس، ایده بگیر یا برای تمرین‌ها راهنمایی بخواه." action={<span className="online-pill"><i></i> آنلاین و آماده پاسخ</span>} />
      <div className="chat-shell">
        <div className="chat-messages">
          <div className="chat-date">امروز</div>
          {messages.map((message, index) => <div key={index} className={`message ${message.from}`}><div className="message-avatar">{message.from === "bot" ? <Icon name="bot" size={20} /> : "ع"}</div><div><p>{message.text}</p><small>{message.from === "bot" ? "همیار مهارتینو" : "الان"}</small></div></div>)}
          {sending && <div className="message bot"><div className="message-avatar"><Icon name="bot" size={20} /></div><div><p>دارم به سؤالت فکر می‌کنم...</p><small>همیار مهارتینو</small></div></div>}
        </div>
        <div className="prompt-suggestions">
          {["این درس رو ساده‌تر توضیح بده", "برای پروژه‌ام ایده می‌خوام", "یک تمرین کوتاه بده"].map((item) => <button key={item} onClick={() => setText(item)}>{item}</button>)}
        </div>
        <div className="chat-input"><textarea value={text} onChange={(e) => setText(e.target.value)} onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); send(); } }} placeholder="سؤالت را بنویس..." /><button onClick={send} disabled={sending || !text.trim()} aria-label="ارسال پیام"><Icon name="send" /></button></div>
        <small className="ai-notice">همیار هوشمند ممکن است اشتباه کند؛ پاسخ‌های مهم را بررسی کن.</small>
      </div>
    </div>
  );
}'''

path.write_text(source[:start] + replacement + source[end:], encoding="utf-8")
print("Metis chat integration patch applied.")
