# KindnessKarma Android APK — v1.0.1 (Latest Privacy Policy Included)

`KindnessKarma-1.0.1.apk` (versionCode 2) is a signed Android WebView app for the KindnessKarma Django web app.

## Latest Privacy Policy included at install / first launch
- On **first launch after installing**, the app displays the bundled **Privacy Policy v1.0.1 (Effective 23 December 2026)** from `assets/privacy_policy.html` before connecting to the server.
- The user must tap **Agree & Continue** to use the app, or **Decline** to exit.
- The accepted policy version is saved in `SharedPreferences`. If the policy version changes in a future release, the app shows the new policy and asks for fresh consent.
- The policy can be reopened anytime from the ⚙️ settings menu (**Privacy Policy v1.0.1**) and on the website at `/privacy/`.
- Full policy text is also in `PRIVACY_POLICY.md` at the project root.

## Server connection
The app connects to the Django server over Wi-Fi:

```
http://<your-computer-ip>:8000/
```

Default IP is set at build time (`10.141.9.210`), and can be changed inside the app with the ⚙️ settings button. Only `INTERNET` and `ACCESS_NETWORK_STATE` permissions are requested — no location, contacts, camera, or storage access.

## Run the Django server so the APK can connect
From the project root:

```powershell
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 0.0.0.0:8000
```

Your phone and computer must be on the same Wi-Fi network. Find your computer's IP with `ipconfig` (IPv4 address of the active Wi-Fi adapter).

## Install / upgrade on a phone
```powershell
adb install -r apk\KindnessKarma-1.0.1.apk
```

## Rebuilding the APK
Android source project is in `android-app/`. Rebuild and sign in one step:

```powershell
powershell -ExecutionPolicy Bypass -File android-app\build_apk.ps1
```

This uses the installed Android SDK build tools (`aapt2`, `javac`, `d8`, `zipalign`, `apksigner`) and writes the signed APK to `apk/KindnessKarma-1.0.1.apk`. A Gradle project is also included for Android Studio.

Note: This APK is a client for the Django backend; it is not an offline standalone app. For a production Play Store release, host the backend over HTTPS and sign with a production keystore.
