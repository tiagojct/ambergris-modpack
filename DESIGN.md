# Ambergris design identity

## Idea

The after-bedtime workshop. The house is dark and quiet, the desk lamp is on, and one small machine is still humming. The visual world is a pixel-art night sea in petrol teal with an amber whale (ambergris) and a single lit window on the shore. The tone is a friend showing you a neat setup after the kids are asleep: warm, specific, lightly funny, never loud.

## Direction contract

- THESIS: A small tech pack for the quiet hour after bedtime. The public page should feel like a warm lamp in a dark house, not a neon gaming banner or a 300-mod wall of logos.
- OWN-WORLD: Deep petrol teal bands, lamp amber and cream pixel light, hard square pixels at an 8 px grid, Bricolage Grotesque at heavy weight for the name and calm medium weights for copy. One recurring subject: an amber sperm whale in a night sky, spouting a constellation of cream sparks, with a tiny lit workshop on the horizon.
- STORY: A tired parent sees themselves in the line "The kids are asleep. The machines are awake.", understands that the pack is small and already set up, and installs it because it promises a good hour rather than a second job.
- FIRST VIEWPORT: On the banner, a left-hand type stack (eyebrow, "Ambergris", two-line amber tagline, meta line) sits against the dark sky while the whale, crescent moon and warm window fill the right half above a quiet sea. On the Modrinth page, the icon, name, tagline and opening paragraph do the same job before any list appears.
- FORM: Authored pixel-art scene and type-led poster for the banner, square pixel emblem for the icon, and short warm sections for the page copy. No generated hero soup, no stock grass block.
- FINISH: Every raster is reproducible from `design/make_assets.py` and has been checked at full size and small thumbnail size.

## Palette

| Role | Hex | Use |
|---|---|---|
| Night | `#07131A` | top sky band, silhouettes |
| Deep petro | `#0A1B24` | sky base |
| Petro | `#0D242E` | mid sky |
| Sea | `#091D26` | sea ground |
| Sea lift | `#0F2D38` | wave dashes |
| Sea light | `#184452` | wave accents |
| Amber | `#F3A639` | whale body, moon, heading accent |
| Amber light | `#FFD37D` | whale highlight, belly |
| Amber dark | `#BF6C20` | reflections, shadow detail |
| Cream | `#F8E8C4` | wordmark, small sparks |
| Mint | `#97BEB6` | star accents, meta line |

## Typography

Bricolage Grotesque variable font (SIL OFL 1.1, `design/fonts/OFL.txt`).

- Wordmark and banner title: weight 800, optical size 96, width 92.
- Tagline: weight 500, 34 px on the 1280 x 720 banner.
- Eyebrow and meta: weight 500 to 600, tracked uppercase.
- Public copy: plain prose and tables, no emojis.

## Assets

- `pack-icon.png`: 512 x 512. An amber whale under a crescent moon with star spray, reflections on dark water. 64-cell pixel art scaled 8x for crisp pixels.
- `pack-banner.png`: 1280 x 720. Left type stack and right pixel sea with whale, moon, workshop window. Use as the first Modrinth gallery image.
- Sources: `design/make_assets.py`. Rebuild with `uv run --with pillow python3 design/make_assets.py`.

## Copy rules

- Warm and lightly funny, like a friend talking after the kids are asleep. Adult, never bro-ish.
- Specific over superlative: 74 mods, 8 GB, M1 MacBook Pro, 4 GB heap, Left Option, 64 blocks.
- No fake testimonials, download counts or benchmarks.
- Avoid AI tells listed in Tiago's prose rules: no "not X, it's Y", no magic adverbs, no signposted conclusions, no emoji.
