# Notes for Cromite

Kromite is a fork of [Cromite](https://github.com/uazo/cromite) by uazo, itself the successor of Bromite.
This page lists what we found while rebasing the Cromite patches from Chromium 153.0.8010.37 to
159.0.8154.59, in case it is useful upstream. All the patches mentioned here use the same license as
Cromite's (GPL-2.0-or-later) and can be reused or merged freely.

## Bugs already present in Cromite 153

### `DATA_TYPE_SKIP_SSL_HOST_STATE` has the same value as `DATA_TYPE_HISTORY`

- **Patch:** `Add-setting-to-clear-data-on-exit.patch`.
- **Cause:** `content::BrowsingDataRemover::DATA_TYPE_SKIP_SSL_HOST_STATE = 1 << 28`, which is also
  `DATA_TYPE_EMBEDDER_BEGIN`, the first embedder type: `chrome_browsing_data_remover::DATA_TYPE_HISTORY`.
- **Effects:**
  - every removal that includes history is also read as "skip the SSL host state", so certificate
    exceptions are not cleared when history is cleared;
  - the bounce tracking mitigation purge adds this flag (`content/browser/btm/btm_service_impl.cc`), so it
    also requests a history deletion for the sites it purges. The exact runtime scope is not confirmed yet.
- **Fix:** `Kromite-Fix-SKIP_SSL_HOST_STATE-data-type-bit.patch` moves the flag to `DataType{1} << 63`,
  outside the content bits (0 to 27) and the chrome bits (28 to 46). Its three users refer to it by name.

### Text metrics that do not get the `measureText()` noise

- `canvas.shapeText()` and the extended methods of `TextMetrics` (ExtendedTextMetrics, available through
  an origin trial) return glyph metrics without the noise that `Multiple-fingerprinting-mitigations.patch`
  applies to `measureText()`.
- **Fix:** `Kromite-Add-noise-to-shapeText.patch` applies the same per-document noise factor, behind the
  same runtime feature and flag. The values used for drawing are not scaled.
- **Not fixed yet:** in an `OffscreenCanvas` inside a worker, neither `measureText()` nor `shapeText()` is
  noised, because there is no document and so no noise factor.

### Null pointer dereference with the `google-chrome:` / `chromium:` schemes (desktop)

- **Patch:** `Cromite-Branding.patch`, in `ChromeContentBrowserClient::HandleExternalProtocol`
  (`chrome/browser/chrome_content_browser_client.cc`).
- **Cause:** the condition `if (initiator_document)` is replaced with `if ((true))`, but the block still calls
  `initiator_document->GetProcess()`. When such a URL comes from the operating system (command line or
  another application), there is no initiator document, so the browser process dereferences a null pointer.
- **Expected fix:** keep rejecting the navigation, and only report the bad message when there is an initiator:
  `if ((true)) { if (initiator_document) { bad_message::ReceivedBadMessage(...); } return false; }`.

## Porting notes for Chromium 159

- `base::Feature` must now keep the same memory layout as its Rust counterpart, so
  `Add-cromite-flags-support.patch` keeps the Cromite marks in a registry instead of in the struct.
- Two features that carried Cromite protections were removed upstream and are restored by the rebased patches:
  - `kThirdPartyPartitionedStorageAllowedByDefault` (`Partitioning-all-cookies-by-top-frame-domain.patch`):
    upstream hard-coded "allowed"; without it, partitioned third-party storage would be allowed when
    third-party cookies are blocked;
  - `kOptimizationGuideOnDeviceModel` (`Disable-all-predictors-code.patch`).
- Feature overrides dropped because the feature no longer exists: `kAdaptiveButtonInTopToolbarCustomizationV2`,
  `kExperimentsForAgsa`, `kFledge`, `kPreloadingHeuristicsMLModel`, `kShowRelatedWebsiteSetsPermissionGrants`,
  `kMediaDeviceIdPartitioning` (per-origin salt is now always on).
- `TabHelpers::AttachTabHelpers` is gone: the eyeo element hiding observer is registered in the two
  `TabFeatures`, and `Kromite-Adblock-element-hiding-on-non-tab-contents.patch` restores the 153 coverage
  (thin webview, prerender in a new tab, NoStatePrefetch).
- New Google integrations on Android, neutralized in the spirit of `Remove-binary-blob-integrations.patch`:
  `Kromite-Remove-Firebase-Cloud-Messaging.patch`, `Kromite-Remove-Play-In-App-Updates.patch`,
  `Kromite-Remove-GMS-from-WebAuthn.patch`, `Kromite-Remove-ML-Kit.patch`.
- Upstream "Universal Opt-Out" (its own GPC mechanism, with a local history of countries) is disabled by
  `Kromite-Disable-Universal-Opt-Out.patch`; Cromite's GPC does not depend on it.
- `Use-list-mode-for-tab-switcher.patch` was dropped: the list mode infrastructure was removed upstream.
- New web platform surfaces that Chromium 159 ships as `stable` are turned off again, each with a flag to turn
  them back on: `Kromite-Disable-HTML-in-canvas.patch`, `Kromite-Disable-web-install-API.patch`,
  `Kromite-Disable-WebRTC-diagnostic-logging.patch`, `Kromite-Disable-digital-credentials-creation.patch`.
  Note: overriding the `base::Feature` to disabled is not enough for a runtime feature whose status is
  `stable` in `runtime_enabled_features.json5`; the Blink flag only follows the `base::Feature` when it is
  enabled or overridden, so the json5 status has to go back to its 153 value.
- `kThrottleOffscreenCanvasTo60Hz` (new in 159, disabled upstream) is enabled by
  `Kromite-Throttle-offscreen-canvas-to-60Hz.patch`, in line with `Set-the-screen-frame-rate-to-60-Hz.patch`.
