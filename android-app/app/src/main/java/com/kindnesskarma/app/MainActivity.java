package com.kindnesskarma.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.AlertDialog;
import android.app.KeyguardManager;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Bitmap;
import android.hardware.biometrics.BiometricPrompt;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.CancellationSignal;
import android.view.KeyEvent;
import android.view.View;
import android.view.WindowManager;
import android.webkit.CookieManager;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebStorage;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebViewDatabase;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.widget.Toast;

import java.util.concurrent.Executors;

/**
 * KindnessKarma Android client — v1.0.2 (Privacy Protection Edition).
 * Shows the bundled latest Privacy Policy on install / policy-version change,
 * enforces an optional device-credential app lock, blocks screenshots,
 * and hardens the WebView against data leakage.
 */
public class MainActivity extends Activity {
    private static final int REQ_DEVICE_LOCK = 1001;
    private static boolean sUnlocked = false;

    private WebView webView;
    private ProgressBar progressBar;
    private View errorView;
    private TextView errorText;
    private String appUrl;
    private boolean mainScreenShown = false;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        applyScreenPrivacy();

        SharedPreferences prefs = PrivacyPrefs.prefs(this);
        String acceptedVersion = prefs.getString(PrivacyPrefs.KEY_PRIVACY_VERSION, "");
        if (!PrivacyPrefs.POLICY_VERSION.equals(acceptedVersion)) {
            showPrivacyConsentScreen();
        } else if (PrivacyPrefs.isLockEnabled(this) && !sUnlocked) {
            requestAppLock();
        } else {
            showMainScreen();
        }
    }

    @Override
    protected void onResume() {
        super.onResume();
        applyScreenPrivacy();
    }

    @Override
    protected void onStop() {
        super.onStop();
        sUnlocked = false; // require unlock again when returning from background
        if (PrivacyPrefs.isClearOnExitEnabled(this)) {
            clearLocalSession();
        }
    }

    @Override
    protected void onDestroy() {
        if (PrivacyPrefs.isClearOnExitEnabled(this)) {
            clearLocalSession();
        }
        super.onDestroy();
    }

    /** FLAG_SECURE prevents screenshots, screen recording, and recents previews. */
    private void applyScreenPrivacy() {
        if (PrivacyPrefs.isScreenshotBlockEnabled(this)) {
            getWindow().setFlags(WindowManager.LayoutParams.FLAG_SECURE,
                    WindowManager.LayoutParams.FLAG_SECURE);
        } else {
            getWindow().clearFlags(WindowManager.LayoutParams.FLAG_SECURE);
        }
    }

    /** First-install / updated-policy consent screen. */
    private void showPrivacyConsentScreen() {
        setContentView(R.layout.activity_privacy);
        WebView privacyView = findViewById(R.id.privacyWebView);
        WebSettings ps = privacyView.getSettings();
        ps.setJavaScriptEnabled(false);
        ps.setAllowFileAccess(true);
        ps.setDomStorageEnabled(false);
        privacyView.loadUrl("file:///android_asset/privacy_policy.html");

        findViewById(R.id.acceptPrivacyButton).setOnClickListener(v -> {
            PrivacyPrefs.prefs(this).edit()
                    .putString(PrivacyPrefs.KEY_PRIVACY_VERSION, PrivacyPrefs.POLICY_VERSION)
                    .apply();
            sUnlocked = true;
            if (PrivacyPrefs.isLockEnabled(this)) {
                requestAppLock();
            } else {
                showMainScreen();
            }
        });

        findViewById(R.id.declinePrivacyButton).setOnClickListener(v -> {
            Toast.makeText(this, "Privacy Policy is required to use KindnessKarma.", Toast.LENGTH_LONG).show();
            finish();
        });
    }

    /** Device PIN / pattern / biometric unlock — app never sees or stores credentials. */
    private void requestAppLock() {
        KeyguardManager km = (KeyguardManager) getSystemService(Context.KEYGUARD_SERVICE);
        if (km == null || !km.isKeyguardSecure()) {
            // No device lock configured, so there is nothing to confirm with.
            showMainScreen();
            return;
        }

        boolean hasBiometric = getPackageManager().hasSystemFeature(
                android.content.pm.PackageManager.FEATURE_FINGERPRINT)
                || getPackageManager().hasSystemFeature(
                android.content.pm.PackageManager.FEATURE_FACE);

        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P && hasBiometric) {
            try {
                BiometricPrompt prompt = new BiometricPrompt.Builder(this)
                        .setTitle("Unlock KindnessKarma")
                        .setSubtitle("Protecting your kindness data")
                        .setDescription("Confirm your fingerprint, face, or device PIN")
                        .setNegativeButton("Exit", getMainExecutor(), (dialog, which) -> finish())
                        .build();
                prompt.authenticate(new CancellationSignal(), getMainExecutor(),
                        new BiometricPrompt.AuthenticationCallback() {
                            @Override
                            public void onAuthenticationSucceeded(BiometricPrompt.AuthenticationResult result) {
                                sUnlocked = true;
                                showMainScreen();
                            }

                            @Override
                            public void onAuthenticationError(int errorCode, CharSequence errString) {
                                if (errorCode == BiometricPrompt.BIOMETRIC_ERROR_USER_CANCELED
                                        || errorCode == BiometricPrompt.BIOMETRIC_ERROR_CANCELED) {
                                    finish();
                                } else if (errorCode == BiometricPrompt.BIOMETRIC_ERROR_LOCKOUT
                                        || errorCode == BiometricPrompt.BIOMETRIC_ERROR_LOCKOUT_PERMANENT) {
                                    Toast.makeText(MainActivity.this,
                                            "Too many attempts. Try again later.", Toast.LENGTH_LONG).show();
                                } else {
                                    // Fall back to device credential (PIN/pattern/password)
                                    confirmDeviceCredential(km);
                                }
                            }
                        });
                return;
            } catch (Exception ignored) {
                // Fall through to KeyguardManager
            }
        }
        confirmDeviceCredential(km);
    }

    private void confirmDeviceCredential(KeyguardManager km) {
        Intent lockIntent = km.createConfirmDeviceCredentialIntent(
                "Unlock KindnessKarma", "Protecting your kindness data");
        if (lockIntent != null) {
            startActivityForResult(lockIntent, REQ_DEVICE_LOCK);
        } else {
            showMainScreen();
        }
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == REQ_DEVICE_LOCK) {
            if (resultCode == RESULT_OK) {
                sUnlocked = true;
                showMainScreen();
            } else {
                finish();
            }
        }
    }

    @SuppressLint("SetJavaScriptEnabled")
    private void showMainScreen() {
        if (mainScreenShown) return;
        mainScreenShown = true;
        applyScreenPrivacy();
        setContentView(R.layout.activity_main);

        webView = findViewById(R.id.webview);
        progressBar = findViewById(R.id.progressBar);
        errorView = findViewById(R.id.errorView);
        errorText = findViewById(R.id.errorText);
        appUrl = PrivacyPrefs.prefs(this).getString(PrivacyPrefs.KEY_URL, PrivacyPrefs.DEFAULT_URL);

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setLoadWithOverviewMode(true);
        settings.setUseWideViewPort(true);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        // Privacy hardening: no local file/content access, no geolocation,
        // no saved passwords or form data, and no unsafe mixed content.
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setAllowFileAccessFromFileURLs(false);
        settings.setAllowUniversalAccessFromFileURLs(false);
        settings.setGeolocationEnabled(false);
        settings.setSavePassword(false);
        settings.setSaveFormData(false);
        settings.setMediaPlaybackRequiresUserGesture(true);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        settings.setCacheMode(WebSettings.LOAD_DEFAULT);

        // Allow only first-party (Django session) cookies.
        CookieManager cm = CookieManager.getInstance();
        cm.setAcceptCookie(true);
        cm.setAcceptThirdPartyCookies(webView, false);

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public void onPageStarted(WebView view, String url, Bitmap favicon) {
                progressBar.setVisibility(View.VISIBLE);
                errorView.setVisibility(View.GONE);
                webView.setVisibility(View.VISIBLE);
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                progressBar.setVisibility(View.GONE);
            }

            @Override
            public void onReceivedError(WebView view, WebResourceRequest request, WebResourceError error) {
                if (request.isForMainFrame()) {
                    showError("Couldn't connect to KindnessKarma.\n\nMake sure the server is running on your computer and this phone is on the same Wi-Fi.\n\nServer: " + appUrl);
                }
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                String url = uri.toString();
                if (!url.startsWith("http://") && !url.startsWith("https://")) {
                    return true; // block unknown schemes
                }
                Uri appUri = Uri.parse(appUrl);
                if (uri.getHost() != null && appUri.getHost() != null
                        && uri.getHost().equalsIgnoreCase(appUri.getHost())) {
                    return false; // same server: stay in WebView
                }
                // External link: ask before leaving the app
                new AlertDialog.Builder(MainActivity.this)
                        .setTitle("Open external link?")
                        .setMessage("This link leaves KindnessKarma:\n" + url)
                        .setPositiveButton("Open in browser", (d, w) ->
                                startActivity(new Intent(Intent.ACTION_VIEW, uri)))
                        .setNegativeButton("Stay here", null)
                        .show();
                return true;
            }
        });

        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onProgressChanged(WebView view, int newProgress) {
                progressBar.setProgress(newProgress);
                progressBar.setVisibility(newProgress == 100 ? View.GONE : View.VISIBLE);
            }
        });

        findViewById(R.id.retryButton).setOnClickListener(v -> loadApp());
        findViewById(R.id.changeUrlButton).setOnClickListener(v -> showUrlDialog());
        findViewById(R.id.settingsButton).setOnClickListener(v -> showUrlDialog());
        findViewById(R.id.privacyButton).setOnClickListener(v ->
                startActivity(new Intent(this, PrivacySettingsActivity.class)));

        loadApp();
    }

    private void loadApp() {
        errorView.setVisibility(View.GONE);
        webView.setVisibility(View.VISIBLE);
        webView.loadUrl(appUrl);
    }

    private void showError(String message) {
        webView.setVisibility(View.GONE);
        progressBar.setVisibility(View.GONE);
        errorView.setVisibility(View.VISIBLE);
        errorText.setText(message);
    }

    /** Clear local session cookies, cache, form data, and WebView storage. */
    private void clearLocalSession() {
        try {
            CookieManager cm = CookieManager.getInstance();
            cm.removeAllCookies(null);
            cm.flush();
            if (webView != null) {
                webView.clearCache(true);
                webView.clearFormData();
                webView.clearHistory();
            }
            WebStorage.getInstance().deleteAllData();
            WebViewDatabase.getInstance(this).clearHttpAuthUsernamePassword();
        } catch (Exception ignored) {
            // Best-effort cleanup
        }
    }

    private void showUrlDialog() {
        final EditText input = new EditText(this);
        input.setText(appUrl);
        input.setSelection(input.getText().length());
        input.setHint("http://192.168.x.x:8000/");
        int pad = (int) (16 * getResources().getDisplayMetrics().density);
        LinearLayout container = new LinearLayout(this);
        container.setPadding(pad, pad / 2, pad, 0);
        container.addView(input, new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, LinearLayout.LayoutParams.WRAP_CONTENT));

        new AlertDialog.Builder(this)
                .setTitle("KindnessKarma Settings")
                .setMessage("Server URL (same Wi-Fi), privacy settings, or the latest Privacy Policy.")
                .setView(container)
                .setPositiveButton("Save & Connect", (dialog, which) -> {
                    String newUrl = input.getText().toString().trim();
                    if (newUrl.isEmpty()) return;
                    if (!newUrl.startsWith("http://") && !newUrl.startsWith("https://")) {
                        newUrl = "http://" + newUrl;
                    }
                    if (!newUrl.endsWith("/")) newUrl = newUrl + "/";
                    appUrl = newUrl;
                    PrivacyPrefs.prefs(this).edit().putString(PrivacyPrefs.KEY_URL, appUrl).apply();
                    Toast.makeText(this, "Connecting to " + appUrl, Toast.LENGTH_SHORT).show();
                    loadApp();
                })
                .setNeutralButton("Privacy & Security", (dialog, which) ->
                        startActivity(new Intent(this, PrivacySettingsActivity.class)))
                .setNegativeButton("Cancel", null)
                .show();
    }

    @Override
    public boolean onKeyDown(int keyCode, KeyEvent event) {
        if (keyCode == KeyEvent.KEYCODE_BACK) {
            if (findViewById(R.id.privacyWebView) != null) {
                finish();
                return true;
            }
            if (webView != null && webView.canGoBack()) {
                webView.goBack();
                return true;
            }
        }
        return super.onKeyDown(keyCode, event);
    }
}
