# Minecraft 26.4 and 26.4.1 compatibility

The v1.4.1 pack targets Minecraft 26.4 with Iris 1.12.4 and 26.4.1 with Iris 1.12.5. No rendering GLSL,
quality defaults or visual effects were changed for this compatibility update.
Published v1.4.0 artifacts and tags are unchanged. The maintainer confirmed
26.4.1 in-game on Apple M4 with Iris 1.12.5 and MoltenVK; this is not
certification of every profile, scene, device or mod combination.

## Reproducible checks

Install Python 3, a C preprocessor (clang or cpp), and glslangValidator. Run:

```sh
python3 scripts/validate_canonical.py
LUMINA_MC_VERSION=260400 LUMINA_IRIS_VERSION=11204 python3 scripts/check_rain_solar_preprocess.py
LUMINA_MC_VERSION=260400 LUMINA_IRIS_VERSION=11204 python3 scripts/check_voxy.py
python3 scripts/check_26_4_compatibility.py
```

The water preprocessor is included by the compilation checks. Set
`LUMINA_MC_VERSION=260300 LUMINA_IRIS_VERSION=10900` to exercise the older loader
path separately. Actions runs all three environments (26.3, 26.4 and 26.4.1). The parity check compares 26.3
and 26.4 tokens at a fixed Iris version, covering all seven profiles, three
dimensions and Mac/desktop feature paths; it does not compare images.

On macOS, also run:

```sh
python3 scripts/check_rain_solar_gpu.py
python3 scripts/check_water_beta3_gpu.py
python3 scripts/check_voxy.py --gpu
```

These execute isolated shader calculations on native OpenGL. They do not launch
Minecraft or reproduce the complete Iris transformation and rendering pipeline.

## Completed local validation

- Canonical package: 389 shader files, 738 includes, 412 package files.
- Both version/loader environments: 640 water preprocessing configurations,
  410 rain/solar GLSL variants, 36 Voxy patches and 66 Voxy depth consumers.
- Version parity: 420 variants across all seven profiles and three dimensions.
- Native macOS OpenGL: water/reflections in all dimensions, transmission and
  depth, animation, shoreline foam, rain impacts, terrain puddles, bloom and
  continuous solar/shadow axes.
- Isolated Voxy GPU: depth bridge, all dimensions/faces, dry/rain and solar phases;
  opaque/glass/water/emission IDs. This is not a Voxy runtime test.

## Loader contract and limits

Iris encodes Minecraft 26.4 as `MC_VERSION=260400` and Iris 1.12.4 as `11204`.
The existing forward-depth sampler names and line attributes must be preserved:
Iris handles reverse-depth conversion, matrices and vertex attribute injection.
Manually inverting depth again would change rendering incorrectly.

Reviewed upstream Iris 26.4 commit `4f8a33f5ef82dc4916fcc35138edd8b0961e13e4`:
[standard macros](https://github.com/IrisShaders/Iris/blob/4f8a33f5ef82dc4916fcc35138edd8b0961e13e4/common/src/main/java/net/irisshaders/iris/gl/shader/StandardMacros.java),
[depth transformation](https://github.com/IrisShaders/Iris/blob/4f8a33f5ef82dc4916fcc35138edd8b0961e13e4/common/src/main/java/net/irisshaders/iris/pipeline/transform/transformer/DepthTransformer.java),
[vanilla transformation](https://github.com/IrisShaders/Iris/blob/4f8a33f5ef82dc4916fcc35138edd8b0961e13e4/common/src/main/java/net/irisshaders/iris/pipeline/transform/transformer/VanillaCoreTransformer.java).

Full Minecraft scenario coverage, Vulkan translation across devices, GPU/OS combinations, performance,
and version-matched Voxy/Distant Horizons/Flywheel integrations are not certified.
Voxy remains experimental; contract tests are not evidence that a compatible
Voxy release exists for every Minecraft version.

Before claiming complete runtime compatibility, use a matching Iris installation
to test pack loading/reloading, all profiles, all dimensions, sunrise/night/rain,
above/below-water rendering, shadows, block/entity materials and optional mods
separately. Keep the Minecraft/Iris log and exact driver/mod versions with results.
