# Billionaire Android — original design

This project packages the original web game's pages, not the redesigned mobile UI. Landscape-only orientation and immersive fullscreen are configured in the Android activity. Left-side flyouts reuse the original menu, lifelines and money ladder. The original image/font links are retained; connectivity is required for those assets, and fallback colors/icons are used offline. Questions and media are packaged locally.

Install Android Studio, JDK 17 or Studio JBR, and Android SDK Platform 35. Open this folder in Android Studio and build the debug APK, or run BUILD_APK.bat on Windows (downloads Gradle if needed). Output: app/build/outputs/apk/debug/app-debug.apk. Install that APK on an Android phone. No localhost server is needed. System bars may reappear temporarily when swiping from an edge. The APK was not compiled or tested on hardware in the preparation environment.
