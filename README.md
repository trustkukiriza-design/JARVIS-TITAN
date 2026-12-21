# J.A.R.V.I.S. TITAN

A lightweight, offline-first personal assistant hub for Windows 10 low-memory PCs and Android phones.

## Platforms

- **Windows desktop:** standard-library Python assistant, local SQLite notes/tasks, safe calculator, browser search, optional Windows speech, and local dashboard.
- **Android app:** native installable APK shell around the mobile interface, with local notes/tasks, calculator, Android text-to-speech, and Android speech recognition.

## Android APK

The Android project lives in `android/`; its UI is sourced from `phone/index.html`. GitHub Actions builds an installable debug APK whenever Android/mobile files change.

1. Open the repository's **Actions** tab.
2. Select **Build Android APK**.
3. Open the latest successful run.
4. Under **Artifacts**, download `JARVIS-TITAN-Android-APK`.
5. Extract the artifact ZIP and install the APK on your Android phone. If Android asks, allow installation for the file manager/browser you used.

The debug APK is signed for testing and private sideloading. It is not a Play Store release. A production release requires a private signing key; do not commit that key to the repository.

## PC quick start

1. Download and extract the repository ZIP.
2. Run `scripts\setup.bat`.
3. Run `scripts\start.bat`.

See `android/README.md` for Android build details and `phone/README.md` for the standalone browser edition.

## Privacy

The Android interface stores notes and tasks locally in app storage. The app requests microphone access only for voice input. It uses Android's speech services for recognition; availability and network requirements depend on the device's speech provider. No API keys are embedded.
