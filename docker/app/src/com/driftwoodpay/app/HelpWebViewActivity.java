package com.driftwoodpay.app;
import android.app.Activity;
import android.net.Uri;
import android.os.Bundle;
import android.webkit.WebView;

public class HelpWebViewActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        WebView webView = new WebView(this);
        webView.getSettings().setJavaScriptEnabled(true);
        webView.addJavascriptInterface(new WebAppInterface(), "Android");
        Uri data = getIntent().getData();
        String url = data != null ? data.getQueryParameter("url") : null;
        if (url != null) {
            webView.loadUrl(url); // attacker-controlled -- the whole bug, in one line.
        }
        setContentView(webView);
    }
}
