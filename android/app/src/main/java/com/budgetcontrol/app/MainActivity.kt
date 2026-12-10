package com.budgetcontrol.app

import android.app.DownloadManager
import android.net.Uri
import android.os.Bundle
import android.os.Environment
import android.webkit.DownloadListener
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity

/**
 * Budget Control for Android: the exact same web app (index.html),
 * bundled in the APK under assets/www/ and shown in a WebView.
 * Entries are saved in the WebView's local storage on the phone,
 * exactly like the browser version. No account, no login, and no
 * permission prompts to open it. The only permission is INTERNET
 * (normal, auto-granted, never prompts): the app uses it to check
 * for updates and to download a new APK when one is out.
 * File pages may fetch the live site for the update check, and
 * tapping an update download hands it to the system DownloadManager.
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
            // The bundled page is a file:// page; it needs this to fetch
            // version.json from the live site for the update check.
            allowUniversalAccessFromFileURLs = true
        }
        webView.webViewClient = WebViewClient()

        // Downloads (the update APK): hand them to the system downloader
        // instead of letting the WebView try to open them. The finished
        // download shows a notification the user taps to install.
        webView.setDownloadListener(DownloadListener { url, userAgent, _, mimeType, _ ->
            val request = DownloadManager.Request(Uri.parse(url))
                .setMimeType(mimeType)
                .addRequestHeader("User-Agent", userAgent)
                .setTitle("budget-app.apk")
                .setDescription("Budget app update")
                .setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED)
                .setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS, "budget-app.apk")
            val dm = getSystemService(DOWNLOAD_SERVICE) as DownloadManager
            dm.enqueue(request)
            Toast.makeText(this, "Downloading update…", Toast.LENGTH_SHORT).show()
        })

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
