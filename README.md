<div align="center">

<img src="docs/images/kromite_icon.png" width="128" alt="Kromite logo" title="Kromite - take back your browser!" />

# Kromite

**Take back your browser.**

A privacy-focused [Chromium](https://www.chromium.org/Home) browser with built-in ad blocking,<br>
based on [Cromite](https://github.com/uazo/cromite) by uazo, the successor of [Bromite](https://github.com/bromite/bromite) by csagan5.

<a href="https://github.com/askanen/kromite/releases/latest"><img src="https://img.shields.io/github/v/release/askanen/kromite?label=release&color=e6b012" alt="current Kromite release" /></a>
<img src="https://img.shields.io/badge/Chromium-159.0.8154.59-4285f4" alt="Chromium version" />
<a href="https://github.com/uazo/cromite"><img src="https://img.shields.io/badge/based%20on-Cromite-5e9a42" alt="based on Cromite" /></a>
<a href="./LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-blue" alt="license" /></a>

[Goals](#goals) · [Kromite and Cromite](#kromite-and-cromite) · [Releases](#releases) · [Docs](#docs) · [Contributing](#contributing) · [Credits](#credits) · [License](#license)

</div>

> [!NOTE]
> **Status:** the first Kromite release, based on Chromium 159.0.8154.59, is available for Android arm64,
> Windows x64 and Linux x64.

Kromite is available for **Android arm64-v8a** (Android 10 and above), **Windows x64** and **Linux x64**.

## Goals

Like Cromite, Kromite's goal is to:

- limit the features built into the browser that can be used as a platform for tracking users' habits, and, if it is
  not technically possible, disable them and leave it up to the user to choose whether to re-enable them;
- limit the close integration between the browser and its manufacturer;
- not let the excellent research work done by uazo with Cromite, and by csagan5 with Bromite, be lost.

Kromite keeps Cromite's patches on recent Chromium versions **without changing their spirit**: every protection of
Cromite is kept, and adapted when Chromium changes the code it relies on. In the same spirit as Cromite, Kromite would
like to encourage closer collaboration between non-profit, open source browsers: everything we find in Cromite's
patches is documented in [Notes for Cromite](./docs/UPSTREAM_NOTES.md), so that it can be merged back upstream.

## Privacy limitations

> [!WARNING]
> Kromite's privacy features, including anti-fingerprinting mitigations (which are not comprehensive), **are not to be
> considered useful for journalists and people living in countries with freedom limitations**. Please look at
> [Tor Browser](https://www.torproject.org/download/) in such cases (better to use the desktop version).

Please note that this project is not free of bugs and that changing the behaviour of a browser can be risky and not
without problems.

## Kromite and Cromite

Kromite is a **separate application**, not an update of Cromite: you can keep Cromite and install Kromite next to it.
The two browsers never share a profile, and Kromite does not import anything from Cromite or Chromium.

| | Cromite | Kromite |
|---|---|---|
| Chromium base | 153 | 159.0.8154.59 |
| Android package | `org.cromite.cromite` | `org.askanen.kromite` |
| Linux profile | `~/.config/chromium` | `~/.config/kromite` |
| Linux system directories | `/etc/cromite` (policies), `/etc/chromium`, `/usr/share/chromium` | `/etc/kromite`, `/usr/share/kromite` |
| Updates, filters and help | `uazo/cromite` | `askanen/kromite` |
| Default search engine | Google | DuckDuckGo |
| Google and Bing in the search engines | Yes, plus Google in English and the @gemini and @aimode shortcuts | No |

Kromite keeps all of Cromite's patches, except the tab switcher list mode, whose code was removed from Chromium. On top
of them, Kromite adds a few patches of its own, each one in a separate file (`build/patches/Kromite-*.patch`):

- **New web features of Chromium 154 to 159 disabled by default**, each with a flag to turn it back on: HTML in canvas,
  the web install API, WebRTC diagnostic logging and digital credentials creation.
- **More fingerprinting protection:** offscreen canvas throttled to 60 Hz, the `measureText()` noise also applied to
  `shapeText()`, and a reduced language list, an idea from Vanadium: websites only get the base language of the first
  preferred language, without region (`fr` for `fr-CA`), in the `Accept-Language` header, `navigator.languages` and
  `Intl`. It is on by default and can be turned off in `chrome://settings/languages`.
- **Discretion mode**, in a new page `chrome://settings/privacy-control` (Settings > Privacy on Android). It makes
  you look like many other users. Language and time zone are set apart:
  - language (off by default): websites get either English (`en-US`) everywhere, or a common English region
    (`en-GB`, `en-CA`, `en-AU`…) with random `q=` weights in the `Accept-Language` header, drawn again at each page
    load;
  - time zone (on by default): a random time zone drawn again at each page load, or the system one.

  Random draws give each page its own renderer processes, which uses more memory. Each setting also has a flag in
  `chrome://flags` (`reduce-accept-language-list`, `discretion-english-us`, `discretion-random-english-region`,
  `discretion-random-timezone`): on *Default*, the setting decides.
- **Unencrypted HTTP blocked by default:** `http://` and `ws://` requests fail, after HSTS and HTTPS upgrades have
  had their chance. A setting in `chrome://settings/security` (Settings > Privacy and security on Android) allows them
  again, after a confirmation that explains the risk, and applies after a relaunch. Local devices (router, printer,
  `localhost`) and captive portal pages served over HTTP need this setting.
- **Stricter defaults, from [celenity's Better Cromite guide](https://github.com/celenityy/better-cromite):** every
  permission a website can request (location, camera, microphone, clipboard, USB, Bluetooth, local network…) is blocked
  by default, while images, sound and automatic downloads are allowed; secure DNS with Quad9; no history kept, and
  history, cache, passwords and form data deleted on startup; tabs closed on exit on Android; EasyPrivacy and Fanboy's
  notifications and social lists subscribed, anti-circumvention filters and snippets on, 1Hosts (no longer maintained)
  dropped. Everything can be changed back in the settings.
- **AI Mode turned off:** the AI Mode eligibility requests to Google, the AI Mode popup and buttons of the address bar
  and the new tab page, Lens hand-over to AI Mode, the contextual tasks side panel and WebMCP are disabled by default,
  following Vanadium. Each one can be switched back in `chrome://flags`.
- **New Google integrations of Chromium 159 removed** on Android: Firebase Cloud Messaging, Play In-App Updates,
  Google Play services in WebAuthn and ML Kit.
- **No Google or Bing search:** DuckDuckGo is the default search engine, and neither Google nor Microsoft Bing is
  offered as a search engine any more, nor are the @gemini and @aimode shortcuts.
- **Universal Opt-Out disabled:** Cromite's own Global Privacy Control setting stays in charge.
- **Hardened defaults, as in Vanadium** (the GrapheneOS browser): origin-keyed processes, no default browser promos
  and no AI mode button for third-party search engines. Each one can be switched back in `chrome://flags`.
- **Fixes** for bugs inherited from Cromite: certificate exceptions not cleared with history, a crash with the
  `chromium:` scheme, ad element hiding on prerendered pages, and every tab crashing on Windows with Chromium 159
  (fonts fingerprinting mitigation). The new Skills data of Chromium 159 is also cleared
  on exit.
- **Safer ad blocker:** trackers hidden behind a DNS alias (CNAME) are blocked again (the check was broken in Cromite),
  filter list downloads carry no cookies, a list that is not a filter list (an error page, for example) can no longer
  replace the installed one, and lists can no longer redirect to another server. Filter lists are checked once a day instead of at nearly every
  startup.
- **Branding:** name, yellow logo and application identifiers.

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
| Linux x64 | [chrome-lin64.tar.gz](https://github.com/askanen/kromite/releases/latest/download/chrome-lin64.tar.gz) |
| Linux x64, Debian and Ubuntu | `kromite-stable_<version>-1_amd64.deb` |
| Linux x64, Fedora and openSUSE | `kromite-stable-<version>-1.x86_64.rpm` |
| Windows x64 | [chrome-win.zip](https://github.com/askanen/kromite/releases/latest/download/chrome-win.zip) |

On Arch Linux and its derivatives, the [`kromite-bin`](./packaging/aur/kromite-bin/PKGBUILD) package of the AUR
installs the `.deb` of the latest release.

The `.deb` and `.rpm` packages install Kromite in `/opt/askanen/kromite`, with a menu entry and the `kromite` command.
Unlike the Chromium packages they are built from, they add no package repository nor signing key to your system: there
are no automatic updates, install the package of each new release.

And also:

- `arm64_ChromePublic.apk.mapping`: the proguard file for Java stack trace deobfuscation;
- `updateurl.txt`: the [chrlauncher](https://github.com/henrypp/chrlauncher) autoupdate file for Windows.

The fonts component used by the font fingerprinting protection on Android (`fonts_component.zip`, the same file as
Cromite's, signed by uazo) and the ad block filter lists are served from
[askanen.github.io/kromite](https://askanen.github.io/kromite/components/query4_0.json), not attached to releases.

Other targets built by Cromite (Android arm and x86_64, System WebView, Vanilla Chromium for tests) may be published
later.

### F-Droid

Kromite has no F-Droid repository yet.

### Auto-update on Android

You will automatically receive notifications about new updates (and be able to install them) through the auto updater.
You will be asked whether you want to turn it on during the first start-up.

### Auto-update on Windows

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

### Enable the network process sandbox on Windows

No installer is provided, because it is better to know exactly what is done on your system. So you must run this
command manually on first installation:

```bat
cd <where_is_the_exe>
icacls . /grant "*S-1-15-2-2:(OI)(CI)(RX)"
```

See [uazo/bromite-buildtools#51](https://github.com/uazo/bromite-buildtools/issues/51).

### Enable AppContainer for the renderer process on Windows

You can turn on the `RendererAppContainer` feature (highly recommended) from the command line with:

```bat
--enable-features=RendererAppContainer
```

In this case, you also need to run `icacls` as shown above.

### Auto-update on Linux

Not available yet (work in progress upstream in [uazo/cromite#771](https://github.com/uazo/cromite/issues/771)).
Install the `.deb`, `.rpm` or AUR package of each new release.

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
- the [Chromium project](https://www.chromium.org/Home) and its developers;
- [austinhuang0131](https://github.com/austinhuang0131) for the original SVG icon, recolored for Kromite.

## Donate

Kromite does not ask for donations. If you want to support the work it is built on, please consider donating to
Cromite through [PayPal](https://www.paypal.com/pools/c/9hEHZ6tElk).

## License

Kromite is published under the [GNU GPL v3](./LICENSE).
The patches published as part of the Bromite project are released under the GNU GPL v3 only.
Cromite and Kromite specific patches are under the GNU GPL-2.0-or-later licence.
Each individual patch contains specific information on the licence used.
