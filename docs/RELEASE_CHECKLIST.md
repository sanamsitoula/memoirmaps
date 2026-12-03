# Memoir Maps — Play Store Release Checklist

- [x] `applicationId`: `com.memoirmaps.app`
- [x] `compileSdk = 36`, `targetSdk = 36`, `minSdk = 26`, Java 17
- [x] Release signing configured via `key.properties` + `memoirmaps-upload.jks` (gitignored)
- [x] R8 code shrinking + `isShrinkResources = true` + `mapping.txt`
- [x] Unused `INTERNET` / `ACCESS_FINE_LOCATION` / `ACCESS_COARSE_LOCATION` removed from `AndroidManifest.xml`
- [x] Adaptive launcher icon (`mipmap-anydpi-v26`) + legacy mipmap PNGs + `512×512` Play icon
- [x] Real `PosterCanvasView` deterministic rendering + heart mask border + wall frame mockup + PNG `FileProvider` export
- [x] Checkout input validation + honest local order request labels
- [x] Unit tests (`MemoirMapsUnitTests.kt`)
- [x] CI workflow (`.github/workflows/ci.yml`) + Play Release workflow (`.github/workflows/release-android.yml`)
- [x] Store graphics (`store-assets/play_icon_512.png`, `play_feature_1024x500.png`, 7 framed phone screenshots, 7"/10" tablet screenshots)
- [ ] Add GitHub Secrets (`ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`, `GOOGLE_PLAY_SERVICE_ACCOUNT_JSON`) in `sanamsitoula/memoirmaps`
- [ ] Enable GitHub Pages (or Cloudflare Pages) for `web/` so `privacy.html` is live HTTPS
- [ ] Create app in Google Play Console, enroll Play App Signing, upload first `app-release.aab` manually once, and grant `dokodocs-play-release@bhrikuty.iam.gserviceaccount.com` access
- [ ] Run Internal Testing -> Closed Testing -> Production staged rollout (`20% -> 50% -> 100%`)
