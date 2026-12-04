# Anton Retro: Old Nintendo 3DS CFW Package (11.17)

**Updated December 2026: Luma3DS v13.5, GodMode9 v2.2.3, and the latest homebrew apps.**

> Companion package for the YouTube tutorial: [How to Homebrew Your Old Nintendo 3DS (11.17)](https://www.youtube.com/@AntonRetro)
> Written guide: [3DS guides on Anton Retro](https://www.antonretro.com/retro/guides?console=3ds)

Everything you need to install **Boot9strap + Luma3DS** custom firmware on a **Old 3DS, 3DS XL or original 2DS** running system version **11.17**, in one download.

## Download

Get the latest zip from **[Releases](../../releases/latest)**: `Anton.Retro.Old.3DS.Boot9strap.11.17.2026.zip`

## Before you start

- For **Old 3DS, 3DS XL or original 2DS** only. Have a New 3DS, New 3DS XL or New 2DS XL? Use [New-3DS-11.17](https://github.com/antonretro/New-3DS-11.17).
- Your system must be on **11.17** (System Settings shows it in the bottom-right corner).
- Back up everything on your SD card to your PC first.
- Use a charged battery or keep the charger plugged in.
- Follow the video step by step. Don't skip steps.

## What's new in this update

| Part | Before | Now |
|------|--------|-----|
| Luma3DS | v13.0 | **v13.5** |
| GodMode9 | older build | **v2.2.3** |
| Checkpoint | older | **5.3.0** |
| Universal-Updater | older | **3.4.1** |
| ftpd | older | **3.2.1** |
| Anemone3DS | older | **3.0.1** |
| GM9Megascript | 2018 | **latest, bundled with GodMode9** |

- Added `config/ssl/cacert.pem` from Luma3DS v13.5 (needed for secure downloads in newer homebrew).
- Removed hShop (`3hs.cia`) from the finalize step. Use **Universal-Updater** to find and install homebrew apps.

## What's in the pack

### Custom firmware and setup files
| File | What it is |
|------|------------|
| `boot.firm` | Luma3DS v13.5, the custom firmware that runs at boot |
| `boot.3dsx` | Homebrew Launcher entry from Luma3DS |
| `boot9strap/boot9strap.firm` + `.sha` | Boot9strap 1.4 |
| `SafeB9SInstaller.bin` | Installs Boot9strap safely |
| `luma/payloads/GodMode9.firm` | GodMode9 v2.2.3, the all-in-one file and system tool |
| `3ds/nimdsphax/` | nimdsphax exploit files for Old 3DS |
| `config/ssl/cacert.pem` | Certificate bundle from Luma3DS |

### Apps installed by the finalize script (`finalize/` folder)
| App | Version | What it does |
|-----|---------|--------------|
| Universal-Updater | 3.4.1 | Keeps your homebrew apps up to date |
| Homebrew Launcher | 1.3 | Opens `.3dsx` homebrew from the HOME Menu |
| FBI | 2.6.1 | Installs `.cia` files, manages titles |
| Checkpoint | 5.3.0 | Backs up and restores game saves |
| Anemone3DS | 3.0.1 | Custom theme manager |
| ftpd | 3.2.1 | Wireless file transfer from your PC |

## How to install

1. Download the zip from **Releases** and extract it on your PC.
2. Copy **everything inside** the extracted folder to the **root** of your 3DS SD card (not into a subfolder).
3. Follow the video to install Boot9strap.
4. Boot into GodMode9 (hold **START** while powering on), press **HOME**, choose **Scripts...**, then **finalize**.
5. Follow the on-screen prompts. Done!

## Troubleshooting

| Problem | Fix |
|---------|-----|
| "Error #01: No Nintendo 3DS folder" | Put the SD card in, boot to the HOME Menu once, wait for "Creating HOME Menu management information", then try again. |
| Black screen when holding START | Make sure `GodMode9.firm` is in `luma/payloads/` on the SD card. |
| Files ended up in a subfolder | Move everything from inside the extracted folder to the SD card root. |
| Stuck on a step | Ask in the comments of the video, or open an [issue](../../issues). Include your model and what you see on screen. |

For anything else, [3ds.hacks.guide](https://3ds.hacks.guide) is the community reference.

## Related packages

| Repo | What it is |
|------|------------|
| [New-3DS-11.17](https://github.com/antonretro/New-3DS-11.17) | Same pack for New 3DS, New 3DS XL or New 2DS XL |
| [3DS_Finalizing](https://github.com/antonretro/3DS_Finalizing) | The finalize apps on their own |
| [Anton-Retro-R4-SDHC-2024](https://github.com/antonretro/Anton-Retro-R4-SDHC-2024) | R4 card setup for DS games |

## Credits

- **Anton Retro**: pack, video tutorial and guides. [YouTube](https://www.youtube.com/@AntonRetro) | [antonretro.com](https://antonretro.com)
- **Luma3DS**: [LumaTeam](https://github.com/LumaTeam/Luma3DS)
- **Boot9strap**: [SciresM](https://github.com/SciresM/boot9strap)
- **GodMode9** and **SafeB9SInstaller**: [d0k3](https://github.com/d0k3/GodMode9)
- **unSAFE_MODE**: [zoogie](https://github.com/zoogie/unSAFE_MODE)
- **FBI**: [Steveice10](https://github.com/Steveice10/FBI)
- **Checkpoint**: [FlagBrew](https://github.com/FlagBrew/Checkpoint)
- **Universal-Updater**: [Universal-Team](https://github.com/Universal-Team/Universal-Updater)
- **ftpd**: [mtheall](https://github.com/mtheall/ftpd)
- **Anemone3DS**: [astronautlevel2](https://github.com/astronautlevel2/Anemone3DS)
- **GM9Megascript**: [annson24](https://github.com/annson24/GM9Megascript)
- **3ds.hacks.guide**: the community guide this pack follows

## Disclaimer

This package is for **personal and educational use only**. Homebrewing may void your warranty. Piracy is not supported. All files are tools made by the open-source homebrew community.
