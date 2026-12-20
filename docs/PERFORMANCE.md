# Reflection optimization validation

The optimization preserves reflection resolution, march/refinement budgets,
material quality, cloud quality and all profile defaults.

- With exactly zero sky-light weight, translucent Overworld reflections skip
  sky/sun/cloud/star calculations whose result would be multiplied by zero.
  The original terrain reflection RGB, alpha and unlit background blend remain.
  Positive sky-light weights and the composite WSR background keep their path.
- Ray marching reconstructs and tests exactly the same points. The distance from
  the start to the reconstructed terrain point is evaluated after tracing, once,
  rather than overwritten at every depth sample. Rays with no depth sample keep
  their original zero distance. Hit tests, refinements and edge fades are unchanged.

## Regression checks

On macOS run `python3 scripts/check_reflection_optimization_gpu.py`. This first
executes the existing full water GPU suite, then compares actual reflection GLSL
against development commit `5f6fd03994b0edee3cf807306b2067d09b7bcc03` in the same
OpenGL context. It requires repository history containing that commit.

The comparison covers 10,368 cases: regular/DH water paths; sky-only/Potato/Medium
reflection modes; three detail levels; sky effects enabled/disabled; water and
non-water materials; zero, tiny and positive sky weights; terrain/sky depth;
dither extremes; zero-W and off-screen rays. RGB, alpha and reflection distance
must agree within `1e-6`. Instrumented sky/cloud fixtures also verify that zero
sky weight removes their calls and positive weights retain the original calls.
Atmosphere/cloud functions use controlled fixtures; this is not a full-scene
image comparison or a Minecraft runtime test.

Run `scripts/check_rain_solar_preprocess.py`, `scripts/check_voxy.py`,
`scripts/check_26_4_compatibility.py` and `scripts/validate_canonical.py` for the
existing compilation, version parity and package checks. The GPU checks are
isolated native macOS OpenGL checks, not Iris Vulkan tests.

## Measuring the 5% FPS target

No Minecraft FPS gain has been measured or guaranteed. Shader compiler decisions,
screen coverage and CPU/GPU bottlenecks determine the practical benefit; caves
with reflective water and zero sky contribution are the main fast-path case.

Compare the baseline and optimized ZIPs in the same Minecraft/Iris installation:

1. Keep resolution, profile, render distance, resource packs, position/view,
   time, weather, mods and frame limits identical. Disable VSync/FPS caps for
   this comparison and let chunk loading and shader compilation finish.
2. After warmup, capture at least 60 seconds per run, alternating baseline and
   optimized versions for three pairs. Include a cave with water/lights, an open
   river and rain; test Medium and High independently.
3. Compare median frame times as well as FPS and low-percentile performance.
   FPS improvement is `(optimized FPS / baseline FPS - 1) * 100`.
4. Record each scene separately. A measured 5% improvement in one scene does
   not establish a 5% improvement everywhere. If results do not exceed normal
   run-to-run variance, do not attribute a gain to the optimization.
