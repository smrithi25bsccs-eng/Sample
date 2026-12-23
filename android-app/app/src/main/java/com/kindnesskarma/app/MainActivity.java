package com.kindnesskarma.app;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Bitmap;
import android.net.Uri;
import android.os.Bundle;
import android.view.KeyEvent;
import android.view.View;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.TextView;
import android.widget.Toast;

/**
 * KindnessKarma Android client.
 * Version 1.0.1 — shows the latest bundled Privacy Policy on first install/launch
 * and whenever the policy version changes.
 */
public class MainActivity extends Activity {
    private static final String PREFS = "kk_prefs";
    private static final String KEY_URL = "app_url";
    private static final String KEY_PRIVACY_VERSION = "privacy_accepted_version";
    public static final String PRIVACY_VERSION = "1.0.1";
    private static final String DEFAULT_URL = "http://10.141.9.210:8000/";

    private WebView webView;
    private ProgressBar progressBar;
    private View errorView;
    private TextView errorText;
    private String appUrl;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        SharedPreferences prefs = getSharedPreferences(PREFS, MODE_PRIVATE);
        String acceptedVersion = prefs.getString(KEY_PRIVACY_VERSION, "");
        if (!PRIVACY_VERSION.equals(acceptedVersion)) {
            showPrivacyScreen();
        } else {
            showMainScreen();
        }
    }

    /** Displays the latest bundled privacy policy with accept/decline actions. */
    private void showPrivacyScreen() {
        setContentView(R.layout.activity_privacy);
        WebView privacyView = findViewById(R.id.privacyWebView);
        WebSettings ps = privacyView.getSettings();
        ps.setJavaScriptEnabled(false);
        ps.setAllowFileAccess(true);
        ps.setDomStorageEnabled(false);
        privacyView.loadUrl("file:///android_asset/privacy_policy.html");

        Button accept = findViewById(R.id.acceptPrivacyButton);
        Button decline = findViewById(R.id.declinePrivacyButton);

        accept.setOnClickListener(v -> {
            getSharedPreferences(PREFS, MODE_PRIVATE)
                    .edit().putString(KEY_PRIVACY_VERSION, PRIVACY_VERSION).apply();
            showMainScreen();
        });

        decline.setOnClickListener(v -> {
            Toast.makeText(this, "Privacy Policy is required to use KindnessKarma.", Toast.LENGTH_LONG).show();
            finish();
        });
    }

    @SuppressLint("SetJavaScriptEnabled")
    private void showMainScreen() {
        setContentView(R.layout.activity_main);

        webView = findViewById(R.id.webview);
        progressBar = findViewById(R.id.progressBar);
        errorView = findViewById(R.id.errorView);
        errorText = findViewById(R.id.errorText);

        SharedPreferences prefs = getSharedPreferences(PREFS, MODE_PRIVATE);
        appUrl = prefs.getString(KEY_URL, DEFAULT_URL);

        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setLoadWithOverviewMode(true);
        settings.setUseWideViewPort(true);
        settings.setBuiltInZoomControls(false);
        settings.setDisplayZoomControls(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_ALWAYS_ALLOW);
        settings.setCacheMode(WebSettings.LOAD_DEFAULT);
        settings.setAllowFileAccess(true);
        settings.setDatabaseEnabled(true);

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
                    showError("Couldn't connect to KindnessKarma.\n\nMake sure the KindnessKarma server is running on your computer and this phone is on the same Wi-Fi network.\n\nServer: " + appUrl);
                }
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                String url = uri.toString();
                if (url.startsWith("http://") || url.startsWith("https://")) {
                    Uri appUri = Uri.parse(appUrl);
                    if (uri.getHost() != null && appUri.getHost() != null && uri.getHost().equals(appUri.getHost())) {
                        return false;
                    }
                    startActivity(new Intent(Intent.ACTION_VIEW, uri));
                    return true;
                }
                return false;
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
                .setMessage("Server URL (same Wi-Fi) or view the latest Privacy Policy.")
                .setView(container)
                .setPositiveButton("Save & Connect", (dialog, which) -> {
                    String newUrl = input.getText().toString().trim();
                    if (newUrl.isEmpty()) return;
                    if (!newUrl.startsWith("http://") && !newUrl.startsWith("https://")) {
                        newUrl = "http://" + newUrl;
                    }
                    if (!newUrl.endsWith("/")) newUrl = newUrl + "/";
                    appUrl = newUrl;
                    getSharedPreferences(PREFS, MODE_PRIVATE).edit().putString(KEY_URL, appUrl).apply();
                    Toast.makeText(this, "Connecting to " + appUrl, Toast.LENGTH_SHORT).show();
                    loadApp();
                })
                .setNeutralButton("Privacy Policy v" + PRIVACY_VERSION, (dialog, which) -> showPrivacyScreen())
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
