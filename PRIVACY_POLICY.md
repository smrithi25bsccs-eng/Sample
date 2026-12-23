# KindnessKarma — Privacy Policy

**Version:** 1.0.1 (Latest)
**Effective Date:** 23 December 2026
**Last Updated:** 23 December 2026
**Applies to:** KindnessKarma website (`http://127.0.0.1:8000` / local deployment), the KindnessKarma Android app (`com.kindnesskarma.app`), and all related services.

---

## 1. Introduction

KindnessKarma ("we", "our", "us") is a social impact platform that helps people build a daily habit of kindness through challenges, activity tracking, Karma Points, a community feed, and an interactive world kindness map.

We respect your privacy. This policy explains **what information we collect, why we collect it, how we store and protect it, what we share, and what choices you have**. It is written in plain language so you can understand it easily.

By creating an account or using the KindnessKarma Android app, you agree to this Privacy Policy. If you do not agree, you may stop using the service and delete your account (see Section 9).

---

## 2. Information We Collect

### 2.1 Information you provide when you register
- **Full name**
- **Username**
- **Email address**
- **Password** — stored only as a secure salted hash using Django's built-in authentication. We never store or see your plain-text password.

### 2.2 Information you provide while using the app
- **Profile details (optional):** bio, profile picture/avatar, city, country.
- **Kindness challenge completions:** the challenge you completed, your optional written reflection, completion date, and Karma Points awarded.
- **Kindness activity log entries:** title, description, category, activity date, optional location name, and optional approximate coordinates.
- **Community posts:** title, story, category, optional location name, likes, and comments.
- **Map location (optional and approximate only):** if you choose to place an act on the world kindness map, we store the latitude/longitude you select or enter. **We only display approximate city/area-level locations. We do not ask for, store, or publish your street address, house number, or precise personal location.**

### 2.3 Automatically collected technical information
- Standard server request data such as IP address, browser/app type, and timestamps, used only for security, debugging, and operating the service.
- Session cookies required to keep you logged in (see Section 6).

### 2.4 What we do NOT collect
- We do **not** sell your personal data.
- We do **not** collect precise GPS background location.
- We do **not** record calls, messages, contacts, photos (except an avatar you explicitly upload), or files from your device.
- We do **not** run third-party advertising or behavioural tracking SDKs in the Android app.

---

## 3. How We Use Your Information

We use your information only to:
1. Create and maintain your account and authenticate you.
2. Show your personalized dashboard, daily challenge, Karma Points, level, badges, and progress.
3. Save your challenge completions and kindness activity history.
4. Display your voluntarily shared acts on the global kindness map and community feed.
5. Award Karma Points and prevent duplicate rewards for the same challenge.
6. Allow you to like and comment on community stories.
7. Improve the app, fix bugs, and keep the service secure.

We never use your kindness reflections or stories for automated profiling or advertising.

---

## 4. How We Store and Protect Your Data

- Data is stored in a **SQLite database** on the server hosting KindnessKarma, with uploaded avatars in the server's `media/` directory.
- Passwords are hashed with Django's secure password hashers (PBKDF2 / Argon2 family depending on configuration).
- Django's CSRF protection, session authentication, and permission checks protect your account and entries. Only you can edit or delete your own activities and profile.
- The Android app does **not** store your account data locally beyond a session cookie inside the WebView and two small preference values: the server URL you configured and your Privacy Policy acceptance version.
- Access to the server should be restricted to authorized administrators. In production, deploy behind HTTPS and keep the secret key and database private.

**Retention:** We keep your account and activity data while your account is active. You can delete individual activities at any time, or request full account deletion (Section 9).

---

## 5. Sharing and Public Visibility

KindnessKarma is a community platform, so some content is intentionally visible to others:

| Content | Visibility |
|---|---|
| Username and profile display name | Visible on community posts, comments, leaderboard, and map markers you share |
| Community stories, likes, comments | Public to all users and visitors of the community page |
| World map markers (only if you opt in / add a location) | Public, showing approximate location, title, category, description, and username |
| Email, password, private profile fields | **Never public** |

We do not sell, rent, or trade your personal information. We do not share your data with advertisers. We may disclose information only if required by law or to protect the safety and rights of users.

---

## 6. Cookies and Third-Party Services

### Cookies
We use Django's essential session cookie (`sessionid`) to keep you signed in, and a CSRF cookie (`csrftoken`) for security. These are strictly necessary. We do not use advertising or analytics cookies.

### Third-party resources used by the web app
- **Bootstrap 5 / Font Awesome / Chart.js / Leaflet.js** loaded from public CDNs (jsDelivr, cdnjs, unpkg) and **Google Fonts** (Nunito, Lora).
- **OpenStreetMap** map tiles (© OpenStreetMap contributors) for the world kindness map.

When your browser or the Android WebView loads these resources, the respective providers may receive standard technical data such as your IP address. These services do not receive your KindnessKarma password or private account data from us.

---

## 7. Location Privacy

Location on KindnessKarma is **100% optional**.

- You can use every feature without adding a location.
- If you choose to add a location, we ask only for a city/place name and/or an approximate point clicked on a map.
- **Never enter your home address or sensitive personal location.** The map is designed for city/area-level kindness contributions only.
- The Android app does not request Android's `ACCESS_FINE_LOCATION` or `ACCESS_COARSE_LOCATION` permissions. It only requires `INTERNET` and `ACCESS_NETWORK_STATE` to connect to the server.

---

## 8. Android App Specifics

The KindnessKarma Android app (`com.kindnesskarma.app`) is a WebView client for the Django server:
- It connects to the server URL shown during first launch (or set by you in ⚙️ settings).
- It shows this Privacy Policy and asks for your consent **on first install/launch**, and again whenever the policy version changes.
- It stores only: your chosen server URL and the accepted privacy policy version in `SharedPreferences`.
- It does not access your contacts, call logs, SMS, microphone, camera, storage, or precise GPS.
- External links outside the server host open in your device browser.

---

## 9. Your Rights and Choices

You can:
- **Access and edit your profile** at any time via *My Profile → Edit Profile*.
- **Edit or delete your own activity entries** via *My Activities*.
- **Change your location visibility** by editing your activity and toggling "Show on the community kindness map" or clearing the location.
- **Log out** at any time.
- **Request account and data deletion** by contacting the app administrator using the contact details below. We will delete your account and associated records upon verification.
- **Decline the Privacy Policy** during Android first launch — the app will close and no app data is used.

---

## 10. Children's Privacy

KindnessKarma is intended for general audiences. We do not knowingly collect personal information from children under 13 without parental consent. If you believe a child under 13 has provided personal data, please contact us and we will remove it promptly.

---

## 11. Changes to This Policy

We may update this Privacy Policy as the platform evolves. Whenever we publish a new version:
- The **version number** and **effective date** at the top of this document are updated.
- The Android app will display the updated policy and request fresh consent on next launch when the policy version changes.
- Continued use of KindnessKarma after accepting an updated policy means you agree to the revised terms.

Current latest version: **1.0.1 — Effective 23 December 2026**.

---

## 12. Contact Us

For privacy questions, data access, or deletion requests, contact the KindnessKarma team:

- **Email:** privacy@kindnesskarma.app *(replace with your deployed support email before public release)*
- **In-app:** Settings / Privacy Policy screen
- **Web:** `/privacy/` on your KindnessKarma server

---

*"Small Acts, Big Impact." — We protect your privacy while we spread kindness.*
