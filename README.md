# Lumina Shader: Event Horizon

<p align="center">
  A cinematic Minecraft: Java Edition shader pack built around advanced
  lighting, atmospheric depth, and a complete cosmic overhaul of the End.
</p>

<p align="center">
  <a href="https://github.com/benjamincalledur10-bit/Lumina_Shader_Event_Horizon/releases/latest"><img alt="Latest GitHub release" src="https://img.shields.io/github/v/release/benjamincalledur10-bit/Lumina_Shader_Event_Horizon?style=for-the-badge"></a>
  <a href="https://github.com/benjamincalledur10-bit/Lumina_Shader_Event_Horizon/releases/latest"><img alt="GitHub downloads" src="https://img.shields.io/github/downloads/benjamincalledur10-bit/Lumina_Shader_Event_Horizon/total?style=for-the-badge&logo=github&label=GitHub&cacheSeconds=172800"></a>
  <a href="https://modrinth.com/shader/lumina-shader-event-horizon"><img alt="Modrinth downloads" src="https://img.shields.io/modrinth/dt/9gxVXUDr?style=for-the-badge&logo=modrinth&label=Modrinth&cacheSeconds=172800"></a>
  <a href="https://www.curseforge.com/minecraft/shaders/lumina-shaders-event-horizon"><img alt="CurseForge downloads" src="https://img.shields.io/curseforge/dt/1481177?style=for-the-badge&logo=curseforge&label=CurseForge&cacheSeconds=172800"></a>
</p>

Download counters are refreshed automatically every 48 hours.

## Download

Use one of the official distribution pages:

- [GitHub Releases](https://github.com/benjamincalledur10-bit/Lumina_Shader_Event_Horizon/releases/latest)
- [Modrinth](https://modrinth.com/shader/lumina-shader-event-horizon)
- [CurseForge](https://www.curseforge.com/minecraft/shaders/lumina-shaders-event-horizon)

The current stable release is **v1.4.1 — Performance & Compatibility Update**,
targeting Minecraft **1.8–26.4.1**.
Keep downloaded `.zip` files compressed when installing them.

## Highlights

- **Event Horizon End overhaul:** a world-space black hole with an accretion
  disk, gravitational lensing, photon ring, and dedicated End lighting.
- **White Hole counterpart:** a luminous opposite pole with optional cinematic
  anamorphic light rays.
- **Volumetric atmosphere:** multi-octave clouds, powder scattering, fog,
  auroras, rainbows, stars, and dimension-specific effects.
- **Advanced lighting:** volumetric light shafts, colored lighting, shadows,
  ambient occlusion, reflections, and PBR material support.
- **Cinematic post-processing:** bloom, temporal anti-aliasing, depth of field,
  color grading, vignette, and lens effects.
- **Scalable profiles:** presets ranging from Potato to Ultra, with additional
  controls for users who want to tune individual effects.
- **Extended rendering support:** dedicated shader programs for Distant
  Horizons terrain and water.

## Compatibility

| Component | Support |
| --- | --- |
| Game | Minecraft: Java Edition 1.8 through 26.4.1 |
| Shader loaders | Iris for modern versions; OptiFine for supported legacy versions |
| Rendering profiles | Potato, Very Low, Low, Medium, High, Very High, Ultra |

[Iris](https://www.irisshaders.dev/) is recommended for modern Minecraft
versions, including 26.4 (Iris 1.12.4) and 26.4.1 (Iris 1.12.5). Install a loader
build matching your Minecraft version;
the shader pack does not run in vanilla Minecraft without a shader loader.
The same pack contains legacy and modern rendering paths, selected automatically.
Individual effects depend on loader and hardware capabilities.

The 26.4 compatibility target has preprocessing, GLSL compilation and isolated
macOS OpenGL regression coverage. See [26.4 validation](docs/MINECRAFT_26_4.md).
Minecraft 26.4.1 functionality has been confirmed by the maintainer in-game on
Apple M4 / Iris 1.12.5 / MoltenVK. Full scenario coverage, all GPU/OS combinations
and optional mod runtimes remain unverified.
Performance depends on resolution,
render distance, selected profile, resource packs, and GPU.

## Installation

1. Install [Iris](https://www.irisshaders.dev/) or a compatible OptiFine
   version.
2. Download `Lumina_Event_Horizon.v1.4.1.zip` from an official source above.
3. Open Minecraft and go to **Options > Video Settings > Shader Packs**.
4. Open the shader-pack folder and place the downloaded ZIP inside it. Do not
   extract the archive.
5. Return to Minecraft, select **Lumina Event Horizon**, and apply the settings.
6. Start with the High or Medium profile, then adjust quality for your hardware.

The default shader-pack directory is usually:

```text
~/.minecraft/shaderpacks
```

## Cinematic autofocus

Open **Shader Settings > Cinematics > Focus & Depth of Field**, set **Blur Mode**
to **Cinematic Autofocus**, and leave **Depth of Field Focus** on **Automatic**.
The center focus plane and foreground stay sharp while the background blurs.
Adjust **Autofocus Blur Strength** and **Cinematic Blur Quality** to taste.
Cinematic quality (64 samples) is the default; Ultra (96 samples) is available
for smoother contours at a higher GPU cost. The quality control also applies to
Distance Blur and legacy Depth of Field. Filtering scales with render resolution.
The effect is off by default. Motion blur has been removed.
Visual verification in Minecraft is still pending.

## Configuration tips

- Reduce cloud quality, shadow distance, reflections, and light-shaft quality
  first when targeting higher frame rates.
- Use Very High or Ultra for screenshots only if your GPU has enough headroom.
- If a resource pack provides PBR textures, select the matching material mode
  in the shader settings.
- Reset the shader profile after upgrading if old per-version settings produce
  unexpected visuals.

## Development

**v1.4.1 — Performance & Compatibility Update** includes reflection optimizations
and Minecraft 26.4/26.4.1 validation documented in [CHANGELOG.md](CHANGELOG.md).
See [performance validation](docs/PERFORMANCE.md) for the scope of the comparisons.
Voxy remains experimental;
its Windows/Linux runtime validation and broader frame-time testing are pending.

- Published versions are pinned by release tags; `main` remains the baseline
  until a separate development-branch merge is approved.
- `luminahorizondev` is used for development and validation before a release.
- The canonical source is `Lumina_Event_Horizon_v1.3.7_Real_Extracted/`; its
  historical directory name does not indicate the current pack version.
- Run `python3 scripts/validate_canonical.py` before packaging or pushing.
- Every release is documented in [CHANGELOG.md](CHANGELOG.md).
- Bugs and reproducible visual issues can be reported through
  [GitHub Issues](https://github.com/benjamincalledur10-bit/Lumina_Shader_Event_Horizon/issues).

When reporting a problem, include the Minecraft version, shader loader and
version, GPU, graphics-driver version, active shader profile, and screenshots or
logs when available.

## Credits

- **Main developer:** Benjiaa
- Lumina Event Horizon is based on
  [Complementary Reimagined](https://www.complementary.dev/shaders/).

## Community and support

- [Discord community](https://discord.gg/JK6rTQ9T)
- [Support development on Ko-fi](https://ko-fi.com/lumina_dev/goal?g=0)

## License

Lumina Shader: Event Horizon is a Modified Pack distributed under the
[Complementary License Agreement 1.6](License.txt). The unchanged license is
also included inside every downloadable shader ZIP, as required by the original
pack's terms. Review it before redistributing, including the shader in a
modpack, or creating another modified pack.

### Experimental Voxy support

The development branch includes an experimental Windows/Linux Voxy adapter for
terrain and simplified distant water. Minecraft runtime validation is pending.
See [Voxy requirements and limits](docs/VOXY.md) and the
[rendering-mod compatibility review](docs/MOD_COMPATIBILITY.md).

### Rain impacts control

Use **Surface Materials → Water → Rain Impacts** to toggle nearby rain-impact
rings on water. Medium and higher profiles enable them by default. The control
is separate from terrain **Rain Puddles**, wind waves and shoreline foam;
it does not add impact rings to experimental distant Voxy water.
