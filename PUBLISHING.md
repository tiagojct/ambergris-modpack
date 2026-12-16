# Publishing Ambergris on Modrinth

Status: release candidate ready. Public repository and release are live; uploading to Modrinth and filling its permissions page are manual steps on the website.

## Live links

- Repository (public, MIT): https://github.com/tiagojct/ambergris-modpack (the name `ambergris` was already taken by an older archived repo)
- Release v0.2.0: https://github.com/tiagojct/ambergris-modpack/releases/tag/v0.2.0
- Pack page: https://inabdito.eu/games/ambergris/

## Files

- `dist/ambergris-0.2.0.mrpack`: upload this file as version 0.2.0.
  - SHA-256 `e742e9bb4d541c691d3f319a02d57a9a4d647a9e79f054ccd286380d5a0a36a3`
  - SHA-1 `05b1e047c1aa0ecfa6df0191e04de02ad4c0228b`
  - 70 files linked to Modrinth CDN, plus `overrides/` with 9 files: the 4 bundled Direwolf20 mods, VeinMiner settings/groups/patterns, Sodium Dynamic Lights config and the key-binding `options.txt`.
  - 74 mods in total (70 Modrinth jars + 4 bundled jars). All jars match the tested instance by SHA-1.
- `pack-icon.png`: 512 x 512 square icon (amber whale, crescent moon, night sea) drawn from `design/make_assets.py`. Replace it only if you want to drop the new identity.
- `pack-banner.png`: 1280 x 720 gallery banner. Upload it as the first Modrinth gallery image. Alt text: `Ambergris banner: a pixel-art amber whale above a dark teal sea under a crescent moon, with a tiny lit workshop on the shore and the words "The kids are asleep. The machines are awake."`
- `README.md`: description text for the Modrinth page (it also works as the repository README).
- `MODS.md`: complete credits table with versions, authors, licenses and links.
- `DESIGN.md` and `design/make_assets.py`: palette, type, copy rules and source for the icon and banner. Font license: `design/fonts/OFL.txt`.
- `overrides/`: source of the override files packed into the mrpack. All are already inside `dist/ambergris-0.2.0.mrpack`; no rebuild was needed for the design pass.

## Project fields

- Project type: Modpack
- Name: Ambergris
- Slug: `ambergris` (free on Modrinth on 2026-12-16)
- Summary: `A small Minecraft 1.21.1 NeoForge tech pack for the quiet hour after bedtime: 74 mods, Mekanism, AE2, tested on 8 GB.`
- Categories: technology, lightweight, optimization (optional)
- Environment: client required; dedicated server not supported/tested
- Description: contents of `README.md`
- Icon: `pack-icon.png`
- Gallery: `pack-banner.png` first, with the alt text above
- License: MIT (`LICENSE`). The mods keep their own licenses; the pack's own configurations, documentation and artwork are MIT.
- Links for the Modrinth project Links panel:
  - Issue tracker: https://github.com/tiagojct/ambergris-modpack/issues
  - Source code: https://github.com/tiagojct/ambergris-modpack
  - Wiki page: https://inabdito.eu/games/ambergris/
  - Discord invite: leave empty (there is no Discord)
- Homepage: https://inabdito.eu/games/ambergris/

## Version 0.2.0 changelog

```
First public version.

- 74 mods for Minecraft 1.21.1 on NeoForge 21.1.268: Mekanism, Applied Energistics 2, storage and map tools, performance mods and small quality-of-life additions.
- VeinMiner replaces FTB Ultimine. Ores, logs and stone veins work with Left Option held, up to 64 blocks per use.
- Applied Energistics 2 Wireless Terminals is downloaded from Modrinth.
- Includes tuned key bindings and VeinMiner and Sodium Dynamic Lights settings.
- Sodium Dynamic Lights runs in SLOW mode for better frame rates on 8 GB machines.
```

## External content permissions

The mrpack stores these files in `overrides/mods/`, so Modrinth withholds version 0.2.0 until the permissions page is filled. For each file choose "License" and enter the source URL; all four are MIT:

| File | Project | License | Source |
|---|---|---|---|
| `buildinggadgets2-21.1.1.jar` | Building Gadgets 2 21.1.1 | MIT | https://github.com/Direwolf20-MC/BuildingGadgets2 |
| `justdirethings-1.5.7.jar` | Just Dire Things 1.5.7 | MIT | https://github.com/Direwolf20-MC/JustDireThings |
| `laserio-1.9.11.jar` | LaserIO 1.9.11 | MIT | https://github.com/Direwolf20-MC/LaserIO |
| `mininggadgets-1.18.8.jar` | Mining Gadgets 1.18.8 | MIT | https://github.com/Direwolf20-MC/MiningGadgets |

Each jar contains its own license file. The mods are unmodified copies from the authors' CurseForge releases.

## Steps

1. On modrinth.com, create a project, upload `pack-icon.png`, paste `README.md` into the description, and set the fields above, including the Links panel.
2. Upload `pack-banner.png` as the first gallery image.
3. Create version `0.2.0`, upload `dist/ambergris-0.2.0.mrpack`, paste the changelog and submit it.
4. Open the project Permissions page. Resolve the four bundled files with the table above.
5. Submit the project for review. Once approved, the version becomes public.

## Rebuild

Run `python3 -I build-mrpack.py 0.2.1` (or another version) to rebuild. `build-mrpack.py` pins Polymorph 1.2.0+1.21.1 and MezzConfig 0.7.3 to match the tested instance, resolves required dependencies from Modrinth, and packs everything in `overrides/` into the mrpack.

## Known issue

Prism Launcher's join-world-on-launch option (also `--world`) crashes Inventory Profiles Next 2.2.5 on this pack during the loading screen. Launch to the title screen and select the world in game. Quick play on the Modrinth App has not been tested.
