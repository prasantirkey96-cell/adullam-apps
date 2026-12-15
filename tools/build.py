import json, html, os
import pathlib; OUT = str(pathlib.Path(__file__).resolve().parent.parent)
REPO = "https://github.com/prasantirkey96-cell/adullam-apps"
def dl(tag, f): return f"{REPO}/releases/download/{tag}/{f}"
APPS = [
 dict(id="memberdesk", name="MemberDesk", accent="#0D6E5D", soft="#E8FFF5",
  tag_line="Gyms, coaches and class studios",
  summary="Members, plans, session packs, dues, QR check-in and WhatsApp reminders for gyms, personal trainers, yoga, dance and other class businesses.",
  version="1.3.0", apk_label="ver1.3", tag="memberdesk-v1.3.0", file="MemberDesk-Setup-ver1.3.apk", size="73 MB",
  web="https://member-desk.netlify.app", privacy="https://member-desk.netlify.app/privacy.html",
  status="Cloud sync, owner and member apps", android="Android 7.0 or newer, all phones",
  features=[("Members and plans","Monthly, quarterly, yearly or custom plans, plus session packs that count down with each visit."),
            ("Dues and UPI","Part payments, discounts and receipts. Payment links go to your own UPI ID, with no gateway fee."),
            ("WhatsApp reminders","One tap to remind people about expiring plans, dues, missed visits and birthdays."),
            ("QR check-in","Members scan the QR at the door. Streaks and visit history keep them coming back."),
            ("Member app","Members sign in with an email code to see their plan, sessions left and dues."),
            ("Web dashboard","Use it on a phone or a computer. Data is stored in India (Mumbai).")],
  who="Gym owners, personal trainers, yoga, Zumba and dance studios, martial arts academies."),
 dict(id="pettydesk", name="PettyDesk", accent="#B86E00", soft="#FFF9ED",
  tag_line="Office petty cash, without the notebook",
  summary="A monthly team budget, bills split between colleagues, approvals and pay-backs by UPI, for small offices, shops and site teams.",
  version="1.3.4", apk_label="ver1.3.4", tag="pettydesk-v1.3.4", file="PettyDesk-Setup-ver1.3.4.apk", size="22 MB",
  web="https://pettydesk.netlify.app", privacy=None,
  status="Cloud sync with email sign-in", android="Android 7.0 or newer, 64-bit phones",
  features=[("Monthly team budget","Set the budget and the cycle start date. Everyone sees what is left for them."),
            ("Split a bill","One person pays for a few colleagues. The bill is split over their budgets, equally or by custom amounts."),
            ("Pay back by UPI","The admin sees who is owed, opens their UPI app or shows a QR, and the employee confirms it was received."),
            ("Admin PIN","Paying, approving and deleting need the admin PIN."),
            ("Bills and reports","Bill photos, a change log, and PDF or Excel reports for the accounts team."),
            ("Phone and web","Sign in with an email code on a phone or a computer.")],
  who="Office admins, employees and small vendors."),
 dict(id="staydesk", name="StayDesk", accent="#0B3D7A", soft="#EAF4FF",
  tag_line="PGs, hostels, rentals and apartments",
  summary="Beds, rent, deposits, complaints and reminders in one calm place, with rent going straight to your own UPI. One app with four modes, each with its own home screen.",
  version="1.2.0", apk_label="ver1.2", tag="staydesk-v1.2.0", file="StayDesk-Setup-ver1.2.apk", size="21 MB",
  web=None, privacy=None,
  status="Early version: data stays on the phone", android="Android 7.0 or newer, 64-bit phones",
  features=[("Four modes","PG and co-living, hostels, rentals and apartment buildings, each with its own colours and home screen."),
            ("Rooms and beds","See every bed at a glance, who is in it and whether rent is paid."),
            ("Rent and dues","Monthly rent is raised for you. Collect by UPI QR, cash or bank and send WhatsApp receipts."),
            ("Leases and bookings","Lease agreements with yearly rise, PDF invoices, bed holds and advance payments."),
            ("Daily running","Complaints, visitor log, staff and salaries, electricity split and move-out settlement."),
            ("Money at a glance","Six-month trend, expenses, deposits held and Excel export.")],
  who="PG and co-living owners, hostel wardens, landlords and apartment owners."),
]
SHOTS = {"memberdesk":5,"pettydesk":4,"staydesk":5}
CSS = open(f"{OUT}/tools/style.css").read()

def head(title, desc, depth=""):
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="{depth}img/favicon.png"><link rel="stylesheet" href="{depth}style.css"></head><body>
<header class="top"><div class="wrap row"><a class="brand" href="{depth}index.html"><span class="mark">A</span>Adullam Apps</a>
<nav><a href="{depth}index.html#apps">Apps</a><a href="{depth}install.html">How to install</a><a href="{depth}index.html#contact">Contact</a></nav></div></header>"""
FOOT = lambda depth="": f"""<footer class="foot" id="contact"><div class="wrap row"><div><b>Adullam India Pvt Ltd</b><br>Apps for small businesses in India.</div>
<div>Questions or a demo: <a href="mailto:admin@adullamcorp.com">admin@adullamcorp.com</a><br><a href="{depth}install.html">How to install an APK</a></div></div></footer></body></html>"""

def card(a):
    return f"""<a class="card" href="apps/{a['id']}.html" style="--ac:{a['accent']};--soft:{a['soft']}">
<div class="shot"><img src="img/{a['id']}/1.webp" alt="{a['name']} home screen" loading="lazy"></div>
<div class="cbody"><div class="ctitle"><img class="icon" src="img/{a['id']}/icon.png" alt=""><div><h3>{a['name']}</h3><p class="tl">{a['tag_line']}</p></div></div>
<p>{a['summary']}</p><span class="more">Version {a['version']} · Details and download →</span></div></a>"""

idx = head("Adullam Apps · Simple apps for small businesses", "Download MemberDesk, PettyDesk and StayDesk, simple Android and web apps for small businesses in India.")
idx += f"""<main><section class="hero wrap"><p class="eyebrow">Made in India</p><h1>Simple apps for the businesses<br>that run our neighbourhoods.</h1>
<p class="lead">Gyms, offices, PGs and hostels. Each app does one job well, works on any Android phone, and keeps money going straight to your own UPI.</p>
<div class="cta"><a class="btn" href="#apps">See the apps</a><a class="btn ghost" href="install.html">How to install</a></div></section>
<section class="wrap" id="apps"><div class="grid">{''.join(card(a) for a in APPS)}</div></section>
<section class="wrap note"><h2>Coming to Google Play and the App Store</h2><p>For now the Android apps are downloaded straight from this site. Every file is signed by Adullam India Pvt Ltd, so later versions install over the top and keep your data. Store versions will follow.</p></section></main>"""
idx += FOOT()
open(f"{OUT}/index.html","w").write(idx)

os.makedirs(f"{OUT}/apps", exist_ok=True)
for a in APPS:
    shots = "".join(f'<img src="../img/{a["id"]}/{i}.webp" alt="{a["name"]} screen {i}" loading="lazy">' for i in range(1,SHOTS[a["id"]]+1))
    feats = "".join(f"<div class='feat'><h4>{html.escape(t)}</h4><p>{html.escape(d)}</p></div>" for t,d in a["features"])
    web = f'<a class="btn ghost" href="{a["web"]}" target="_blank" rel="noopener">Open the web app</a>' if a["web"] else ""
    priv = f' · <a href="{a["privacy"]}">Privacy policy</a>' if a["privacy"] else ""
    p = head(f"{a['name']} · {a['tag_line']}", a["summary"], "../")
    p += f"""<main style="--ac:{a['accent']};--soft:{a['soft']}"><section class="apphero"><div class="wrap ahero">
<div><div class="ctitle big"><img class="icon" src="../img/{a['id']}/icon.png" alt=""><div><h1>{a['name']}</h1><p class="tl">{a['tag_line']}</p></div></div>
<p class="lead">{a['summary']}</p>
<div class="cta"><a class="btn" href="{dl(a['tag'],a['file'])}">Download for Android</a>{web}</div>
<p class="meta">Version {a['version']} · {a['size']} · {a['android']}<br>{a['status']}{priv}</p></div>
<div class="phone"><img src="../img/{a['id']}/1.webp" alt="{a['name']} home screen"></div></div></section>
<section class="wrap"><h2>Screens</h2><div class="strip">{shots}</div></section>
<section class="wrap"><h2>What it does</h2><div class="feats">{feats}</div><p class="who"><b>Made for:</b> {a['who']}</p></section>
<section class="wrap install"><h2>Install on Android</h2><ol>
<li>Tap <b>Download for Android</b>. If Chrome asks, tap <b>Download anyway</b>.</li>
<li>Open the file. Allow your browser or Files app to <b>install unknown apps</b> when asked.</li>
<li>If Play Protect shows a warning, tap <b>More details</b>, then <b>Install anyway</b>. This appears for any app that is not from Google Play.</li></ol>
<p><a href="../install.html">Full install guide and file checks →</a></p></section></main>"""
    p += FOOT("../")
    open(f"{OUT}/apps/{a['id']}.html","w").write(p)

sums = open(f"{OUT}/tools/SHA256SUMS.txt").read().split("\n")
rows = "".join(f"<tr><td>{s.split()[1]}</td><td><code>{s.split()[0]}</code></td></tr>" for s in sums if s.strip())
inst = head("How to install · Adullam Apps", "How to install Adullam apps on an Android phone.")
inst += f"""<main class="wrap doc"><h1>How to install an app from this site</h1>
<p class="lead">Our apps are not on Google Play yet, so Android treats them like any app downloaded from a website. That only means a few extra taps.</p>
<h2>On an Android phone</h2><ol>
<li>Open this site in Chrome on the phone and tap <b>Download for Android</b> on the app's page.</li>
<li>Chrome may say the file can be harmful, because it is an app file. Tap <b>Download anyway</b>.</li>
<li>Tap <b>Open</b> when the download finishes (or find it in Files, under Downloads).</li>
<li>The first time, Android asks you to allow Chrome or Files to <b>install unknown apps</b>. Turn it on, go back and tap <b>Install</b>.</li>
<li>Google Play Protect may say the app is from an unknown developer or suggest a scan. Tap <b>More details</b>, then <b>Install anyway</b>, or let it scan and then install.</li>
<li>After installing, you can switch the <b>install unknown apps</b> setting off again.</li></ol>
<h2>Updating</h2><p>Download the new version from the same page and install it over the old one. Your data stays. Every app here is signed with the same Adullam India Pvt Ltd key, which is what lets updates install in place.</p>
<h2>iPhone and computers</h2><p>iPhones cannot install these files. Where an app has a web version, open it in Safari or any browser instead; on iPhone you can tap Share, then <b>Add to Home Screen</b>.</p>
<h2>Check a file (optional)</h2><p>These SHA-256 fingerprints let you confirm a download was not changed.</p>
<table class="sums"><tr><th>File</th><th>SHA-256</th></tr>{rows}</table>
<p class="meta">Signing certificate: CN=Adullam India Pvt Ltd · SHA-256 A6:C7:5F:2E:9E:56:EE:2F:73:BD:8F:DD:B5:A4:8E:3F:34:16:2B:A9:C5:6E:B1:66:2B:89:6C:AE:73:01:81:0C</p></main>"""
inst += FOOT()
open(f"{OUT}/install.html","w").write(inst)
open(f"{OUT}/style.css","w").write(CSS)
