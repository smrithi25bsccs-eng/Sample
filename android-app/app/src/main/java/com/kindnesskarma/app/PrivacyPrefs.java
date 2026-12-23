package com.kindnesskarma.app;

import android.content.Context;
import android.content.SharedPreferences;

/** Minimal local preference store: server URL, policy consent, privacy toggles. */
final class PrivacyPrefs {
    static final String PREFS = "kk_prefs";
    static final String KEY_URL = "app_url";
    static final String KEY_PRIVACY_VERSION = "privacy_accepted_version";
    static final String KEY_APP_LOCK = "privacy_app_lock";
    static final String KEY_BLOCK_SCREENSHOTS = "privacy_block_screenshots";
    static final String KEY_CLEAR_ON_EXIT = "privacy_clear_on_exit";
    static final String POLICY_VERSION = "1.0.3";
    static final String DEFAULT_URL = "http://10.141.9.210:8000/";

    private PrivacyPrefs() {}

    static SharedPreferences prefs(Context context) {
        return context.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
    }

    static boolean isLockEnabled(Context context) {
        return prefs(context).getBoolean(KEY_APP_LOCK, true);
    }

    static boolean isScreenshotBlockEnabled(Context context) {
        return prefs(context).getBoolean(KEY_BLOCK_SCREENSHOTS, true);
    }

    static boolean isClearOnExitEnabled(Context context) {
        return prefs(context).getBoolean(KEY_CLEAR_ON_EXIT, false);
    }
}
