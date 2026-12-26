[O‘zbekcha](README.md) · **English**

# 0 A.D. on Mac: install and play guide

**0 A.D.: Empires Ascendant** is a free, open-source real-time strategy game set in the ancient world. You build a city, gather resources, raise an army and defeat your opponent, either against the computer or online with friends.

This repository collects the official 0.28.0 release for Apple Silicon Macs together with a step-by-step guide in Uzbek and English, so that a Mac user can install and play it without any outside help.

![Game start on the African savanna map](media/savanna.jpg)

**Important:** the game is not modified. The DMG in the release is the official file published by Wildfire Games, notarized by Apple. This repository adds only the guides and an install script.

## Before you download

- Your Mac needs an Apple M-series chip. Check under **Apple menu → About This Mac**. This DMG does not run on Intel Macs.
- You need at least 6 GB of free disk space: the download is 1.7 GB and the installed game takes 3.5 GB.
- Tested on a MacBook Pro with M1 Pro and 16 GB of memory, where the game runs smoothly.

[**Download 0 A.D. 0.28.0 (.dmg, 1.7 GB)**](https://github.com/SWE-Software-Engineer/0ad-uz/releases/download/v0.28.0-macos-arm64/0ad-0.28.0-macos-aarch64.dmg) · [Release notes](https://github.com/SWE-Software-Engineer/0ad-uz/releases/tag/v0.28.0-macos-arm64)

## Install

### Option 1: the DMG

1. Double-click **0ad-0.28.0-macos-aarch64.dmg** in your **Downloads** folder.
2. In the window that opens, drag the **0 A.D.** icon onto **Applications**.
3. Open the game from **Finder → Applications → 0 A.D.**

On first launch macOS verifies the game, which can take a minute or two. If you see a prompt saying the app was downloaded from the internet, click **Open**.

### Option 2: Homebrew

One command in Terminal:

```bash
brew install --cask 0-ad
```

Or run the script from this repository. It checks for Homebrew and free disk space, then installs the game:

```bash
./install-macos.sh
```

### Uninstall

```bash
brew uninstall --cask 0-ad
```

If you installed from the DMG, move **0 A.D.** from **Applications** to the Trash. Settings and saved games live in `~/Library/Application Support/0ad`.

## How to play

Full guide: [docs/how-to-play.md](docs/how-to-play.md)

The essentials:

- **Left click** selects. Click and drag to select every unit inside the box.
- **Right click** gives an order. On the ground units walk, on a tree they chop wood, on an enemy they attack.
- If you are new, set the opponent to **Very Easy** or **Sandbox**.

![A base with houses built](media/baza.jpg)

## Playing with friends

The main menu has a **Multiplayer** section:

- **Game Lobby** is the public online lobby. Create a free account and find other players.
- **Host Game / Join Game** lets one person host while the others connect by IP address. This is the easiest route for computers on the same Wi-Fi.

Everyone must run the same game version (0.28.0). The game runs on Windows, Linux and Mac, and they can all play together.

## Our own changes

0 A.D. is changed through mods: small folders of scripts and data files that the game loads on top of the original, with no need to rebuild the engine. Any changes we make will be published in the [`mods/`](mods/) folder of this repository.

## About

0 A.D. is made by the volunteer team at [Wildfire Games](https://play0ad.com). This repository is unofficial and is not affiliated with Wildfire Games.

- Official site: <https://play0ad.com>
- Source code: <https://gitea.wildfiregames.com/0ad/0ad>
- Licenses and credits: [NOTICE.md](NOTICE.md)
