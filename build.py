#!/usr/bin/env python3
"""產生靜態頁面。改名只需修改下方 NAME_ZH / NAME_EN，再執行 python3 build.py。"""
import os
NAME_ZH = "Freeboard"      # 中文頁面使用的 App 名稱
NAME_EN = "Freeboard"      # 英文頁面使用的 App 名稱
DEVELOPER = "CHANG CHING YI"
ISSUES = "https://github.com/adamsadsl/freeboard-site/issues"
MAIL = "support@cg-infortech.com"
UPDATED = "2026-11-28"
ROOT = os.path.dirname(os.path.abspath(__file__))

def page(lang, slug, title, body):
    zh = lang == "zh"
    name = NAME_ZH if zh else NAME_EN
    pre = "" if zh else "../"
    if zh:
        other = "en/" + ("" if slug == "index" else slug + ".html")
    else:
        other = "../" + ("" if slug == "index" else slug + ".html")
    labels = [("index", "首頁" if zh else "Home"), ("privacy", "隱私權政策" if zh else "Privacy"),
              ("support", "支援" if zh else "Support"), ("terms", "使用條款" if zh else "Terms")]
    nav = "".join('<a href="%s"%s>%s</a>' % ("./" if s == "index" else s + ".html", ' class="cur"' if s == slug else "", l) for s, l in labels)
    foot = "".join('<a href="%s">%s</a>' % ("./" if s == "index" else s + ".html", l) for s, l in labels)
    return f'''<!doctype html>
<html lang="{'zh-Hant' if zh else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{title} | {name}</title>
<link rel="icon" href="{pre}assets/icon-180.png">
<link rel="apple-touch-icon" href="{pre}assets/icon-180.png">
<link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body>
<header>
<a class="brand" href="./"><img src="{pre}assets/icon-180.png" alt="" width="36" height="36">{name}</a>
<nav>{nav}<a href="{other}">{'English' if zh else '中文'}</a></nav>
</header>
<main>
{body}
</main>
<footer>
<p>{foot}</p>
<p>&copy; 2026 {DEVELOPER}</p>
</footer>
</body>
</html>
'''

def write(lang, slug, title, body):
    d = ROOT if lang == "zh" else os.path.join(ROOT, "en")
    with open(os.path.join(d, slug + ".html"), "w", encoding="utf-8") as f:
        f.write(page(lang, slug, title, body))

Z, E = NAME_ZH, NAME_EN

# ---------- 繁體中文 ----------
write("zh", "index", "帳單提醒與月底水位", f'''
<section class="hero">
<img src="assets/icon-512.png" alt="{Z} 圖示">
<h1>{Z}</h1>
<p class="lead">本月要繳的帳單一眼看清，扣掉之後，月底前還能花多少。</p>
<p>適用 iPhone、iPad 與 Apple Watch。</p>
</section>
<h2>功能</h2>
<div class="cards">
<div class="card"><h3>本月帳單清單</h3><p>列出本月該繳的帳單，繳完就勾掉。</p></div>
<div class="card"><h3>月底水位</h3><p>收入扣掉未繳帳單，顯示月底前還能花多少。</p></div>
<div class="card"><h3>多裝置</h3><p>iPhone、iPad、Apple Watch 與小工具，隨時看水位。</p></div>
<div class="card"><h3>資料留在你的裝置</h3><p>不連銀行、不需註冊、沒有開發者伺服器，帳單資料不會上傳。</p></div>
</div>
<h2>畫面</h2>
<div class="shots"><div class="shot">截圖即將放上</div><div class="shot">截圖即將放上</div><div class="shot">截圖即將放上</div></div>
<h2>隱私</h2>
<p>所有資料只存在你的裝置上，開發者收不到。詳見<a href="privacy.html">隱私權政策</a>。有問題請見<a href="support.html">支援</a>。</p>
''')

write("zh", "privacy", "隱私權政策", f'''
<h1>隱私權政策</h1>
<p class="updated">最後更新：{UPDATED}</p>
<p>本政策說明 {Z}（以下稱「本 App」）如何處理資料。開發者為個人開發者 {DEVELOPER}（台灣）。</p>
<h2>1. 我們收集什麼</h2>
<p>開發者不收集任何個人資料。你在本 App 輸入的帳單、金額、日期與設定，只儲存在你自己的裝置上（使用 Apple 的 SwiftData，並透過 App Group 在本 App 的主程式、小工具與 Apple Watch 之間共用）。這些資料不會傳送到開發者或任何伺服器。</p>
<h2>2. 我們不做的事</h2>
<ul>
<li>不連接銀行或任何金融帳戶</li>
<li>不需要註冊或登入</li>
<li>沒有開發者端伺服器</li>
<li>不含開發者自有的分析或當機回報工具</li>
<li>不將你的資料用於跨 App 或跨網站追蹤，不讀取廣告識別碼（IDFA），因此不會跳出 Apple 的追蹤授權詢問</li>
<li>不出售、不分享你的帳單資料</li>
</ul>
<h2>3. 廣告</h2>
<p>本 App 會顯示 Google 提供的非個人化廣告（Google Mobile Ads SDK，不依個人興趣投放）。為提供廣告，Google SDK 可能收集並處理部分裝置與使用資料，例如裝置資訊、IP 位址與廣告互動紀錄，用於控制廣告顯示頻率、防範詐欺與濫用，以及廣告成效統計。這些資料由 Google 依其隱私權政策處理，詳見 <a href="https://policies.google.com/privacy">Google 隱私權政策</a>。本 App 不將這些資料用於跨 App 追蹤，也不會顯示追蹤詢問。你可以購買「移除廣告」以停止顯示廣告（見下節）。你在本 App 輸入的帳單資料不會提供給 Google。</p>
<h2>4. 付費項目</h2>
<p>本 App 提供一次性應用程式內購買「移除廣告」。交易由 Apple 處理，開發者與本 App 不會取得你的付款資訊。</p>
<h2>5. 資料保存與刪除</h2>
<p>資料存放於你的裝置。刪除本 App 會一併移除其儲存的資料。開發者無法代為存取或復原這些資料，請依需要自行備份裝置。</p>
<h2>6. 兒童</h2>
<p>本 App 並非專為兒童設計，開發者也不會刻意收集兒童資料。</p>
<h2>7. 政策變更</h2>
<p>政策有變動時，會更新本頁與上方日期。重大變更會在 App 更新說明中提及。</p>
<h2>8. 聯絡</h2>
<p>請來信 <a href="mailto:{MAIL}">{MAIL}</a>，或至 <a href="{ISSUES}">GitHub Issues</a> 提出問題。請勿在公開的 Issue 中貼上個人或財務資料。</p>
''')

write("zh", "support", "支援與常見問題", f'''
<h1>支援與常見問題</h1>
<h2>如何回報問題或提出建議</h2>
<p>請來信 <a href="mailto:{MAIL}">{MAIL}</a>，或到 <a href="{ISSUES}">GitHub Issues</a> 開一則新議題，並盡量附上：裝置型號、iOS／watchOS 版本、{Z} 版本、問題發生的步驟。Issue 是公開的，請不要貼上帳單內容、金額或其他個人資料，截圖請先遮蔽。</p>
<h2>常見問題</h2>
<h3>{Z} 會連到我的銀行嗎？</h3>
<p>不會。所有資料由你手動輸入，只存在你的裝置上。</p>
<h3>需要註冊帳號嗎？</h3>
<p>不需要。</p>
<h3>換手機後資料會跟著走嗎？</h3>
<p>資料存在裝置上，沒有開發者端的雲端備份。換機請使用 Apple 的裝置備份與還原。</p>
<h3>水位是怎麼算的？</h3>
<p>以你設定的收入扣除本月尚未繳的帳單，得出月底前還能花多少。</p>
<h3>會有廣告嗎？</h3>
<p>會。本 App 顯示 Google 的非個人化廣告，不做跨 App 追蹤，也不會跳出追蹤詢問。所有功能都能免費使用、不受限制；覺得廣告干擾時，可購買一次性的「移除廣告」，只移除廣告、不增減功能，購買由 Apple 處理。詳見<a href="privacy.html">隱私權政策</a>。</p>
<h3>刪除 App 後資料還在嗎？</h3>
<p>不在。資料隨 App 一併移除，且無法由開發者復原。</p>
''')

write("zh", "terms", "使用條款", f'''
<h1>使用條款</h1>
<p class="updated">最後更新：{UPDATED}</p>
<p>使用 {Z} 即表示你同意以下條款。</p>
<h2>1. 服務內容</h2>
<p>{Z} 是個人帳單提醒與月底可用金額的記錄工具，由 {DEVELOPER} 開發。</p>
<h2>2. 非財務建議</h2>
<p>水位與各項數字僅依你輸入的資料計算，供個人參考，不構成理財、投資、稅務或法律建議。請自行確認帳單的實際金額與繳款期限。</p>
<h2>3. 資料責任</h2>
<p>資料存放於你的裝置，請自行備份。因裝置遺失、損壞、刪除 App 或其他原因造成的資料遺失，開發者無法復原。</p>
<h2>4. 現狀提供</h2>
<p>本 App 依現狀提供，不保證完全無誤或不中斷。在法律允許的範圍內，開發者不對因使用本 App 所生之間接或衍生損害負責，例如遺漏繳款所生之滯納金。</p>
<h2>5. 付費與廣告</h2>
<p>本 App 顯示廣告，並提供一次性應用程式內購買「移除廣告」。購買與退款依 Apple App Store 規定。廣告資料處理方式見<a href="privacy.html">隱私權政策</a>。</p>
<h2>6. 條款變更與準據法</h2>
<p>條款可能更新，更新後繼續使用視為同意。本條款以中華民國（台灣）法律為準據法。</p>
<h2>7. 聯絡</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a><br><a href="{ISSUES}">GitHub Issues</a></p>
''')

# ---------- English ----------
write("en", "index", "Bill reminders and your end-of-month balance", f'''
<section class="hero">
<img src="../assets/icon-512.png" alt="{E} icon">
<h1>{E}</h1>
<p class="lead">See this month's bills at a glance, and how much you can still spend before month end.</p>
<p>For iPhone, iPad and Apple Watch.</p>
</section>
<h2>Features</h2>
<div class="cards">
<div class="card"><h3>This month's bills</h3><p>A simple list of what is due. Check them off as you pay.</p></div>
<div class="card"><h3>Month-end water level</h3><p>Income minus unpaid bills, shown as what is left to spend.</p></div>
<div class="card"><h3>Every device</h3><p>iPhone, iPad, Apple Watch and widgets.</p></div>
<div class="card"><h3>Your data stays on your device</h3><p>No bank connection, no sign-up, no developer server. Bill data is never uploaded.</p></div>
</div>
<h2>Screenshots</h2>
<div class="shots"><div class="shot">Coming soon</div><div class="shot">Coming soon</div><div class="shot">Coming soon</div></div>
<h2>Privacy</h2>
<p>All data stays on your device and is not available to the developer. See the <a href="privacy.html">Privacy Policy</a>. For help, see <a href="support.html">Support</a>.</p>
''')

write("en", "privacy", "Privacy Policy", f'''
<h1>Privacy Policy</h1>
<p class="updated">Last updated: {UPDATED}</p>
<p>This policy explains how {E} (the "App") handles data. The developer is an individual, {DEVELOPER} (Taiwan).</p>
<h2>1. What we collect</h2>
<p>The developer does not collect any personal data. Bills, amounts, dates and settings you enter are stored only on your device (using Apple's SwiftData, shared between the app, its widgets and the Apple Watch app through an App Group). This data is not sent to the developer or to any server.</p>
<h2>2. What we do not do</h2>
<ul>
<li>No connection to banks or financial accounts</li>
<li>No registration or sign-in</li>
<li>No developer-operated server</li>
<li>No developer-operated analytics or crash-reporting tools</li>
<li>No cross-app or cross-site tracking and no access to the advertising identifier (IDFA), so no Apple tracking permission prompt is shown</li>
<li>No selling or sharing of your bill data</li>
</ul>
<h2>3. Advertising</h2>
<p>The App shows non-personalized ads served by Google (Google Mobile Ads SDK; ads are not based on personal interests). To serve ads, the Google SDK may collect and process certain device and usage data, such as device information, IP address and ad interactions, for ad frequency capping, fraud and abuse prevention, and ad performance statistics. Google handles this data under its own privacy policy: see the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>. The App does not use this data for cross-app tracking and does not show a tracking prompt. You can buy "Remove Ads" to stop ads (see the next section). The bill data you enter is never provided to Google.</p>
<h2>4. Purchases</h2>
<p>The App offers a one-time in-app purchase, "Remove Ads". Transactions are handled by Apple; the developer and the App do not receive your payment information.</p>
<h2>5. Retention and deletion</h2>
<p>Data lives on your device. Deleting the App removes the data it stored. The developer cannot access or recover it, so back up your device as needed.</p>
<h2>6. Children</h2>
<p>The App is not designed for children and the developer does not knowingly collect children's data.</p>
<h2>7. Changes</h2>
<p>When this policy changes, this page and the date above are updated. Significant changes are noted in the App's release notes.</p>
<h2>8. Contact</h2>
<p>Email <a href="mailto:{MAIL}">{MAIL}</a> or use <a href="{ISSUES}">GitHub Issues</a>. Do not post personal or financial information in public issues.</p>
''')

write("en", "support", "Support and FAQ", f'''
<h1>Support and FAQ</h1>
<h2>Reporting a problem or suggestion</h2>
<p>Email <a href="mailto:{MAIL}">{MAIL}</a> or open a new issue on <a href="{ISSUES}">GitHub Issues</a>, and include your device model, iOS / watchOS version, {E} version and the steps that led to the problem. Issues are public: do not post bill details, amounts or other personal data, and redact screenshots.</p>
<h2>FAQ</h2>
<h3>Does {E} connect to my bank?</h3>
<p>No. You enter everything yourself and it stays on your device.</p>
<h3>Do I need an account?</h3>
<p>No.</p>
<h3>Will my data move to a new phone?</h3>
<p>Data is stored on the device and the developer runs no cloud backup. Use Apple's device backup and restore when changing phones.</p>
<h3>How is the water level calculated?</h3>
<p>Your income minus this month's unpaid bills, giving what you can still spend before month end.</p>
<h3>Will there be ads?</h3>
<p>Yes. The App shows non-personalized ads from Google, with no cross-app tracking and no tracking prompt. Every feature is free with no limits. If the ads bother you, a one-time "Remove Ads" purchase, handled by Apple, turns them off; it removes ads only and does not change any feature. See the <a href="privacy.html">Privacy Policy</a>.</p>
<h3>Is my data kept after I delete the App?</h3>
<p>No. It is removed with the App and cannot be recovered by the developer.</p>
''')

write("en", "terms", "Terms of Use", f'''
<h1>Terms of Use</h1>
<p class="updated">Last updated: {UPDATED}</p>
<p>By using {E} you agree to these terms.</p>
<h2>1. The service</h2>
<p>{E} is a personal tool for recording bills and estimating the amount left to spend, developed by {DEVELOPER}.</p>
<h2>2. Not financial advice</h2>
<p>Figures are calculated only from the data you enter and are for personal reference. They are not financial, investment, tax or legal advice. Verify actual bill amounts and due dates yourself.</p>
<h2>3. Your data</h2>
<p>Data is stored on your device; back it up yourself. The developer cannot recover data lost through device loss, damage, deleting the App or any other cause.</p>
<h2>4. As is</h2>
<p>The App is provided "as is" without warranty of being error-free or uninterrupted. To the extent permitted by law, the developer is not liable for indirect or consequential damages, such as late fees from a missed payment.</p>
<h2>5. Purchases and ads</h2>
<p>The App shows ads and offers a one-time in-app purchase, "Remove Ads". Purchases and refunds follow Apple App Store rules. How ad data is handled is described in the <a href="privacy.html">Privacy Policy</a>.</p>
<h2>6. Changes and governing law</h2>
<p>These terms may be updated; continued use means acceptance. They are governed by the laws of the Republic of China (Taiwan).</p>
<h2>7. Contact</h2>
<p><a href="mailto:{MAIL}">{MAIL}</a><br><a href="{ISSUES}">GitHub Issues</a></p>
''')
