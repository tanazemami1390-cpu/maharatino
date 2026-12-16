from pathlib import Path

path = Path("app/src/App.tsx")
source = path.read_text(encoding="utf-8")

auth_note = '<small className="demo-mode-note">این نسخه برای ارائه و آزمایش است؛ ثبت‌نام و ورود واقعی هنوز به سامانه حساب کاربری متصل نیست.</small>'
auth_brand = '<div aria-label="مهارتینو" style={{ margin: "0 0 16px", color: "#6847d9", fontSize: 28, fontWeight: 900, letterSpacing: "-1px" }}>مهارتینو</div>\n          ' + auth_note
if source.count(auth_note) != 1:
    raise SystemExit(f"Auth brand anchor expected once, found {source.count(auth_note)}")
source = source.replace(auth_note, auth_brand, 1)

shell_slot = '''      <div className="demo-mode-note">نسخه آزمایشی مهارتینو؛ همه بخش‌ها برای ارزیابی در دسترس هستند.</div>
      {content}'''
branded_slot = '''      <div className="demo-mode-note">نسخه آزمایشی مهارتینو؛ همه بخش‌ها برای ارزیابی در دسترس هستند.</div>
      {content}
      <footer aria-label="درباره مهارتینو" style={{ margin: "36px 0 12px", padding: "20px 12px 8px", borderTop: "1px solid #e9e4f2", textAlign: "center" }}>
        <div style={{ color: "#6847d9", fontSize: 21, fontWeight: 900, letterSpacing: "-.5px" }}>مهارتینو</div>
        <p style={{ margin: "6px 0 0", color: "#777187", fontSize: 12, lineHeight: 1.8 }}>یاد بگیر، تجربه کن و آینده‌ات را بساز.</p>
      </footer>'''
if source.count(shell_slot) != 1:
    raise SystemExit(f"App-wide footer anchor expected once, found {source.count(shell_slot)}")
source = source.replace(shell_slot, branded_slot, 1)

path.write_text(source, encoding="utf-8")
print("Maharatino wordmark added to the sign-in screen and a consistent footer to every app page.")
