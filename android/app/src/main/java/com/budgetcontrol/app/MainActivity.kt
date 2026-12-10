package com.budgetcontrol.app

import android.os.Bundle
import android.webkit.WebView
import android.webkit.WebViewClient
import androidx.appcompat.app.AppCompatActivity

/**
 * Budget Control for Android: the exact same web app (index.html),
 * bundled in the APK under assets/www/ and shown in a WebView.
 * Entries are saved in the WebView's local storage on the phone,
 * exactly like the browser version. No account, no login, no
 * permissions needed to open it.
 */
class MainActivity : AppCompatActivity() {

    private lateinit var webView: WebView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        webView = WebView(this)
        setContentView(webView)

        webView.settings.apply {
            javaScriptEnabled = true
            domStorageEnabled = true
            databaseEnabled = true
            allowFileAccess = true
        }
        webView.webViewClient = WebViewClient()

        if (savedInstanceState == null) {
            webView.loadUrl("file:///android_asset/www/index.html")
        }
    }

    @Deprecated("Deprecated in Java")
    override fun onBackPressed() {
        if (webView.canGoBack()) {
            webView.goBack()
        } else {
            super.onBackPressed()
        }
    }
}
