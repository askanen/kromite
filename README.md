<div align="center">

<img src="docs/images/kromite_icon_christmas.png" width="160" alt="Kromite logo" title="Kromite - take back your browser!" />

# Kromite

**Take back your browser.**

A privacy-focused [Chromium](https://www.chromium.org/Home) browser with built-in ad blocking,<br>
based on [Cromite](https://github.com/uazo/cromite) by uazo, the successor of [Bromite](https://github.com/bromite/bromite) by csagan5.

<a href="https://github.com/askanen/kromite/releases/latest"><img src="https://img.shields.io/github/v/release/askanen/kromite?label=release&color=e6b012" alt="current Kromite release" /></a>
<img src="https://img.shields.io/badge/Chromium-159.0.8154.115-4285f4" alt="Chromium version" />
<a href="https://github.com/uazo/cromite"><img src="https://img.shields.io/badge/based%20on-Cromite-5e9a42" alt="based on Cromite" /></a>
<a href="./LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-blue" alt="license" /></a>

[Goals](#goals) · [Kromite and Cromite](#kromite-and-cromite) · [Releases](#releases) · [Docs](#docs) · [Contributing](#contributing) · [Credits](#credits) · [License](#license)

</div>

Kromite is available for **Android arm64-v8a, arm32 and x64** (Android 10 and above), **Windows x64** and **Linux x64**.
Android arm32 is best effort: see [Releases](#releases).

> [!IMPORTANT]
> **Kromite is an independent fork, not a drop-in replacement for Cromite.** It keeps Cromite's patches on recent
> Chromium versions, with stricter defaults:
> - history, cache, saved passwords and form data are deleted when you close Kromite (at the next startup on Android);
> - unencrypted HTTP is blocked, including your router or printer;
> - websites see US English and a random time zone;
> - site permissions, such as camera or location, are blocked until you allow them;
> - Google and Bing are not offered as search engines.
>
> You can change these in the settings, and add any search engine by hand.

## Goals

Like Cromite, Kromite's goal is to:

- limit the features built into the browser that can be used as a platform for tracking users' habits, and, if it is
  not technically possible, disable them and leave it up to the user to choose whether to re-enable them;
- limit the close integration between the browser and its manufacturer;
- not let the excellent research work done by uazo with Cromite, and by csagan5 with Bromite, be lost.

Kromite keeps Cromite's patches on recent Chromium versions: every protection of Cromite is kept, and adapted when
Chromium changes the code it relies on. Like Cromite, Kromite would like to encourage closer collaboration between
non-profit, open source browsers: everything we find in Cromite's patches is documented in
[Notes for Cromite](./docs/UPSTREAM_NOTES.md), so that it can be merged back upstream.

## Privacy limitations

Kromite does what it can to reduce tracking, but it doesn't make you anonymous:

- **Your IP address** stays visible to the websites you visit, and gives them your approximate location. Only a VPN, a
  proxy or Tor hides it.
- **Your internet provider or network** can still see which sites you connect to, but not the pages you read over HTTPS.
- **Websites you log in to** know who you are, whatever the browser.
- **Fingerprinting** is made harder, not impossible: some websites may still recognise your browser.

If being identified would put you at risk, use Tor Browser instead.

Kromite is not free of bugs, and changing how a browser works can break some websites.

### What is Tor Browser?

[Tor Browser](https://www.torproject.org/download/) is a free browser made by the Tor Project, a non-profit organisation.
It is based on Mozilla Firefox and its Gecko engine, while Kromite is based on Chromium and its Blink engine.

It sends your traffic through the Tor network: three relays, run mostly by volunteers, none of which knows both who you
are and which site you visit. Websites see the address of the last relay instead of yours. Tor Browser also tries to
make all its users look the same.

In return, pages load more slowly, and some websites block Tor or ask for more captchas.

The two browsers have different uses. Kromite is made for regular, everyday browsing. Tor Browser is for more extreme
cases, such as getting around censorship or staying anonymous.

## Kromite and Cromite

Kromite starts from Cromite and keeps all of its patches, except the tab switcher list mode, whose code was removed from
Chromium. These are the main differences:

| | Cromite | Kromite |
|---|---|---|
| **Chromium version** | 153.0.8010.37 (September 2026) | 159.0.8154.115 (December 2026) |
| **Ad blocking engine** | eyeo | adblock-rust, made by Brave, with eyeo as the fallback |
| **LocalCDN** | Not built in | 96 common web libraries served from the browser |
| **ClearURLs** | Not built in | Tracking parameters removed from links |
| **Discretion mode** | Not available, but the time zone can be changed or randomised in the site settings | Common language and random time zone, on by default |

### Recent Chromium

Chromium fixes security vulnerabilities in almost every release, and a browser based on an older version does not get
these fixes by itself. Keeping Cromite's patches on a recent Chromium is the first reason Kromite exists.

### adblock-rust

[adblock-rust](https://github.com/brave/adblock-rust), Brave's filtering engine, decides which requests are blocked. It
runs in its own sandboxed process, and the eyeo engine takes over if it stops answering. `$important` and `$badfilter`
rules apply as the lists intend, and the sites you allow stay allowed. The engine can be changed in the ad blocker
settings.

### LocalCDN

Many websites load the same libraries (jQuery, Bootstrap, Font Awesome, Google Fonts…) from public CDNs, which can then
see the pages you visit. Kromite serves 96 of them from its own copies. A request still goes to the CDN when the copy
does not match the integrity a page asks for. On by default, in `chrome://settings/privacy`.

### ClearURLs

Tracking parameters are removed from links before they are opened, with the ClearURLs rules built in. On by default, in
`chrome://settings/privacy-control`.

### Discretion mode

Discretion mode makes you look like many other users. It has its own page, `chrome://settings/privacy-control`
(Settings > Privacy on Android), with two separate settings, both on by default:

- **Language:** websites see US English (`en-US`), or a common English region (`en-GB`, `en-CA`, `en-AU`…) drawn again
  at each page load.
- **Time zone:** websites see a random time zone drawn again at each page load, or the system one.

Random draws give each page its own renderer processes, which uses more memory. The flags `discretion-english-us`,
`discretion-random-english-region` and `discretion-random-timezone` can override these settings.

### Different defaults

Kromite is stricter than Cromite by default, mostly following
[celenity's Better Cromite guide](https://github.com/celenityy/better-cromite). Everything can be changed back in the
settings.

| | Cromite | Kromite |
|---|---|---|
| History, cache, passwords and form data | Kept, can be deleted automatically | Deleted at closing (at startup on Android) |
| Unencrypted HTTP | Allowed | Blocked, including local devices such as a router or printer |
| Site permissions | Mostly ask first | Blocked until you allow them |
| Default search engine | Google | DuckDuckGo |
| Google and Bing in the search engines | Yes, plus the @gemini and @aimode shortcuts | No, but you can add them by hand |
| Time zone seen by websites | System | Random, new at each page load |
| WebGL, WebRTC and JavaScript JIT | Blocked | Blocked |

### Fixes and smaller changes

Each change is in a separate file (`build/patches/Kromite-*.patch`).

- **Bugs inherited from Cromite, fixed:** a crash with the `chromium:` scheme, closing one window that closed the whole
  browser on KDE, certificate exceptions not cleared with history, ad element hiding on prerendered pages, the "Default
  behavior" buttons of Cromite site settings on desktop, and `chrome://adblock-internals` sometimes blank.
- **Bugs that came with Chromium 159, fixed:** every tab crashing on Windows (font fingerprinting protection), and no
  sound in MP4 videos on Android (AAC).
- **Safer ad blocker:** trackers hidden behind a DNS alias (CNAME) are blocked again. Filter lists are downloaded without
  cookies, checked once a day, cannot redirect to another server, and are not replaced by an error page.
- **More filter lists:** EasyPrivacy and Fanboy's notifications and social lists are on by default. 1Hosts, no longer
  maintained, is dropped.
- **Secure DNS with a fallback:** Quad9, Digitale Gesellschaft, Control D and AdGuard, all unfiltered. When a provider
  refuses a request, Kromite asks the next one.
- **More fingerprinting protection:** offscreen canvas throttled to 60 Hz, `measureText()` noise also applied to
  `shapeText()`, and a reduced language list, an idea from Vanadium, which can be turned off in
  `chrome://settings/languages`.
- **Less Google and less AI:** AI Mode and WebMCP are off. Firebase Cloud Messaging, Play In-App Updates, ML Kit and
  Google Play services in WebAuthn are removed on Android.
- **New web features off by default:** HTML in canvas, the web install API, WebRTC diagnostic logging and digital
  credentials creation.
- **Hardened defaults, as in Vanadium** (the GrapheneOS browser): origin-keyed processes and no default browser promos.
- **Global Privacy Control:** Cromite's own setting stays in charge, and Chromium's Universal Opt-Out is disabled.
- **Update check on Windows and Linux:** off by default, it tells you when a new version is out
  ([details](./docs/AUTOMATIC_UPDATES.md)).
- **Windows network sandbox:** Kromite grants its folder the access that the network process sandbox needs
  ([details](#network-process-sandbox-on-windows)).

Most of the features turned off can be switched back in `chrome://flags`.

### Installing both

Kromite is a separate application, not an update of Cromite: you can keep both. They never share a profile, and Kromite
does not import anything from Cromite or Chromium.

| | Cromite | Kromite |
|---|---|---|
| Android package | `org.cromite.cromite` | `org.askanen.kromite` |
| Linux profile | `~/.config/chromium` | `~/.config/kromite` |
| Linux system directories | `/etc/cromite` (policies), `/etc/chromium`, `/usr/share/chromium` | `/etc/kromite`, `/usr/share/kromite` |
| Updates, filters and help | `uazo/cromite` | `askanen/kromite` |

## Docs

- [Privacy Policy](./docs/PRIVACY_POLICY.md)
- [Features](./docs/FEATURES.md)
- [FAQ](./docs/FAQ.md)
- [How to build](./docs/HOW_TO_BUILD.md)
- [Patch list](./docs/PATCHES.md)
- [Notes for Cromite](./docs/UPSTREAM_NOTES.md): bugs found in Cromite and porting notes for Chromium 159

## Releases

All built versions are published as [releases](https://github.com/askanen/kromite/releases).

Each release contains the following files:

| Platform | File |
|---|---|
| Android arm64 | [arm64_ChromePublic.apk](https://github.com/askanen/kromite/releases/latest/download/arm64_ChromePublic.apk) |
| Android arm32 (32-bit phones, best effort) | [arm_ChromePublic.apk](https://github.com/askanen/kromite/releases/latest/download/arm_ChromePublic.apk) |
| Android x64 (PCs and emulators) | [x64_ChromePublic.apk](https://github.com/askanen/kromite/releases/latest/download/x64_ChromePublic.apk) |
| Linux x64 | [chrome-lin64.tar.gz](https://github.com/askanen/kromite/releases/latest/download/chrome-lin64.tar.gz) |
| Linux x64, Debian and Ubuntu | `kromite-stable_<version>-1_amd64.deb` |
| Linux x64, Fedora and openSUSE | `kromite-stable-<version>-1.x86_64.rpm` |
| Windows x64 | [chrome-win.zip](https://github.com/askanen/kromite/releases/latest/download/chrome-win.zip) |
| Windows x64, portable | [kromite-portable.zip](https://github.com/askanen/kromite/releases/latest/download/kromite-portable.zip) ([details](#portable-use-on-windows)) |

Android arm64, Windows and Linux come first. The arm32 APK is **best effort**: it is not tested on a real device, and a
release may come out without it. The x64 APK is the one we use to test Kromite in an Android emulator.

On Arch Linux and its derivatives, the [`kromite-bin` PKGBUILD](./packaging/aur/kromite-bin/PKGBUILD) repackages the
`.deb` of the latest release: download it and run `makepkg -si` in its folder. It is not on the AUR yet, because AUR
account registration is currently closed.

The `.deb` and `.rpm` packages install Kromite in `/opt/askanen/kromite`, with a menu entry and the `kromite` command.
Unlike the Chromium packages they are built from, they add no package repository nor signing key to your system: there
are no automatic updates, install the package of each new release.

And also:

- the `.apk.mapping` file of each APK: the proguard file for Java stack trace deobfuscation;
- `updateurl.txt`: the [chrlauncher](https://github.com/henrypp/chrlauncher) autoupdate file for Windows.

The fonts component used by the font fingerprinting protection on Android (`fonts_component.zip`, the same file as
Cromite's, signed by uazo) and the ad block filter lists are served from
[askanen.github.io/kromite](https://askanen.github.io/kromite/components/query4_0.json), not attached to releases.

Other targets built by Cromite (System WebView, Vanilla Chromium for tests) may be published later.

### F-Droid

Kromite has no F-Droid repository yet.

### Update check

Kromite can tell you when a new version is out. It is off until you turn it on: at first start on Android, or in
Settings > About Kromite on every platform. You then download and install the new version yourself
([details](./docs/AUTOMATIC_UPDATES.md)).

### Auto-update on Windows with chrlauncher

chrlauncher is a third-party tool that downloads and installs new versions for you. It does not check a signature.

1. Download [chrlauncher](https://github.com/henrypp/chrlauncher/releases).
2. Create a `chrlauncher.ini`:

```ini
[chrlauncher]

# Custom Chromium update URL (string):
ChromiumUpdateUrl=https://github.com/askanen/kromite/releases/latest/download/updateurl.txt

# Command line for Chromium (string):
# note --user-data-dir= works better if path is absolute
# See here: http://peter.sh/experiments/chromium-command-line-switches/
ChromiumCommandLine=--user-data-dir="%LOCALAPPDATA%\Kromite\User Data" --no-default-browser-check

# to enable full logging in c:\temp\log.txt (daily rotate, no automatic deletion)
# ChromiumCommandLine=--enable-logging --v=0 --log-file=C:\temp\log.txt --user-data-dir=".\User Data" --no-default-browser-check

# Chromium executable file name (string):
ChromiumBinary=chrome.exe

# Chromium binaries directory (string):
# Relative (to chrlauncher directory) or full path (env. variables supported).
ChromiumDirectory=.\bin
```

To prevent deletion by Microsoft Defender each time the browser is updated, check the `user-data-dir` folder and
adapt it if needed.

### Portable use on Windows

`chrome-win.zip` needs no installation, but it keeps your profile in `%LOCALAPPDATA%\Kromite\User Data`. The portable kit
keeps everything in one folder:

1. Download [kromite-portable.zip](https://github.com/askanen/kromite/releases/latest/download/kromite-portable.zip) and
   extract it to a folder you can write to, not `Program Files`.
2. Run `Kromite.bat`. The first time, it downloads Kromite from the latest release.
3. To update, close Kromite and run `Update.bat`. Nothing updates in the background.

The browser is in `chrome-win`, your profile in `data`. Updates replace the first and leave the second alone. Each
download must match the SHA-256 GitHub gives for it. Always start Kromite with `Kromite.bat`: `chrome.exe` alone uses the
usual profile. The kit is three short scripts, in [packaging/windows-portable](./packaging/windows-portable).

Cookies are encrypted for your Windows account, so expect to sign in to sites again on another PC. The rest of the
profile, saved passwords included, is not encrypted: on a USB stick, use an encrypted volume.

### Network process sandbox on Windows

The network process runs in an AppContainer sandbox, which needs read access to the Kromite folder. No installer is
provided, so Kromite grants this access itself at startup, to the two capability SIDs the Chrome installer uses, when
its folder is dedicated to it and writable (for example `C:\Users\<you>\Kromite`, not Downloads or the Desktop
directly). Check `chrome://sandbox`: the Network Service line should show "Network", not "Not Sandboxed". This can be
turned off in `chrome://flags/#kromite-grant-network-sandbox-access`.

If Kromite cannot do it (for example in `C:\Program Files` without administrator rights), run this command once in
the Kromite folder, from an administrator command prompt if needed:

```bat
cd <where_is_the_exe>
icacls . /grant "*S-1-15-3-1024-3424233489-972189580-2057154623-747635277-1604371224-316187997-3786583170-1043257646:(OI)(CI)(RX)" "*S-1-15-3-1024-2302894289-466761758-1166120688-1039016420-2430351297-4240214049-4028510897-3317428798:(OI)(CI)(RX)"
```

### Enable AppContainer for the renderer process on Windows

You can turn on the `RendererAppContainer` feature (highly recommended) from the command line with:

```bat
--enable-features=RendererAppContainer
```

In this case, you also need to run this command in the Kromite folder
(see [uazo/bromite-buildtools#51](https://github.com/uazo/bromite-buildtools/issues/51)):

```bat
cd <where_is_the_exe>
icacls . /grant "*S-1-15-2-2:(OI)(CI)(RX)"
```

### Updating on Linux

Install the `.deb` or `.rpm` package, or build the `kromite-bin` PKGBUILD, of each new release. The update check tells
you when there is one.

### Running Kromite on Ubuntu 24.04 and its derivatives (Kubuntu, etc.)

Starting with Ubuntu 24.04, AppArmor restricts the use of unprivileged user namespaces, which the Chromium sandbox
needs. The `.deb` package installs the AppArmor profile Kromite needs. With `chrome-lin64.tar.gz`, you have several
options.

#### 1. Create an AppArmor profile for Kromite

Create `/etc/apparmor.d/kromite` with:

```
abi <abi/4.0>,
include <tunables/global>

profile kromite /home/user/kromite/chrome-lin/chrome flags=(unconfined) {
  userns,

  include if exists <local/kromite>
}
```

replacing the binary path with where you have placed Kromite. Then run
`sudo apparmor_parser -r /etc/apparmor.d/kromite` to apply the changes.

#### 2. Disable the restriction until the next reboot

```sh
sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0
```

#### 3. Disable the restriction permanently

Add `kernel.apparmor_restrict_unprivileged_userns=0` to `/etc/sysctl.d/60-apparmor-namespace.conf` (create the file if
it does not exist).

## Contributing

Please report issues on [GitHub](https://github.com/askanen/kromite/issues), and check first whether the problem also
exists in Cromite. Patches are welcome and accepted if they match the project goals. Before opening an issue or a pull
request, please read [CONTRIBUTING.md](./CONTRIBUTING.md).

## Credits

Kromite would not exist without:

- **[uazo](https://github.com/uazo)** and **[Cromite](https://github.com/uazo/cromite)**, on which Kromite is entirely
  based: most of Kromite's patches come from Cromite;
- **[csagan5](https://github.com/csagan5)** and **[Bromite](https://github.com/bromite/bromite)**, the original project
  and its research work, and the projects Bromite took patches from:
  - [Iridium project](https://github.com/iridium-browser)
  - [ungoogled-chromium](https://github.com/Eloston/ungoogled-chromium)
  - [ungoogled-chromium-android](https://github.com/ungoogled-software/ungoogled-chromium-android)
  - [GrapheneOS](https://github.com/GrapheneOS), for some security patches
  - [Inox patchset](https://github.com/gcarq/inox-patchset) (via ungoogled-chromium)
  - [Brave Browser](https://github.com/brave/brave-core)
- [celenity](https://github.com/celenityy), whose [Better Cromite](https://github.com/celenityy/better-cromite) guide
  gives Kromite its stricter defaults;
- [Vanadium](https://github.com/GrapheneOS/Vanadium), the GrapheneOS browser, for its hardened defaults and the
  reduced language list;
- [adblock-rust](https://github.com/brave/adblock-rust), Brave's filtering engine;
- [ClearURLs](https://github.com/ClearURLs), for its rules;
- [LocalCDN](https://codeberg.org/nobody/LocalCDN), the extension, for the idea of serving web libraries locally;
- the [Chromium project](https://www.chromium.org/Home) and its developers;
- [austinhuang0131](https://github.com/austinhuang0131) for the original SVG icon, recolored for Kromite.

## Donate

Kromite is free, and donations are optional. If you find it useful and can comfortably afford it, you can support
[askanen on GitHub Sponsors](https://github.com/sponsors/askanen).

## License

Kromite is published under the [GNU GPL v3](./LICENSE).
The patches published as part of the Bromite project are released under the GNU GPL v3 only.
Cromite and Kromite specific patches are under the GNU GPL-2.0-or-later licence.
Each individual patch contains specific information on the licence used.
