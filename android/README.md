# J.A.R.V.I.S. TITAN Android app

This is the installable Android shell for the existing mobile interface in `/phone`. It packages the interface as a local WebView asset, so the app does not need a web server or network connection for its core screens.

## Compatibility
- Minimum Android: 6.0 (API 23)
- Designed and targeted for private installation on Android 10 devices and newer.
- Package ID: `com.kukirizatrust.jarvistitan.debug` for the debug APK.

## Build
The repository GitHub Actions workflow builds the APK on every relevant push and can also be started manually from Actions:
- Workflow: `.github/workflows/android-apk.yml`
- Gradle task: `assembleDebug`
- Artifact name: `JARVIS-TITAN-Android-APK`

The debug APK is signed with the standard Android debug key and is suitable for testing/sideloading. A Play Store release needs a separately managed private signing key and a release build.

## Native phone features
- Android TextToSpeech bridge for spoken responses.
- Android SpeechRecognizer bridge; microphone permission is requested when voice input is first used.
- Notes and tasks remain local to this app's WebView storage. PC synchronisation is not implemented yet.

No API keys or secrets are embedded in the APK.
