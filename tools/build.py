"""Builds the Adullam Apps site. Edit app data in apps_data.py, then run: python3 tools/build.py"""
import html, os, pathlib, sys
T = pathlib.Path(__file__).resolve().parent
OUT = str(T.parent)
sys.path.insert(0, str(T))
from apps_data import APPS, dl

SHOTS = {"memberdesk": 5, "pettydesk": 4, "staydesk": 5, "gstdesk": 4}
E = html.escape
CSP = '<meta http-equiv="Content-Security-Policy" content="default-src \'self\'; script-src \'self\'; style-src \'self\' \'unsafe-inline\'; img-src \'self\' data:; font-src \'self\'; connect-src \'self\' https://adullam-whatsapp-crm.onrender.com; base-uri \'self\'; form-action \'self\'; object-src \'none\'"><meta name="referrer" content="strict-origin-when-cross-origin">'

def head(title, desc, depth="", hello=""):
    return f"""<!DOCTYPE html><html lang="en" data-root="{depth}"><head><meta charset="utf-8">{CSP}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Adullam Apps: a dark, futuristic showcase and download site for small-business Android and web apps (MemberDesk, PettyDesk, StayDesk, GSTDesk) with animated phones, glowing cards and an AI guide orb that follows the mouse and explains what you point at.">
<meta name="description" content="{E(desc)}"><meta name="theme-color" content="#050913">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{depth}img/logo-512.png">
<link rel="icon" href="{depth}img/favicon.png"><link rel="apple-touch-icon" href="{depth}img/apple-touch-icon.png">
<link rel="stylesheet" href="{depth}style.css"></head>
<body data-hello="{E(hello)}"><div class="sky"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div></div><canvas id="stars"></canvas>
<header class="top"><div class="wrap row"><a class="brand" href="{depth}index.html" data-say="Adullam India Pvt Ltd. We build simple apps for small businesses."><img src="{depth}img/logo-512.png" alt="">Adullam Apps</a>
<nav><a href="{depth}index.html#apps">Apps</a><a href="{depth}install.html" data-say="A step-by-step guide to installing our Android apps.">Install</a><a href="#" data-open-ai data-say="Click to chat with me.">Ask AI</a><a href="#contact">Contact</a></nav></div></header>"""

def foot(depth=""):
    return f"""<footer class="foot" id="contact"><div class="wrap row"><div class="ctitle"><img class="icon" style="--ac:#6E8BFF" src="{depth}img/logo-512.png" alt=""><div><b>Adullam India Pvt Ltd</b><br>Apps for small businesses in India.</div></div>
<div data-say="Write to us for a demo, pricing or a custom app.">Questions or a demo: <a href="mailto:admin@adullamcorp.com">admin@adullamcorp.com</a><br><a href="{depth}install.html">How to install an APK</a></div></div></footer>
<script src="{depth}site.js"></script></body></html>"""

def card(a, i):
    return f"""<a class="card rv" data-d="{i*120}" href="apps/{a['id']}.html" style="--ac:{a['accent']}" data-say="{E(a['name'])}: {E(a['tag_line'])}. Click to see screens and download.">
<div class="shot"><img src="img/{a['id']}/1.webp" alt="{a['name']} home screen" loading="lazy"></div>
<div class="cbody"><div class="ctitle"><img class="icon" src="img/{a['id']}/icon.png" alt=""><div><h3>{a['name']}</h3><p class="tl">{a['tag_line']}</p></div></div>
<p>{a['summary']}</p><span class="more">Version {a['version']} · Explore →</span></div></a>"""

def phones(imgs, center=False):
    cls = ["p1", "p2 center" if center else "p2", "p3"]
    return '<div class="stage">' + "".join(f'<div class="ph {c}"><img src="{src}" alt=""></div>' for c, src in zip(cls, imgs)) + "</div>"

marq_items = ["GSTIN checks", "Two-step sign in", "UPI straight to your account", "WhatsApp reminders", "QR check-in", "Monthly budgets", "Beds and rent", "PDF receipts", "Excel reports", "Email-code sign in", "Note and coin counter", "Shift close", "Made in India"]
marq = '<div class="marq" aria-hidden="true"><div>' + "".join(f"<span>{m}</span>" for m in marq_items * 2) + "</div></div>"

idx = head("Adullam Apps · Simple apps for small businesses", "MemberDesk, PettyDesk, StayDesk and GSTDesk: simple Android and web apps for gyms, offices, PGs, hostels and accounting offices in India.",
           hello="Hi, I am the Adullam AI guide. Point at anything and I will explain it, or click me to chat.")
idx += f"""<main><section class="wrap hero"><div>
<span class="chip rv"><i></i>Made in India by Adullam</span>
<h1 class="rv" data-d="100">Software that runs<br><span class="grad">the small business.</span></h1>
<p class="lead rv" data-d="200">Gyms, offices, PGs, hostels and accounting offices. Each app does one job well, works on a phone or a computer, and keeps your money and data in your hands.</p>
<div class="cta rv" data-d="300"><a class="btn" href="#apps" data-say="Scroll down to see all our apps.">Explore the apps</a><a class="btn ghost" href="#" data-open-ai data-say="I can suggest the right app for your business.">Ask the AI guide</a></div>
<div class="stats rv" data-d="400"><div><b>4</b><span>apps ready</span></div><div><b>Android</b><span>+ web versions</span></div><div><b>₹0</b><span>gateway fee on UPI</span></div></div>
</div>{phones(["img/memberdesk/2.webp", "img/staydesk/1.webp", "img/pettydesk/1.webp"])}</section>
{marq}
<section class="wrap" id="apps"><h2 class="rv">Pick your app</h2><p class="sub rv">Hover a card to look closer. Each one has screens, features and a direct download or web link.</p>
<div class="grid">{''.join(card(a, i) for i, a in enumerate(APPS))}</div></section>
<section class="wrap"><h2 class="rv">Up and running in minutes</h2><p class="sub rv">No setup calls, no hardware. Install, add your people, and start.</p>
<div class="how"><div class="step rv" data-say="Every app has a page with a Download for Android button."><b>Download</b><p>Get the app from its page on this site.</p></div>
<div class="step rv" data-d="100" data-say="Android asks once to allow installs from your browser. That is normal."><b>Install</b><p>Allow the install once and tap Install.</p></div>
<div class="step rv" data-d="200" data-say="Sample data lets you look around before adding your own."><b>Set up</b><p>Try the sample, then add your own business.</p></div>
<div class="step rv" data-d="300" data-say="Payments go to your own UPI ID, with no gateway fee."><b>Get paid</b><p>Collect by UPI, cash or bank, with receipts.</p></div></div></section>
<section class="wrap"><div class="step rv" style="padding:30px" data-say="Store versions are coming. Updates from this site keep your data."><h2 style="font-size:28px">Coming to Google Play and the App Store</h2><p class="sub" style="margin:0">For now the Android apps are downloaded straight from this site. Every file is signed by Adullam India Pvt Ltd, so later versions install over the top and keep your data.</p></div></section></main>"""
idx += foot()
open(f"{OUT}/index.html", "w").write(idx)

os.makedirs(f"{OUT}/apps", exist_ok=True)
for a in APPS:
    n = SHOTS[a["id"]]
    shots = "".join(f'<img src="../img/{a["id"]}/{i}.webp" alt="{a["name"]} screen {i}" loading="lazy" data-say="Scroll sideways to see more {E(a["name"])} screens.">' for i in range(1, n + 1))
    feats = "".join(f"<div class='feat rv' data-d='{i*80}' data-say='{E(d)}'><h4>{E(t)}</h4><p>{E(d)}</p></div>" for i, (t, d) in enumerate(a["features"]))
    web = f'<a class="btn ghost" href="{a["web"]}" target="_blank" rel="noopener" data-say="Opens the web version in a new tab. Works on computers and iPhones too.">Open the web app</a>' if a["web"] else ""
    priv = f' · <a href="{a["privacy"]}">Privacy policy</a>' if a["privacy"] else ""
    grad = f"background:linear-gradient(90deg,{a['accent']},var(--c2))"
    if a["file"]:
        main_btn = f'<a class="btn" style="{grad}" href="{dl(a["tag"], a["file"])}" data-say="Downloads {a["file"]} ({a["size"]}). Then open it to install.">Download for Android</a>'
    else:
        main_btn = f'<a class="btn" style="{grad}" href="{a["web"]}" target="_blank" rel="noopener" data-say="Opens {E(a["name"])} in a new tab. Sign in with your work email.">Open {E(a["name"])}</a>'
        web = f'<a class="btn ghost" href="mailto:admin@adullamcorp.com?subject={E(a["name"])}%20demo" data-say="Write to us for a demo or a quote.">Ask for a demo</a>'
    meta_size = f" · {a['size']}" if a["file"] else ""
    extra = ""
    if a.get("coming"):
        extra += '<section class="wrap"><h2 class="rv">Coming next</h2><p class="sub rv">Built one step at a time and tested in our own office first.</p><div class="feats">' + "".join(
            f"<div class='feat rv' data-d='{i*80}' data-say='{E(d)}'><h4>{E(t)}</h4><p>{E(d)}</p></div>" for i, (t, d) in enumerate(a["coming"])) + "</div></section>"
    if a.get("plans"):
        cards = "".join(
            f"<div class='plan rv{' hot' if i == 1 else ''}' data-d='{i*100}' data-say='{E(t)}: {E(d)}'><h4>{E(t)}</h4><p class='price'>{E(pr)}</p><p>{E(d)}</p><ul>" + "".join(f"<li>{E(x)}</li>" for x in xs) + "</ul></div>"
            for i, (t, pr, d, xs) in enumerate(a["plans"]))
        extra += f'<section class="wrap" id="plans"><h2 class="rv">Plans</h2><p class="sub rv">Prices are shared on request while we finish the trial. <a href="mailto:admin@adullamcorp.com?subject={E(a["name"])}%20pricing">Ask for a quote →</a></p><div class="plans">{cards}</div></section>'
    if a.get("services"):
        extra += '<section class="wrap"><h2 class="rv">Services from our team</h2><p class="sub rv">Adullam India is a consulting firm. We can set GSTDesk up for you and help with the GST work itself.</p><div class="feats">' + "".join(
            f"<div class='feat rv' data-d='{i*80}' data-say='{E(d)}'><h4>{E(t)}</h4><p>{E(d)}</p></div>" for i, (t, d) in enumerate(a["services"])) + "</div></section>"
    install = """<section class="wrap install"><h2 class="rv">Install on Android</h2><ol class="steps rv">
<li>Tap <b>Download for Android</b>. If Chrome asks, tap <b>Download anyway</b>.</li>
<li>Open the file. Allow your browser or Files app to <b>install unknown apps</b> when asked.</li>
<li>If Play Protect shows a warning, tap <b>More details</b>, then <b>Install anyway</b>. This appears for any app that is not from Google Play.</li></ol>
<p class="rv"><a href="../install.html">Full install guide and file checks →</a></p></section>""" if a["file"] else """<section class="wrap install"><h2 class="rv">Start using it</h2><ol class="steps rv">
<li>Open <b>""" + E(a["name"]) + """</b> on a computer or phone and sign in with your work email. We send a 6-digit code, no password.</li>
<li>Set up two-step sign-in with Google Authenticator or Microsoft Authenticator. It protects your clients' tax data.</li>
<li>Create your office, add your team, then add your client GSTINs one by one or paste them from Excel.</li>
<li>On a phone, use your browser's <b>Add to Home Screen</b> or <b>Install app</b> to keep it like an app.</li></ol></section>"""
    p = head(f"{a['name']} · {a['tag_line']}", a["summary"], "../", hello=f"This is {a['name']}. Point at a feature and I will explain it.")
    p += f"""<main style="--ac:{a['accent']};--glow:color-mix(in srgb,{a['accent']} 40%,transparent)"><section class="wrap ahero"><div>
<div class="ctitle big rv"><img class="icon" src="../img/{a['id']}/icon.png" alt=""><div><h1>{a['name']}</h1><p class="tl">{a['tag_line']}</p></div></div>
<p class="lead rv" data-d="100" style="margin-top:20px">{a['summary']}</p>
<div class="cta rv" data-d="200">{main_btn}{web}</div>
<p class="meta rv" data-d="300">Version {a['version']}{meta_size} · {a['android']}<br>{a['status']}{priv}</p></div>
{phones([f"../img/{a['id']}/2.webp", f"../img/{a['id']}/1.webp", f"../img/{a['id']}/3.webp"], center=True)}</section>
<section class="wrap"><h2 class="rv">Screens</h2><div class="strip rv">{shots}</div></section>
<section class="wrap"><h2 class="rv">What it does</h2><div class="feats">{feats}</div><p class="who rv"><b>Made for:</b> {a['who']}</p></section>
{extra}{install}</main>"""
    p += foot("../")
    open(f"{OUT}/apps/{a['id']}.html", "w").write(p)

sums = [l.split() for l in open(f"{T}/SHA256SUMS.txt") if l.strip()]
rows = "".join(f"<tr><td>{f}</td><td><code>{h}</code></td></tr>" for h, f in sums)
inst = head("How to install · Adullam Apps", "How to install Adullam apps on an Android phone.", hello="Follow these steps and you will be set up in a minute.")
inst += f"""<main class="wrap doc"><h1 class="rv">How to install an app from this site</h1>
<p class="lead rv">Our apps are not on Google Play yet, so Android treats them like any app downloaded from a website. That only means a few extra taps.</p>
<h2 class="rv">On an Android phone</h2><ol class="steps rv">
<li>Open this site in Chrome on the phone and tap <b>Download for Android</b> on the app's page.</li>
<li>Chrome may say the file can be harmful, because it is an app file. Tap <b>Download anyway</b>.</li>
<li>Tap <b>Open</b> when the download finishes (or find it in Files, under Downloads).</li>
<li>The first time, Android asks you to allow Chrome or Files to <b>install unknown apps</b>. Turn it on, go back and tap <b>Install</b>.</li>
<li>Google Play Protect may say the app is from an unknown developer or suggest a scan. Tap <b>More details</b>, then <b>Install anyway</b>, or let it scan and then install.</li>
<li>After installing, you can switch the <b>install unknown apps</b> setting off again.</li></ol>
<h2 class="rv">Updating</h2><p class="rv">Download the new version from the same page and install it over the old one. Your data stays. Every app here is signed with the same Adullam India Pvt Ltd key, which is what lets updates install in place.</p>
<h2 class="rv">iPhone and computers</h2><p class="rv">iPhones cannot install these files. Where an app has a web version, open it in Safari or any browser instead; on iPhone you can tap Share, then <b>Add to Home Screen</b>.</p>
<h2 class="rv">Check a file (optional)</h2><p class="rv">These SHA-256 fingerprints let you confirm a download was not changed.</p>
<table class="sums rv"><tr><th>File</th><th>SHA-256</th></tr>{rows}</table>
<p class="meta">Signing certificate: CN=Adullam India Pvt Ltd · SHA-256 A6:C7:5F:2E:9E:56:EE:2F:73:BD:8F:DD:B5:A4:8E:3F:34:16:2B:A9:C5:6E:B1:66:2B:89:6C:AE:73:01:81:0C</p></main>"""
inst += foot()
open(f"{OUT}/install.html", "w").write(inst)
for f in ("style.css", "site.js"):
    open(f"{OUT}/{f}", "w").write(open(f"{T}/{f}").read())
print("built")

# Privacy policies for apps whose data stays on the phone
PRIV = {
 "staydesk": ("StayDesk", [
  ("What the app stores", "Your properties, rooms and beds, and the details you type about residents and tenants: names, phone numbers, guardian contacts, rent, deposits, payments, complaints, visitors, staff and leases. All of it is saved only on your phone, in the app's own storage."),
  ("What we receive", "Nothing. This version has no account, no cloud and no ads. We do not collect analytics or crash reports, and we cannot see your data."),
  ("Your residents' data", "You are responsible for the personal data you record about residents, tenants, guardians, visitors and staff. Record only what you need, tell them you keep it, and delete it when they leave and you no longer need it."),
  ("Sharing", "Receipts, invoices, agreements and reports leave the phone only when you tap Share, WhatsApp or Call. WhatsApp messages are sent by your own WhatsApp, not by us."),
  ("App lock", "Turn on App lock in More to ask for a PIN when the app opens. Only a salted hash of the PIN is stored."),
  ("Backups", "Android cloud backup is turned off for StayDesk, so your data is not copied to Google Drive. Export to Excel regularly. If you uninstall the app or clear its data, your records are deleted for good."),
 ]),
}
os.makedirs(f"{OUT}/privacy", exist_ok=True)
for pid, (pname, secs) in PRIV.items():
    body = "".join(f"<h2 style='font-size:22px;margin-top:28px'>{E(t)}</h2><p class='sub' style='margin:6px 0 0'>{E(d)}</p>" for t, d in secs)
    p = head(f"{pname} privacy policy · Adullam Apps", f"How {pname} handles your data.", "../", hello=f"This is the {pname} privacy policy.")
    p += f"""<main><section class="wrap" style="max-width:780px;padding-top:40px"><h1>{pname} privacy policy</h1>
<p class="meta">Adullam India Pvt Ltd · Last updated 17 December 2026</p>{body}
<h2 style='font-size:22px;margin-top:28px'>Children</h2><p class='sub' style='margin:6px 0 0'>{pname} is a business tool and is not meant for children.</p>
<h2 style='font-size:22px;margin-top:28px'>Changes and contact</h2><p class='sub' style='margin:6px 0 0'>If a later version adds sign-in or cloud sync, this page will be updated before that version is released. Questions or requests: <a href="mailto:admin@adullamcorp.com">admin@adullamcorp.com</a>.</p>
<p style="margin-top:28px"><a href="../apps/{pid}.html">← Back to {pname}</a></p></section></main>"""
    p += foot("../")
    open(f"{OUT}/privacy/{pid}.html", "w").write(p)
