# Zholo — Python Android starter

This is the first beginner-friendly Python/Kivy version of Zholo.

## What this first APK is meant to do
- Open as an Android app.
- Show a camera preview (Android asks for camera permission).
- Let you enter a garage-sale price and an estimated resale price.
- Calculate the difference in CAD.

## Not connected yet
This is NOT yet the automatic AI scanner. Product recognition and live price lookup need a secure backend and external services. This starter does not invent prices or pretend it has scanned an item.

## Build APK using GitHub in a browser (no Chromebook Linux)
1. Download and extract this ZIP.
2. Create a GitHub repository named `Zholo`.
3. In the repository, use **Add file → Upload files**.
4. Upload the contents of the extracted folder, including the `.github` folder and `buildozer.spec`. Do not upload the ZIP itself.
5. Commit the files to the `main` branch.
6. Open the **Actions** tab. If asked, enable workflows.
7. Select **Build Zholo APK** → **Run workflow**.
8. Wait for the build to finish successfully.
9. Open the completed run and download the `Zholo-Android-APK` artifact.
10. Extract the downloaded artifact ZIP, then install the APK on your Android phone. Android may ask you to allow installs from that source.

## Important
The first Android build may take several minutes because GitHub downloads Android build tools. This is a debug APK for testing, not a Play Store release.
