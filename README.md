# Adullam Apps

**Live site:** https://prasantirkey96-cell.github.io/adullamapps/

The official showcase and download site for apps by **Adullam India Pvt Ltd**: simple Android and web apps for small businesses in India. Each app does one job well, works on any Android phone, and sends payments straight to the owner's own UPI ID.

| App | For | Version | Web app |
|---|---|---|---|
| **MemberDesk** | Gyms, personal trainers, yoga, dance and class studios: members, plans, session packs, dues, QR check-in, WhatsApp reminders | 1.5.0 | [member-desk.netlify.app](https://member-desk.netlify.app) |
| **PettyDesk** | Office petty cash: monthly team budget, split bills, approvals, UPI pay-backs, PDF/Excel reports | 1.5.0 | [pettydesk.netlify.app](https://pettydesk.netlify.app) |
| **StayDesk** | PGs, hostels, rentals and apartments: beds, rent, deposits, leases, bookings, complaints | 1.3.0 | Android only for now |
| **GSTDesk** | Accounting offices with many GSTINs: client GSTINs grouped by PAN, filing type, LUT alerts, due dates, team roles, two-step sign-in | 1.2.0 | [gstdesk.adullam.workers.dev](https://gstdesk.adullam.workers.dev) (web only for now) |

## What is in this repo
- `index.html`, `apps/`, `install.html`: the site (plain HTML, CSS and JS, served by GitHub Pages from `main`).
- `downloads/`: the signed Android APKs and their SHA-256 fingerprints.
- `site.js`: animations and the **Adullam AI guide**, a glowing orb that follows the cursor, explains what you point at, and answers questions. Its chat calls `https://adullam-whatsapp-crm.onrender.com/site-chat` (Claude), and falls back to built-in answers if that server is asleep.
- `img/`: Adullam logo, app icons and screenshots.
- `tools/`: the generator. App details live in `tools/apps_data.py`.

## Signing
Every APK is signed with the Adullam India Pvt Ltd release key (certificate SHA-256 `A6:C7:5F:2E:...:81:0C`), so new versions install over old ones and keep data. The key is kept privately and is never committed here.

## Releasing a new app version
1. Sign the APK with the release key, put it in `downloads/` (remove the old one) and update `downloads/SHA256SUMS.txt` and `tools/SHA256SUMS.txt`.
2. Update the version, file name and size in `tools/apps_data.py`.
3. Run `python3 tools/build.py`, commit and push. Pages updates in a minute or two.
4. Update `knowledge/apps.md` in the adullam-whatsapp-crm repo so the AI guide knows the new version.

Contact: admin@adullamcorp.com
