#!/usr/bin/env python3
"""Compare version-selected rendering calculations; not an Iris runtime test."""

import itertools
import re

import check_water_preprocess as water


def tokens(source):
    return re.findall(r"\w+|[^\s]", re.sub(r"/\*.*?\*/|//[^\n]*", "", source, flags=re.S))


stages = (
    "gbuffers_terrain.fsh",
    "gbuffers_water.fsh",
    "dh_water.fsh",
    "gbuffers_weather.fsh",
    "gbuffers_line.vsh",
    "shadow.vsh",
    "gbuffers_clouds.fsh",
    "deferred1.fsh",
    "composite.fsh",
    "composite1.fsh",
)
count = 0
for dimension, (profile, options), platform, stage in itertools.product(
    ("world0", "world-1", "world1"), water.profiles.items(), ("mac", "other"), stages
):
    path = water.ROOT / dimension / stage
    # clang is only the macro preprocessor; Iris handles GLSL extensions itself.
    # These paths must retain the same calculations, uniforms and constants.
    variants = [
        tokens(water.preprocess(path, options, platform, version))
        for version in (260300, 260400)
    ]
    assert variants[0] == variants[1], (dimension, profile, platform, stage)
    count += 1
print(f"26.3/26.4 rendering token parity passed: {count} variants, all seven profiles.")
print("Does not execute Iris transformations, Minecraft, Vulkan or optional mod runtimes.")
