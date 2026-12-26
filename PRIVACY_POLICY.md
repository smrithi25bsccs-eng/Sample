# KindnessKarma — Privacy Policy

**Version:** 1.0.4 (Latest)
**Effective Date:** 23 December 2026
**Last Updated:** 23 December 2026
**Applies to:** KindnessKarma website (`http://127.0.0.1:8000` / local deployment), the KindnessKarma Android app (`com.kindnesskarma.app`, v1.0.4+), and all related services.

---

## 1. Introduction

KindnessKarma ("we", "our", "us") is a social impact platform that helps people build a daily habit of kindness through challenges, activity tracking, Karma Points, a community feed, and an interactive world kindness map.

We respect your privacy. This policy explains **what information we collect, why we collect it, how we protect it, what we share, and what choices you have**. By creating an account or using the KindnessKarma Android app, you agree to this Privacy Policy. If you do not agree, you may decline at first launch or delete your account (Section 9).

---

## 2. Information We Collect

### 2.1 Information you provide when you register
- **Full name**, **username**, **email address**
- **Password** — stored only as a secure salted hash using Django's built-in authentication. We never store or see your plain-text password.

### 2.2 Information you provide while using the app
- **Profile details (optional):** bio, profile picture/avatar, city, country.
- **Kindness challenge completions:** challenge, optional written reflection, completion date, Karma Points awarded.
- **Kindness activity log entries:** title, description, category, date, optional location name, optional approximate coordinates.
- **Community posts:** title, story, category, optional location name, likes, comments.
- **Map location (optional and approximate only):** latitude/longitude you choose. **We never ask for, store, or publish your street address, house number, or precise personal location.**

### 2.3 Automatically collected technical information
- Standard server request data such as IP address, browser/app type, and timestamps, used only for security, debugging, and operating the service.
- Session cookies required to keep you logged in (Section 6).

### 2.4 What we do NOT collect
- We do **not** sell your personal data.
- We do **not** collect precise GPS background location.
- We do **not** record calls, messages, contacts, photos (except an avatar you explicitly upload), or files from your device.
- We do **not** run third-party advertising or behavioural tracking SDKs in the Android app.

---

## 3. How We Use Your Information

Only to: create and maintain your account; show your dashboard, daily challenge, Karma Points, level, badges, and progress; save your challenge completions and kindness history; display your voluntarily shared acts on the map and community feed; award Karma Points and prevent duplicate rewards; enable likes and comments; and keep the service secure. We never use your reflections or stories for automated profiling or advertising.

---

## 4. Privacy Protection Built Into the App (v1.0.4)

The Android app includes active on-device privacy controls, configurable from the 🛡️ **Privacy & Security** screen:

1. **App Lock (device PIN / pattern / biometric):** By default, reopening the app requires your device credential so others cannot view your kindness data on a shared phone. Uses Android's `BiometricPrompt` / `KeyguardManager` — the app never sees or stores your PIN or biometric data.
2. **Screenshot & Recent-Apps protection:** `FLAG_SECURE` blocks screenshots, screen recording, and preview thumbnails in the recent-apps switcher (enabled by default).
3. **Clear session & browsing data:** One tap (or automatically when leaving the app, if enabled) clears the WebView session cookies, cache, form data, and local storage — signing you out locally without deleting your server account.
4. **Hardened WebView:** File/content access, geolocation, password saving, and form-data autofill are disabled; third-party cookies are rejected; mixed/unsafe content is blocked; external links ask before opening in your browser.
5. **Consent gate:** The latest Privacy Policy is shown on first install/launch and whenever the policy version changes; declining closes the app.
6. **Local storage minimization:** Only your configured server URL, accepted policy version, and privacy toggle settings are stored in `SharedPreferences`.

### Server-side protection
- Passwords hashed with Django's secure hashers; CSRF, login-required views, and object ownership checks.
- Privacy response headers on every page: `Permissions-Policy: geolocation=(), camera=(), microphone=()`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, and `Cache-Control: private, no-store` for signed-in pages.
- Only essential Django session/CSRF cookies — no advertising or analytics cookies.

**Retention:** We keep your account and activity data while your account is active. Delete individual activities anytime, or request full account deletion (Section 9).

---

## 5. Sharing and Public Visibility

| Content | Visibility |
|---|---|
| Username and profile display name | Visible on community posts, comments, leaderboard, and map markers you share |
| Community stories, likes, comments | Public to all users of the community page |
| World map markers (only if you opt in / add a location) | Public, showing approximate location, title, category, description, username |
| Email, password, private profile fields | **Never public** |

We do not sell, rent, or trade your personal information. Disclosure occurs only if required by law or to protect user safety.

---

## 6. Cookies and Third-Party Services

Essential cookies only: Django `sessionid` and `csrftoken`. The web app loads Bootstrap 5, Font Awesome, Chart.js, Leaflet.js, Google Fonts, and OpenStreetMap tiles from public CDNs; these providers may receive standard technical data such as IP address when resources load, but never your password or private account data from us.

---

## 7. Location Privacy

Location is **100% optional**. You can use every feature without adding a location. If you choose to add one, we ask only for a city/place name or an approximate map point. **Never enter your home address.** The Android app does not request `ACCESS_FINE_LOCATION` or `ACCESS_COARSE_LOCATION`; it requires only `INTERNET` and `ACCESS_NETWORK_STATE`.

---

## 8. Android App Specifics

- Package: `com.kindnesskarma.app` (WebView client for the KindnessKarma Django server).
- Connect to the server URL shown on first launch or set in ⚙️ settings.
- Shows this Privacy Policy and asks for consent on first install/launch and on version changes.
- Stores only: server URL, accepted policy version, and privacy toggle settings.
- Does not access contacts, call logs, SMS, camera, microphone, storage, or precise GPS.
- External links open in your device browser only after confirmation.

---

## 9. Your Rights and Choices

Access and edit your profile (*My Profile → Edit Profile*); edit or delete your activities (*My Activities*); toggle "Show on the community kindness map" or clear location; log out; use the in-app **Privacy & Security** controls; decline the policy at first launch; or contact us to request full account and data deletion.

---

## 10. Children's Privacy

KindnessKarma does not knowingly collect personal information from children under 13 without parental consent. Contact us and we will remove it promptly.

---

## 11. Changes to This Policy

When updated, the version number and effective date change, and the Android app displays the new policy for fresh consent. Current latest version: **1.0.4 — Effective 23 December 2026**.

---

## 12. Contact Us

- **Email:** privacy@kindnesskarma.app *(replace with your deployed support email before public release)*
- **In-app:** 🛡️ Privacy & Security → View Privacy Policy
- **Web:** `/privacy/` on your KindnessKarma server

---

*"Small Acts, Big Impact." — We protect your privacy while we spread kindness.*
