package com.billionaire.trivia;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.res.AssetFileDescriptor;
import android.graphics.Color;
import android.net.Uri;
import android.os.Bundle;
import android.speech.tts.TextToSpeech;
import android.view.View;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.os.Build;
import android.webkit.*;
import android.widget.FrameLayout;
import android.widget.Toast;
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.regex.*;

/** Offline game shell. HTTPS-shaped origin is fulfilled entirely from packaged assets. */
public class MainActivity extends Activity {
    private static final String HOST = "appassets.androidplatform.net";
    private static final String PREFIX = "/game/";
    private static final String HOME = "https://" + HOST + PREFIX + "index.html";
    private static final int EXPORT = 901;
    private WebView web;
    private TextToSpeech tts;
    private boolean voiceReady;
    private String exportData;

    @Override public void onCreate(Bundle saved) {
        super.onCreate(saved);
        FrameLayout root = new FrameLayout(this);
        root.setBackgroundColor(Color.rgb(7,13,32));
        web = new WebView(this);
        web.setBackgroundColor(Color.rgb(7,13,32));
        root.addView(web, new FrameLayout.LayoutParams(-1,-1));
        setContentView(root);
        if (Build.VERSION.SDK_INT >= 30) {
            getWindow().setDecorFitsSystemWindows(false);
            root.setOnApplyWindowInsetsListener((v,insets) -> {
                // Keep interactive controls clear of notches and the keyboard, not the hidden system bars.
                android.graphics.Insets safe = insets.getInsets(WindowInsets.Type.displayCutout() | WindowInsets.Type.ime());
                v.setPadding(safe.left,safe.top,safe.right,safe.bottom);
                return WindowInsets.CONSUMED;
            });
            root.requestApplyInsets();
        }
        enterImmersive();
        WebSettings settings = web.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        settings.setSupportMultipleWindows(false);
        settings.setJavaScriptCanOpenWindowsAutomatically(false);
        web.setWebChromeClient(new WebChromeClient());
        web.addJavascriptInterface(new GameBridge(),"AndroidGame");
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) { return !isLocal(request.getUrl()); }
            @Override public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return serve(request);
            }
        });
        tts = new TextToSpeech(this, status -> {
            if (status == TextToSpeech.SUCCESS && tts != null) {
                int lang = tts.setLanguage(Locale.forLanguageTag("en-IN"));
                if (lang < 0) lang = tts.setLanguage(Locale.ENGLISH);
                voiceReady = lang >= 0;
                tts.setSpeechRate(.95f);
            }
        });
        // Arena is always a safe launch destination; the saved match can be resumed.
        web.loadUrl(HOME);
    }

    private void enterImmersive() {
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 30) {
            WindowInsetsController controller = getWindow().getInsetsController();
            if (controller != null) {
                controller.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
                controller.hide(WindowInsets.Type.systemBars());
            }
        } else {
            getWindow().getDecorView().setSystemUiVisibility(
                View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN |
                View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE |
                View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }
    @Override public void onWindowFocusChanged(boolean focused) {
        super.onWindowFocusChanged(focused);
        if (focused) enterImmersive();
    }

    private static boolean isLocal(Uri uri) {
        return "https".equals(uri.getScheme()) && HOST.equals(uri.getHost()) && uri.getPort() == -1
            && uri.getPath() != null && uri.getPath().startsWith(PREFIX);
    }
    private static WebResourceResponse empty(int status,String reason) {
        return new WebResourceResponse("text/plain","UTF-8",status,reason,Collections.emptyMap(),new ByteArrayInputStream(new byte[0]));
    }
    private static String mime(String path) {
        if(path.endsWith(".html"))return "text/html";
        if(path.endsWith(".js"))return "application/javascript";
        if(path.endsWith(".css"))return "text/css";
        if(path.endsWith(".json"))return "application/json";
        if(path.endsWith(".mp4"))return "video/mp4";
        if(path.endsWith(".wav"))return "audio/wav";
        return "application/octet-stream";
    }
    private WebResourceResponse serve(WebResourceRequest request) {
        Uri uri = request.getUrl();
        if (!isLocal(uri)) {
            // The supplied design refers to Google-hosted fonts and arena photos.
            // Allow only these external asset hosts, never remote scripts or pages.
            String h=uri.getHost();
            if ("https".equals(uri.getScheme()) && ("fonts.googleapis.com".equals(h) || "fonts.gstatic.com".equals(h) || "lh3.googleusercontent.com".equals(h))) return null;
            return empty(403,"Forbidden");
        }
        String file = uri.getPath().substring(PREFIX.length());
        if (!file.matches("[A-Za-z0-9_./-]+") || file.contains("..") || file.startsWith("/")) return empty(403,"Forbidden");
        String path = "game/" + file;
        String type = mime(path);
        Map<String,String> headers = new HashMap<>();
        headers.put("Cache-Control","no-cache");
        headers.put("X-Content-Type-Options","nosniff");
        // Do not permit external scripts, frames or connections, including injected URLs.
        headers.put("Content-Security-Policy","default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https://lh3.googleusercontent.com; media-src 'self'; connect-src 'self'; frame-src 'none'; object-src 'none'; base-uri 'none'");
        try {
            if (type.startsWith("video/") || type.startsWith("audio/")) {
                // Uncompressed media assets support seekable byte ranges without copying the entire movie into RAM.
                long total;
                try (AssetFileDescriptor fd = getAssets().openFd(path)) { total = fd.getLength(); }
                long start=0,end=total-1;
                String range=null;
                for (Map.Entry<String,String> h: request.getRequestHeaders().entrySet()) if (h.getKey().equalsIgnoreCase("Range")) range=h.getValue();
                boolean partial=range!=null;
                if(partial) {
                    Matcher m=Pattern.compile("bytes=(\\d*)-(\\d*)").matcher(range.trim());
                    if(!m.matches() || (m.group(1).isEmpty() && m.group(2).isEmpty())) return rangeError(total);
                    if(m.group(1).isEmpty()) { long suffix=Long.parseLong(m.group(2)); if(suffix<=0)return rangeError(total); start=Math.max(0,total-suffix); }
                    else { start=Long.parseLong(m.group(1)); if(!m.group(2).isEmpty())end=Math.min(end,Long.parseLong(m.group(2))); }
                    if(start>=total || end<start)return rangeError(total);
                    headers.put("Content-Range","bytes "+start+"-"+end+"/"+total);
                }
                headers.put("Accept-Ranges","bytes");headers.put("Content-Length",Long.toString(end-start+1));
                InputStream in=getAssets().open(path,android.content.res.AssetManager.ACCESS_RANDOM);
                try { long left=start;while(left>0){long n=in.skip(left);if(n<=0){if(in.read()==-1)throw new EOFException();n=1;}left-=n;} }
                catch(IOException e){in.close();throw e;}
                return new WebResourceResponse(type,null,partial?206:200,partial?"Partial Content":"OK",headers,new LimitedStream(in,end-start+1));
            }
            return new WebResourceResponse(type,"UTF-8",200,"OK",headers,getAssets().open(path));
        } catch (IOException | NumberFormatException e) { return empty(404,"Not Found"); }
    }
    private static WebResourceResponse rangeError(long total) {
        Map<String,String> headers=new HashMap<>();headers.put("Content-Range","bytes */"+total);
        return new WebResourceResponse("text/plain","UTF-8",416,"Range Not Satisfiable",headers,new ByteArrayInputStream(new byte[0]));
    }
    private static final class LimitedStream extends FilterInputStream {
        private long remaining;
        LimitedStream(InputStream in,long remaining){super(in);this.remaining=remaining;}
        @Override public int read() throws IOException {if(remaining<=0)return -1;int n=super.read();if(n>=0)remaining--;return n;}
        @Override public int read(byte[] b,int off,int len) throws IOException {if(len==0)return 0;if(remaining<=0)return -1;int n=super.read(b,off,(int)Math.min(len,remaining));if(n>0)remaining-=n;return n;}
        @Override public long skip(long n)throws IOException{long skipped=super.skip(Math.min(n,remaining));remaining-=skipped;return skipped;}
        @Override public int available()throws IOException{return (int)Math.min(super.available(),remaining);}
    }
    public final class GameBridge {
        @JavascriptInterface public void speak(String text){runOnUiThread(()->{if(voiceReady && tts!=null && text!=null)tts.speak(text,TextToSpeech.QUEUE_FLUSH,null,"lifeline");});}
        @JavascriptInterface public void stopSpeech(){runOnUiThread(()->{if(tts!=null)tts.stop();});}
        @JavascriptInterface public void exportHistory(String json){runOnUiThread(()->{
            exportData=json;Intent intent=new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("application/json").putExtra(Intent.EXTRA_TITLE,"player-history.json");
            try{startActivityForResult(intent,EXPORT);}catch(Exception e){exportData=null;Toast.makeText(MainActivity.this,"No document picker available",Toast.LENGTH_SHORT).show();}
        });}
    }
    @Override protected void onActivityResult(int request,int result,Intent data){super.onActivityResult(request,result,data);if(request!=EXPORT)return;
        if(result==RESULT_OK && data!=null && data.getData()!=null && exportData!=null){
            try(OutputStream out=getContentResolver().openOutputStream(data.getData())){if(out==null)throw new IOException();out.write(exportData.getBytes(StandardCharsets.UTF_8));Toast.makeText(this,"History saved",Toast.LENGTH_SHORT).show();}
            catch(IOException e){Toast.makeText(this,"Unable to save history",Toast.LENGTH_SHORT).show();}
        }exportData=null;
    }
    @Override public void onBackPressed(){if(web==null){super.onBackPressed();return;}web.evaluateJavascript("window.closePrivacyPolicy?.() || window.closeOriginalFlyout?.() || false",result->{if(!"true".equals(result))new AlertDialog.Builder(this).setTitle("Exit Billionaire?").setMessage("Your saved match and vault will be kept on this device.").setNegativeButton("Cancel",null).setPositiveButton("Exit",(d,w)->finish()).show();});}
    @Override protected void onPause(){if(web!=null){web.evaluateJavascript("window.setAppBackgrounded?.(true)",null);web.onPause();}if(tts!=null)tts.stop();super.onPause();}
    @Override protected void onResume(){super.onResume();enterImmersive();if(web!=null){web.onResume();web.evaluateJavascript("window.setAppBackgrounded?.(false)",null);}}
    @Override protected void onDestroy(){if(tts!=null){tts.stop();tts.shutdown();tts=null;}if(web!=null){web.removeJavascriptInterface("AndroidGame");web.destroy();web=null;}super.onDestroy();}
}
