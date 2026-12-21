package com.kukirizatrust.jarvistitan;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.speech.RecognitionListener;
import android.speech.RecognizerIntent;
import android.speech.SpeechRecognizer;
import android.speech.tts.TextToSpeech;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.util.ArrayList;
import java.util.Locale;

public class MainActivity extends Activity {
    private static final int AUDIO_PERMISSION = 41;
    private WebView webView;
    private TextToSpeech tts;
    private SpeechRecognizer recognizer;
    private final Handler mainHandler = new Handler(Looper.getMainLooper());

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setStatusBarColor(0xFF080D18);
        getWindow().setNavigationBarColor(0xFF080D18);
        webView = new WebView(this);
        webView.setBackgroundColor(0xFF080D18);
        WebSettings settings = webView.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(true);
        settings.setAllowContentAccess(false);
        settings.setMediaPlaybackRequiresUserGesture(true);
        webView.setWebViewClient(new WebViewClient());
        webView.setWebChromeClient(new WebChromeClient());
        webView.addJavascriptInterface(new NativeBridge(), "JarvisNative");
        setContentView(webView);

        tts = new TextToSpeech(this, status -> {
            if (status == TextToSpeech.SUCCESS) tts.setLanguage(Locale.getDefault());
        });
        webView.setWebViewClient(new WebViewClient() {
            @Override public void onPageFinished(WebView view, String url) {
                super.onPageFinished(view, url);
                installNativeVoiceFallback();
            }
        });
        webView.loadUrl("file:///android_asset/index.html");
    }

    private void installNativeVoiceFallback() {
        String js = "(function(){"
            + "if(!window.speechSynthesis && window.JarvisNative){"
            + "window.speechSynthesis={cancel:function(){},speak:function(u){JarvisNative.speak(String(u.text||''));}};"
            + "window.SpeechSynthesisUtterance=window.SpeechSynthesisUtterance||function(t){this.text=t;};}"
            + "if(!window.SpeechRecognition && !window.webkitSpeechRecognition && window.JarvisNative){"
            + "window.SpeechRecognition=function(){window.__jtRec=this;this.lang='en-US';};"
            + "window.SpeechRecognition.prototype.start=function(){JarvisNative.listen(this.lang||'en-US');};"
            + "window.SpeechRecognition.prototype.stop=function(){JarvisNative.stopListening();};"
            + "window.SpeechRecognition.prototype.abort=function(){JarvisNative.stopListening();};"
            + "window.__jtVoiceStart=function(){var r=window.__jtRec;if(r&&r.onstart)r.onstart();};"
            + "window.__jtVoiceResult=function(t){var r=window.__jtRec;if(r&&r.onresult)r.onresult({results:[[{transcript:t}]]});};"
            + "window.__jtVoiceError=function(e){var r=window.__jtRec;if(r&&r.onerror)r.onerror({error:e});};"
            + "}"
            + "})();";
        webView.evaluateJavascript(js, null);
    }

    private class NativeBridge {
        @JavascriptInterface public void speak(String text) {
            mainHandler.post(() -> {
                if (tts != null) tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "jarvis-utterance");
            });
        }
        @JavascriptInterface public void listen(String language) {
            mainHandler.post(() -> {
                if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
                    requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, AUDIO_PERMISSION);
                    return;
                }
                startNativeRecognition(language);
            });
        }
        @JavascriptInterface public void stopListening() {
            mainHandler.post(() -> { if (recognizer != null) recognizer.cancel(); });
        }
    }

    private void startNativeRecognition(String language) {
        if (!SpeechRecognizer.isRecognitionAvailable(this)) {
            sendVoiceError("not-available");
            return;
        }
        if (recognizer != null) recognizer.destroy();
        recognizer = SpeechRecognizer.createSpeechRecognizer(this);
        recognizer.setRecognitionListener(new RecognitionListener() {
            @Override public void onReadyForSpeech(Bundle params) { webView.evaluateJavascript("window.__jtVoiceStart&&window.__jtVoiceStart()", null); }
            @Override public void onBeginningOfSpeech() {}
            @Override public void onRmsChanged(float rmsdB) {}
            @Override public void onBufferReceived(byte[] buffer) {}
            @Override public void onEndOfSpeech() {}
            @Override public void onError(int error) { sendVoiceError("recognition-error-" + error); }
            @Override public void onResults(Bundle results) {
                ArrayList<String> matches = results.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
                if (matches != null && !matches.isEmpty()) {
                    String safe = org.json.JSONObject.quote(matches.get(0));
                    webView.evaluateJavascript("window.__jtVoiceResult&&window.__jtVoiceResult(" + safe + ")", null);
                }
            }
            @Override public void onPartialResults(Bundle partialResults) {}
            @Override public void onEvent(int eventType, Bundle params) {}
        });
        Intent intent = new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH);
        intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM);
        intent.putExtra(RecognizerIntent.EXTRA_LANGUAGE, language == null ? "en-US" : language);
        intent.putExtra(RecognizerIntent.EXTRA_MAX_RESULTS, 1);
        recognizer.startListening(intent);
    }

    private void sendVoiceError(String error) {
        String safe = org.json.JSONObject.quote(error);
        webView.evaluateJavascript("window.__jtVoiceError&&window.__jtVoiceError(" + safe + ")", null);
    }

    @Override public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == AUDIO_PERMISSION) {
            if (grantResults.length > 0 && grantResults[0] == PackageManager.PERMISSION_GRANTED) {
                startNativeRecognition("en-US");
            } else {
                sendVoiceError("microphone-permission-denied");
            }
        }
    }

    @Override public void onBackPressed() {
        if (webView != null && webView.canGoBack()) webView.goBack();
        else super.onBackPressed();
    }

    @Override protected void onDestroy() {
        if (recognizer != null) recognizer.destroy();
        if (tts != null) { tts.stop(); tts.shutdown(); }
        if (webView != null) webView.destroy();
        super.onDestroy();
    }
}
