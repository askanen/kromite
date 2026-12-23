# Update check

Kromite can tell you when a new version is out. The check is off until you turn it on, and Kromite never installs
anything by itself.

## Turning it on or off

- **Android:** tick the box at first start, or go to Settings > About Kromite.
- **Windows and Linux:** Settings > About Kromite (`chrome://settings/help`), "Check for new versions".

## What it does

| | Android | Windows and Linux |
|---|---|---|
| How often | Every 3 days at most | Once a day, and when you open About Kromite |
| When a new version is out | A notification and a menu entry | A bar under the address bar, and a button in About Kromite |
| Download | The APK for your device | The page of the release, where you choose the file |

Kromite asks `github.com/askanen/kromite/releases` for the version of the latest release. No cookies and no identifier
are sent, but GitHub sees your IP address, or the address of your proxy if you use one. See the
[GitHub privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).

On Windows and Linux, "Skip this version" hides the bar until the next version.

## Why there is no automatic installation

An updater that installs files without checking who made them would be a way in for an attacker. Automatic installation
may come later, only with signed updates.
