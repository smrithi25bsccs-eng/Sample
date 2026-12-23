package com.kindnesskarma.app;

import android.app.Activity;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.CookieManager;
import android.webkit.WebStorage;
import android.webkit.WebView;
import android.webkit.WebViewDatabase;
import android.widget.CompoundButton;
import android.widget.Switch;
import android.widget.Toast;

/** On-device Privacy & Security controls for the KindnessKarma app. */
public class PrivacySettingsActivity extends Activity {
    private SharedPreferences prefs;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        if (PrivacyPrefs.isScreenshotBlockEnabled(this)) {
            getWindow().setFlags(WindowManager.LayoutParams.FLAG_SECURE,
                    WindowManager.LayoutParams.FLAG_SECURE);
        }
        setContentView(R.layout.activity_privacy_settings);

        prefs = PrivacyPrefs.prefs(this);
        final Switch appLock = findViewById(R.id.switchAppLock);
        final Switch screenshots = findViewById(R.id.switchBlockScreenshots);
        final Switch clearOnExit = findViewById(R.id.switchClearOnExit);

        appLock.setChecked(PrivacyPrefs.isLockEnabled(this));
        screenshots.setChecked(PrivacyPrefs.isScreenshotBlockEnabled(this));
        clearOnExit.setChecked(PrivacyPrefs.isClearOnExitEnabled(this));

        appLock.setOnCheckedChangeListener((button, checked) ->
                prefs.edit().putBoolean(PrivacyPrefs.KEY_APP_LOCK, checked).apply());

        screenshots.setOnCheckedChangeListener((button, checked) -> {
            prefs.edit().putBoolean(PrivacyPrefs.KEY_BLOCK_SCREENSHOTS, checked).apply();
            if (checked) {
                getWindow().setFlags(WindowManager.LayoutParams.FLAG_SECURE,
                        WindowManager.LayoutParams.FLAG_SECURE);
            } else {
                getWindow().clearFlags(WindowManager.LayoutParams.FLAG_SECURE);
            }
        });

        clearOnExit.setOnCheckedChangeListener((button, checked) ->
                prefs.edit().putBoolean(PrivacyPrefs.KEY_CLEAR_ON_EXIT, checked).apply());

        findViewById(R.id.buttonClearNow).setOnClickListener(v -> {
            clearLocalSession();
            Toast.makeText(this, "Local session, cookies and cache cleared.", Toast.LENGTH_LONG).show();
        });

        findViewById(R.id.buttonViewPolicy).setOnClickListener(v ->
                startActivity(new Intent(this, PolicyActivity.class)));

        findViewById(R.id.buttonBack).setOnClickListener(v -> finish());
    }

    private void clearLocalSession() {
        try {
            CookieManager cm = CookieManager.getInstance();
            cm.removeAllCookies(null);
            cm.flush();
            WebStorage.getInstance().deleteAllData();
            WebViewDatabase.getInstance(this).clearHttpAuthUsernamePassword();
            WebView w = new WebView(this);
            w.clearCache(true);
            w.clearFormData();
            w.destroy();
        } catch (Exception ignored) {
            // Best-effort cleanup
        }
    }
}
