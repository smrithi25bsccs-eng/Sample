# KindnessKarma Android APK - v1.0.4 (Privacy Protection Edition)

**Latest APK:** `apk/KindnessKarma-latest.apk` (versionCode 5, versionName 1.0.4, signed & verified, ~6.23 MB)

This is a signed Android WebView client for the KindnessKarma Django web app, with active privacy protection built in.

## Fix for "app not opening"
v1.0.4 fixes the install/open issue by declaring explicit Android SDK targets (`minSdk 26`, `targetSdk 35`) in the manifest/APK packaging and making app-lock startup fail-safe.

## Latest Privacy Policy included at install / first launch
- Bundled **Privacy Policy v1.0.4 (Effective 23 December 2026)** is displayed on **first launch after install** and whenever the policy version changes.
- **Agree & Continue** saves the accepted version; **Decline** exits.
- Reopen anytime from Privacy & Security -> Read Privacy Policy v1.0.4, or on the web at `/privacy/` (full text in `PRIVACY_POLICY.md`).

## Built-in privacy protection
- **App Lock** (on by default): device PIN/pattern unlock when opening/returning (device credential never seen/stored by the app).
- **Screenshot & recents protection** (on by default): blocks screenshots/recording/recents preview.
- **Clear session data**: clear now or auto-clear on exit.
- **Hardened WebView**: no file/content access, no geolocation, no saved passwords/form autofill, 3rd-party cookies rejected, mixed content blocked, external links confirmed.
- **Permissions:** only `INTERNET` and `ACCESS_NETWORK_STATE`.

## Install on phone
1. Download `apk/KindnessKarma-latest.apk` from this repo (or from GitHub Actions artifact).
2. Open it on your Android phone and allow "Install unknown apps" if asked.
3. Start the KindnessKarma server on your PC (same Wi-Fi):
   ```powershell
   python manage.py runserver 0.0.0.0:8000
   ```
4. Open the app. If needed, tap settings and set server URL to `http://<your-pc-ip>:8000/`.

ADB install:
```powershell
adb install -r apk\KindnessKarma-latest.apk
```

## GitHub Actions (downloadable APK build)
Workflow: `.github/workflows/android-apk.yml`.
- Runs on push to `android-app/**` or manually via **Actions -> Build KindnessKarma Android APK -> Run workflow**.
- Download: open the Actions run -> **Artifacts -> KindnessKarma-debug-apk**.

## Rebuild locally
```powershell
powershell -ExecutionPolicy Bypass -File android-app\build_apk.ps1
```
