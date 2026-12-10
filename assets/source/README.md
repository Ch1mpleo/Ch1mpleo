# Profile artwork

- `destroyer.webp`: existing Marathon Destroyer game render, retrieved unchanged from [MarathonDB](https://api.marathondb.gg/assets/runners/destroyer/hero.webp), [character page](https://marathondb.gg/runners/destroyer/), 2026-12-10. Character/artwork belongs to Bungie. The banner embeds these original bytes, using native SVG layout, a grayscale filter, and gradients.
- Deku's existing Tenor GIF remains at its original URL in the profile README, with its colors and animation intact.
- `../fonts/Anton-Regular.ttf`: Anton by Vernon Adams, distributed under the SIL Open Font License in `../fonts/OFL.txt`. Source: [Google Fonts](https://github.com/google/fonts/tree/main/ofl/anton). Display lettering is converted to paths so the profile has no external font dependency.
- `va-mark.svg`: Viet Anh's original VA identity artwork, copied unchanged from `E:/visual-portfolio/public/icons/va-mark.svg`. Its two paths also match `src/utils/brand-marks.ts` in that portfolio. The banner and divider reuse this exact geometry with a local fill color.
- The SVG layout is original profile work.

Rebuild the SVG assets from the repository root:

```sh
uv run --with fonttools python scripts/build-profile-assets.py
```

The build also updates the README's desktop and mobile banner URLs with content hashes, so GitHub requests a fresh image whenever the artwork changes.
