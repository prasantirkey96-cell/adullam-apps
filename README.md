# Adullam Apps

Public showcase and download site for apps by Adullam India Pvt Ltd: MemberDesk, PettyDesk and StayDesk.

- The site is plain HTML/CSS (no build step to serve it). It can be served by GitHub Pages from this repo, or dropped on Netlify.
- APK files are not in the repo. They are attached to GitHub Releases (one release per app version, tag like `staydesk-v1.2.0`), and the site links to them.
- Every APK is signed with the Adullam India Pvt Ltd release key (certificate SHA-256 `A6:C7:5F:2E:...:81:0C`). The key is kept privately, never in this repo.

## Updating an app
1. Sign the new APK with the release key and attach it to a new Release.
2. Update the version, tag, file name and size for that app in `tools/build.py`, and its line in `tools/SHA256SUMS.txt`.
3. Run `python3 tools/build.py` and commit.
