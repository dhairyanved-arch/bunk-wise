# Bunk Wise

**Open the app: <https://dhairyanved-arch.github.io/bunk-wise/>**

A free attendance, expenses, assignments and SGPA tracker for students. It tells you how many classes you can still miss and stay above your attendance target.

- **No account, no server.** Everything you enter is stored in your own browser and is never uploaded, unless you choose the optional AI timetable import, which sends the pictures you pick to the AI provider you choose.
- **One file.** The whole app is a single self-contained HTML file. It works offline once opened.
- **Installable.** Add it to your phone's Home Screen or install it on a computer.

| Home | Attendance | Expenses | Assignments | Pointer |
| --- | --- | --- | --- | --- |
| ![Home page](docs/screenshots/home.png) | ![Attendance](docs/screenshots/attendance.png) | ![Expenses](docs/screenshots/expenses.png) | ![Assignments](docs/screenshots/assignments.png) | ![Pointer](docs/screenshots/pointer.png) |

The pictures show the app's built-in sample data (Settings, then **Try with sample data**). The Pointer picture uses made-up marks.

## What it does

| Part | What you get |
| --- | --- |
| **Attendance** | Mark each class present, absent or cancelled. Per-subject percentages, a target (for example 75%), and exactly how many classes you can still skip ("safe bunks"). Holidays and exam weeks are handled. |
| **Expenses** | Log what you spend, set a monthly budget, see where it goes. |
| **Assignments** | Everything that is due, soonest first, with a reminder on the day. |
| **Pointer** | An unofficial SGPA calculator for first year at DJSCE: your expected SGPA, the marks you need for each grade, and a plan for a target. Other colleges can add their own subjects. |
| **Home** | A summary of all four, plus a month calendar that marks attendance, assignments and spending on each day. |
| **Backup** | Save one file, or copy a link, to restore everything on another device. A weekly reminder nudges you to back up. |
| **First-run guide** | A short welcome, a step-by-step setup wizard (semester dates, subjects, weekly timetable, holidays) and a "Getting started" checklist. |

Light and dark mode, and text sizes, are built in.

## Try it

Open <https://dhairyanved-arch.github.io/bunk-wise/> on your phone or computer. On an iPhone, use Safari, tap Share, then **Add to Home Screen**, and always open it from there.

To keep a copy on a computer instead, download [`site/index.html`](site/index.html) and double-click it. The whole app is in that one file.

To run the installable version locally (this one uses a service worker, so it needs a web address, not a file):

```bash
python3 -m http.server --directory site 8000
```

Then open <http://localhost:8000>.

## Build it

You need Python 3.9 or newer. The icon step also needs Pillow (`pip install pillow`).

```bash
python3 tools/build.py        # writes dist/Bunk_Wise.html
python3 tools/make_site.py    # writes site/ (the folder you upload to a host)
```

How it works: `source/Bunk_Wise_base.html` is the starting app. Each file in `tools/` makes a set of exact-text replacements to it (the setup wizard, assignments, the Home page, the first-run guide, the visual layer, the Pointer section). If a replacement stops matching, the build stops and says which one, so nothing changes silently.

| File | Job |
| --- | --- |
| `tools/build.py` | Runs the patches in order and writes the final file |
| `tools/public_patch.py` | Blank version: setup wizard, restore screen, backup guide |
| `tools/as_patch.py` | Assignments section and reminders |
| `tools/home_patch.py` | Home page, calendar, test-run sample data |
| `tools/start_patch.py` | Welcome page and Getting started checklist |
| `tools/hv_patch.py` | Look and feel, colours, chart styling |
| `tools/pt_patch.py` | Pointer section (SGPA calculator) |
| `tools/make_site.py` | Web manifest, offline service worker, icons, headers |

## Deploy

The app is hosted on GitHub Pages. See [docs/DEPLOY.md](docs/DEPLOY.md) for how to publish an update.

## Things to know

- **Pointer is unofficial.** The subjects, credits and marks can differ from yours, and the Semester II lists are a best guess. Check them against your own grade card. The idea comes from [Pointer by Dhruvin Bhuptani](https://djscepointer.github.io/); the code here is written separately.
- **Data lives in the browser at one web address.** If the address changes, people's data stays behind at the old one. Pick the address once and keep it.
- **iPhone:** the Home Screen app and Safari keep separate storage, and Safari can clear data for sites not opened for about a week. People should add it to the Home Screen and keep a backup. Needs iOS 16.4 or newer for notifications-related features.
- **Reminders** only appear while the app is open. Phones cannot alert while a web app is closed.
- One small animation helper is loaded from a public CDN (jsDelivr) when you are online. The app works without it.
- Tested in Chromium at phone and desktop sizes. It has not been tested on a real iPhone or in Safari yet.
