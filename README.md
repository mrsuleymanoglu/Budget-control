# Budget Control

A free, phone-first budget tracker that works in the browser — no login, no App Store, no account needed.

Open it, then on iPhone tap **Share > Add to Home Screen** to install it like an app. Your entries are saved on your own phone (local storage) and stay there when you close, reopen or restart the phone.

## What it does

- Enter money in and out in one place — it spreads amounts to the right category automatically
- Budget by pay cycle, not calendar month (payday to the day before the next payday)
- Safe-to-spend: reserves bills due before the next payday, so you only see what's really spendable
- Tabs: Overview, Add, Activity, Payments, Instalments, Savings
- Instalment plans with monthly amounts, due dates and progress
- Savings goal tracker with milestones

## Use it

Live site (GitHub Pages): https://mrsuleymanoglu.github.io/Budget-control/ (note the capital B — the lowercase link does not work)

Or open `index.html` directly in a browser.

## Android app (APK)

The same app as an installable Android app — no login, no Play Store, and no permissions needed to open it. Every push to `index.html` rebuilds it automatically.

Download the latest APK from the **latest** release: https://github.com/mrsuleymanoglu/Budget-control/releases/tag/latest

On your phone: download `budget-app.apk`, open it, and allow installing from your browser if Android asks. Your entries are saved on your own phone, exactly like the web version.

The Android wrapper lives in `android/` (a WebView showing the bundled `index.html`) and is built by `.github/workflows/build-apk.yml`.
