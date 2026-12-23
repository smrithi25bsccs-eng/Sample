# KindnessKarma Android APK — v1.0.2 (Privacy Protection Edition)

**Latest APK:** `KindnessKarma-1.0.2.apk` (versionCode 3, signed & verified, 55,908 bytes)

This is a signed Android WebView client for the KindnessKarma Django web app, with active privacy protection built in.

## Latest Privacy Policy included at install / first launch
- Bundled **Privacy Policy v1.0.2 (Effective 23 December 2026)** from `assets/privacy_policy.html` is displayed on **first launch after install** and whenever the policy version changes.
- **Agree & Continue** saves the accepted version; **Decline** exits.
- Reopen anytime from 🛡️ **Privacy & Security → Read Privacy Policy v1.0.2**, or on the web at `/privacy/` (full text in `PRIVACY_POLICY.md`).

## Built-in privacy protection (🛡️ Privacy & Security screen)
| Protection | Default | What it does |
|---|---|---|
| **App Lock** | On | Requires your device PIN/pattern/biometric (`BiometricPrompt` / `KeyguardManager`) when opening or returning to the app. Your credential is never seen or stored by KindnessKarma. Skipped automatically if the phone has no screen lock. |
| **Screenshot & recents protection** | On | `FLAG_SECURE` blocks screenshots, screen recording, and recent-apps preview thumbnails. |
| **Clear session when leaving** | Off (toggleable) | Clears WebView login cookies, cache, form data, and local storage on exit. Also available as a one-tap **Clear local session & browsing data now** button. |
| **Hardened WebView** | Always on | File/content access, geolocation, saved passwords, and form autofill disabled; third-party cookies rejected; mixed/unsafe content blocked; external links ask before opening in the browser. |
| **No cloud backup of app data** | Always on | `android:allowBackup="false"` keeps local preferences off cloud backups. |
| **Permissions** | — | Only `INTERNET` and `ACCESS_NETWORK_STATE`. No location, contacts, SMS, camera, microphone, or storage. |

Server-side privacy headers on every response: `Permissions-Policy: geolocation=(), camera=(), microphone=()`, `Referrer-Policy: strict-origin-when-cross-origin`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, plus `Cache-Control: private, no-store` for signed-in pages.

## Server connection
The app connects to the Django server over Wi-Fi:

```
http://<your-computer-ip>:8000/
```

Default IP is `10.141.9.210` (editable in ⚙️ settings). Run the backend from the project root:

```powershell
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 0.0.0.0:8000
```

Phone and computer must be on the same Wi-Fi. Check your PC's IPv4 with `ipconfig` if your network IP changed.

## Install / upgrade
```powershell
adb install -r apk\KindnessKarma-1.0.2.apk
```

## Rebuild
```powershell
powershell -ExecutionPolicy Bypass -File android-app\build_apk.ps1
```
Uses the installed Android SDK build tools (`aapt2`, `javac`, `d8`, `zipalign`, `apksigner`) and outputs to `apk/KindnessKarma-1.0.2.apk`. A Gradle project is also included for Android Studio.

Note: This APK is a client for the Django backend, not an offline standalone app. For a public Play Store release, host the backend over HTTPS and sign with a production keystore.
