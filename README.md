# Ambergris

The kids are asleep. The machines are awake.

Ambergris is a small technology modpack for Minecraft 1.21.1 on NeoForge, made for the quiet hour after bedtime. Mekanism, Applied Energistics 2, the Direwolf20 automation mods, proper storage, maps and a stack of small conveniences that keep a short session moving. 74 mods, no shaders, no questbook and no 300-mod reading list.

It is built and tested on an Apple M1 MacBook Pro with 8 GB of memory and a 4 GB game heap.

Pack page: https://inabdito.eu/games/ambergris/ · Source and releases: https://github.com/tiagojct/ambergris-modpack

## What a quiet hour looks like

Hold Left Option, tap a log, and the whole tree comes down while the leaves give up at once. Hold it on a stone vein with a pickaxe and clear the vein in one go. Drop the haul into a Sophisticated chest, sort it with a middle click, check the map, and you are back to the good part. JEI answers recipe questions. Waystones mark home. When the clock says midnight, save and quit; nothing is waiting to punish you tomorrow.

## Why this pack

- 74 mods, not 300. Enough tech to fill an evening, small enough to understand without a wiki tab open. A wiki tab is allowed, though.
- Kind to a modest machine. Tested on an M1 MacBook Pro with 8 GB, with 4 GB allocated to the game. No shaders, and dynamic lights run in slow mode.
- The fiddly parts are already set up. Vein mining on logs, ores and stone; fast leaf decay; right-click harvesting; key bindings that stay out of each other's way.
- Company for the quiet. Maps, waypoints, compasses, backpacks, sleeping bags and a trash slot. The world still makes sense after a week away.

## Install

- Modrinth App: search for Ambergris and install version 0.2.0.
- Prism Launcher 12: Add Instance > Import, then select `ambergris-0.2.0.mrpack` from the Releases page or `dist/`.
- Minecraft 1.21.1, NeoForge 21.1.268, Java 21. Allocate 4 GB. Singleplayer or LAN.
- Known issue: do not use Prism Launcher's join-world-on-launch option (or `--world`) with this pack. Inventory Profiles Next 2.2.5 crashes on that quick-play path. Launch to the title screen and pick the world there.

## Controls

The pack ships these bindings. Change them in Options > Controls if you like; the defaults are chosen so the important ones do not clash.

| Key | Action | Mod |
|---|---|---|
| Left Option (hold) | Vein mine (hold and break a block); scroll to change pattern, Shift + scroll to change width and depth | VeinMiner |
| Right Option | Pattern config screen | VeinMiner Hotkey |
| B | Open backpack | Sophisticated Backpacks |
| C | Move items between backpack and the container you look at | Sophisticated Backpacks |
| Option + Z / Option + X | Toggle backpack upgrades 1 and 2 | Sophisticated Backpacks |
| Middle mouse button | Sort a Sophisticated storage menu | Sophisticated Core |
| M | World map | Xaero's World Map |
| O | New waypoint | Xaero's Minimap |
| U | Waypoint list | Xaero's Minimap |
| Y | Minimap settings | Xaero's Minimap |
| Z | Enlarge minimap | Xaero's Minimap |
| G (hold, over an item) | Open the guide | AE2 (GuideME) |
| V | Switch tool ability | Just Dire Things |
| N | Change mode of the held Mekanism item | Mekanism |
| Shift + N | Item description | Mekanism |
| Shift + V / G / J / B | Helmet, chest, legs, boots mode | Mekanism |
| Shift + H | Show or hide the HUD | Mekanism |
| Option + G | Gadget settings | Building Gadgets 2 |
| Option + U | Undo | Building Gadgets 2 |
| Option + H | Anchor | Building Gadgets 2 |
| Option + R | Range | Building Gadgets 2 |
| T (in inventory) | Show or hide the trash slot | TrashSlot |
| K (in crafting grid) | Compress items | Crafting Tweaks |
| C or I (over a module, in the router menu) | Configure module, module info | Modular Routers |

In menus, JEI uses R (recipe), U (uses), A (bookmark) and Ctrl + F (search). These keys work only in menus.

## What is inside

Performance: Sodium, Sodium Extra, Reese's Sodium Options, Lithium, FerriteCore, ModernFix, ImmediatelyFast, Entity Culling, More Culling, Dynamic FPS.

Tech: Mekanism, Mekanism Generators, Mekanism Tools, Mekanism Additions, Applied Energistics 2, Applied Energistics 2 Wireless Terminals, Applied Mekanistics, Powah, Modular Routers, LaserIO, Just Dire Things, Mining Gadgets, Building Gadgets 2.

Storage, inventory and interface: Sophisticated Storage, Sophisticated Backpacks, Sophisticated Core, Inventory Profiles Next, libIPN, Mouse Tweaks, Crafting Tweaks, TrashSlot, JEI, Jade, Jade Addons, Polymorph, AppleSkin, Controlling, Searchables, Just Enough Resources, Enchantment Descriptions, Shulker Box Tooltip.

Maps and travel: Xaero's Minimap, Xaero's World Map, Waystones, Nature's Compass, Explorer's Compass, NetherPortalFix.

Building, mining and farming: VeinMiner, VeinMiner Hotkey, Right Click Harvest, Leaves Be Gone, Clumps, Easy Anvils, Easy Magic, Torchmaster, Carry On, Comforts.

Cosmetic: Model Gap Fix, 3D Skin Layers, BetterF3, Sodium Dynamic Lights.

Libraries: Architectury API, Balm, Bookshelf, Cloth Config, GuideME, JamLib, Kotlin for Forge, KotlinLangForge, MezzConfig, Puzzles Lib, Prickle, TxniLib, Sodium Options API.

## A few settings worth knowing

- VeinMiner works on three groups: Ores (`#c:ores`, pickaxes), Logs (`#minecraft:logs`, axes) and Stone (`#minecraft:base_stone_overworld`, pickaxes). A use breaks up to 64 blocks, has no cooldown, breaks them at once and uses durability for each block. It requires the correct tool and has no hunger cost. Anonymous metrics are off.
- Sodium Dynamic Lights uses mode SLOW. Set it to OFF in its config if you want more frames.
- Render distance 10 and simulation distance 10 in the tested setup. Lower either on slower machines.
- The key bindings, these settings and the VeinMiner pattern list live in `overrides/` in the pack.
- Singleplayer and LAN are tested. Dedicated servers are not.

## Credits and license

The mods remain under their own licenses. The full list with versions, authors, licenses and links is in `MODS.md`.

Four Direwolf20 mods are bundled in `overrides/mods/` because they are not published on Modrinth. They are unmodified author builds under the MIT license:

| Mod | Version | Authors | Source |
|---|---|---|---|
| Building Gadgets 2 | 21.1.1 | Direwolf20 | https://github.com/Direwolf20-MC/BuildingGadgets2 |
| Just Dire Things | 1.5.7 | Direwolf20 | https://github.com/Direwolf20-MC/JustDireThings |
| LaserIO | 1.9.11 | Direwolf20, ErrorMikey | https://github.com/Direwolf20-MC/LaserIO |
| Mining Gadgets | 1.18.8 | Direwolf20, ErrorMikey | https://github.com/Direwolf20-MC/MiningGadgets |

Icon and banner were drawn for this pack with `design/make_assets.py`. The typeface is Bricolage Grotesque (SIL OFL 1.1; license in `design/fonts/OFL.txt`). Palette: night petrol, lamp amber, cream.

Pack configuration, documentation and artwork are released under the MIT License. See `LICENSE`.
