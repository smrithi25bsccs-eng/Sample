# KindnessKarma Android APK

`KindnessKarma-1.0.0.apk` is an Android WebView wrapper for the KindnessKarma Django web app.

It connects to the Django server running on your computer over Wi-Fi:

```
http://<your-computer-ip>:8000/
```

The default IP was set at build time, but you can change it inside the app using the
**server settings** button at the top right (or from the error screen).

## Run the Django server so the APK can connect

From the project root:

```powershell
python manage.py migrate
python manage.py seed_demo
python manage.py runserver 0.0.0.0:8000
```

Your phone and computer must be on the same Wi-Fi network. To find your computer's IP,
run `ipconfig` and use the IPv4 address of the active Wi-Fi adapter.

Install the APK:

```powershell
adb install -r apk\KindnessKarma-1.0.0.apk
```

Then open the app and, if needed, tap the settings icon to set the server URL
(e.g. `http://192.168.1.10:8000/`).

## Rebuilding the APK
The Android source project is in `android-app/`. It was compiled with the Android SDK
build tools (`aapt2`, `javac`, `d8`, `zipalign`, `apksigner`) because Gradle in this environment
could not run with JDK 25. A Gradle project is also included for Android Studio.

To rebuild from source on this machine:
1. Update `DEFAULT_URL` in `android-app/app/src/main/java/com/kindnesskarma/app/MainActivity.java`
   if your IP changed.
2. Re-run the manual SDK build commands into `android-app/build/apk/`.
3. Copy the signed APK to `apk/KindnessKarma-1.0.0.apk`.

Note: This APK is a client for the local Django backend; it is not an offline standalone app.
For a production Play Store release, host the Django backend online (HTTPS) and sign with a
production keystore.
