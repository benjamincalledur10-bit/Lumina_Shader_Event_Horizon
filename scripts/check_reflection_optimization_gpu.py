#!/usr/bin/env python3
"""Compare actual reflection GLSL against the pre-optimization development commit.

Uses isolated macOS OpenGL fixtures, not Minecraft FPS or full scene images.
The baseline is pinned so future changes cannot silently redefine the reference.
"""

import ctypes as c
import itertools
import re
import runpy
import subprocess
from pathlib import Path

h = runpy.run_path(str(Path(__file__).with_name("check_water_beta3_gpu.py")))
g, program, draw = (h[k] for k in ("g", "program", "draw"))
repo = Path(__file__).resolve().parents[1]
prefix = "Lumina_Event_Horizon_v1.3.7_Real_Extracted/shaders/lib/materials/materialMethods/"


def baseline(name):
    return subprocess.check_output(
        ["git", "show", "5f6fd03994b0edee3cf807306b2067d09b7bcc03:" + prefix + name],
        cwd=repo,
        text=True,
    )


old_background = baseline("reflectionBackground.glsl").replace(
    "AddBackgroundReflection", "BaselineBackground"
)
old_reflection = re.sub(r"^\s*#include[^\n]*", "", baseline("reflections.glsl"), flags=re.M)
for old, new in (
    ("AddBackgroundReflection", "BaselineBackground"),
    ("GetReflection", "BaselineReflection"),
    ("GetApproxDistance", "BaselineApproxDistance"),
    ("nvec3", "baselineNvec3"),
    ("refDist", "baselineRefDist"),
):
    old_reflection = re.sub(r"\b" + old + r"\b", new, old_reflection)

fixture = h["REFLECTION_FIXTURE"].replace(
    "vec3 GetSky(float", "int skyCalls=0;\nvec3 GetSky(float"
).replace("return vec3(.2,.4,.8);", "skyCalls++;return vec3(.2,.4,.8);").replace(
    "return vec3(.1,.2,.4);", "skyCalls++;return vec3(.1,.2,.4);"
)
fixture += """
uniform float testSkyLight;
vec2 GetStarCoord(vec3 p,float scale){return p.xz*scale;}
vec3 GetStars(vec2 p,float u,float s){return vec3(.01,.02,.03);}
vec4 GetClouds(inout float dep,inout float fade,vec3 offset,vec3 dir,float len,
              float s,float u,float d,vec3 aurora,vec3 nebula){
    skyCalls+=100;return vec4(.4,.5,.6,.25);
}
uniform mat4 gbufferModelViewInverse;
"""

g.glActiveTexture(0x84C3)
g.glBindTexture(0x0DE1, h["depth_texture"])
count = 0
for path, quality, detail, effects in itertools.product(
    ("GBUFFERS_WATER", "DH_WATER"), (0, 1, 2), (0, 2, 3), (False, True)
):
    defines = (f"#define OVERWORLD\n#define {path}\n#define WATER_REFLECT_QUALITY {quality}\n"
               f"#define DETAIL_QUALITY {detail}\n#define AURORA_STYLE 0\n#define NIGHT_NEBULAE 0\n")
    if path == "DH_WATER":
        defines += "#define DISTANT_HORIZONS\n"
    if effects:
        defines += "#define SKY_EFFECT_REFLECTION\n#define VL_CLOUDS_ACTIVE\n"
    p = program(defines + fixture + old_background + old_reflection
                + h["background"] + h["reflection"] + """
out vec4 result;
void main(){
    vec3 n=vec3(0,1,0),v=normalize(testDirection),col=vec3(.1,.2,.3);
    skyCalls=0;
    vec4 before=BaselineReflection(n,testPosition,v,testPosition,length(testPosition),-1.,
        depthtex1,testDither,testSkyLight,.3,1.,n,col,vec3(1),0.);
    int oldCalls=skyCalls;
    skyCalls=0;
    vec4 after=GetReflection(n,testPosition,v,testPosition,length(testPosition),-1.,
        depthtex1,testDither,testSkyLight,.3,1.,n,col,vec3(1),0.);
    vec4 delta=abs(before-after);
    float error=max(max(delta.x,delta.y),max(delta.z,delta.w));
    error=max(error,abs(baselineRefDist-refDist));
    result=vec4(error,float(skyCalls),float(oldCalls),1.);
}
"""
    )
    h["samplers"](p, ("gaux2", "colortex0"))
    h["integer"](p, "depthtex1", 3)
    h["integer"](p, "dhDepthTex1", 3)
    g.glUseProgram(p)
    for name, matrix in (
        ("gbufferProjection", h["projection"]),
        ("gbufferProjectionInverse", h["inverse"]),
        ("dhProjectionInverse", h["inverse"]),
        ("gbufferModelViewInverse", (c.c_float * 16)(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1)),
    ):
        g.glUniformMatrix4fv(g.glGetUniformLocation(p, name.encode()), 1, 0, matrix)
    for depth, skylight, dither, water in itertools.product(
        (0.0, 0.5, 0.995995995995996, 1.0),
        (0.0, 1e-7, 0.25, 1.0), (0.0, 0.5, 1.0), (False, True)
    ):
        h["integer"](p, "mat", (32000 if path == "GBUFFERS_WATER" else 1) if water else 0)
        pixels = (c.c_float * 4)(depth, depth, depth, 1)
        g.glTexImage2D(0x0DE1, 0, 0x8814, 1, 1, 0, 0x1908, 0x1406, pixels)
        for pos, direction in (
            ((0.,-1.,-5.), (0.,-1.,-5.)),
            ((0.,0.,0.), (1.,0.,0.)),
            ((0.,-1.,-5.), (10.,-1.,-1.)),
        ):
            v = draw(p, testPosition=pos, testDirection=direction,
                     testDither=dither, testSkyLight=skylight)
            assert v[0] < 1e-6, (path, quality, detail, effects, depth, skylight, water, v)
            if skylight == 0:
                assert v[1] == 0, v
            else:
                assert v[1] == v[2], v
            count += 1
print(f"Reflection optimization GPU equivalence passed: {count} comparisons; "
      "zero sky weight skips sky/cloud calls, positive weights keep the original path.")
