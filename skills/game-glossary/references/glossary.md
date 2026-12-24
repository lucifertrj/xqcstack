# xQc Game-Building Glossary

Complete reference glossary used when prompting and building new games, organized into 5 pillars across all 17 domains. Pick only the techniques that fit the target engine, art style, and frame budget.

---

## Pillar 1: Lighting & Optics

### 1. Lighting
- **Global Illumination & Indirect Bounce:** Global Illumination (GI), Real-time GI, Baked GI, Lightmaps, Light Probes, Irradiance Volumes, DDGI (Dynamic Diffuse Global Illumination), Radiance Cache, Surfel GI, Voxel GI (VXGI), Screen-Space GI (SSGI), Lumen-style Hybrid GI, Multi-Bounce Indirect Light, Color Bleeding
- **Sky & Environment Lighting:** Sky Light, Skylight Occlusion, Bent Normals, Spherical Harmonics (SH) Lighting, Image-Based Lighting (IBL), HDRI Environment Lighting, Physical Sun & Sky, Time-of-Day Lighting
- **Light Types & Shaping:** Directional Light, Point / Spot / Rect / Area Lights, LTC Area Lights, IES Light Profiles, Light Functions / Gobos / Cookies, Emissive Lighting, Practical Lights, Motivated Lighting, Three-Point Lighting, Rim Light, Bounce Card / Fill Light, Light Portals
- **Lighting Architecture & Physical Units:** Clustered Forward / Deferred Lighting, Tiled Lighting, Many-Light Sampling, ReSTIR, MegaLights-style Stochastic Lighting, Light Leaking Prevention, Physically Based Light Units (Lux, Lumens, Candela), Kelvin Color Temperature

### 2. Shadows & Occlusion
- **Shadow Techniques:** Shadow Maps, Cascaded Shadow Maps (CSM), Cascade Blending, Virtual Shadow Maps, PCF Soft Shadows, PCSS (Percentage-Closer Soft Shadows), Contact Shadows, Screen-Space Shadows, Distance Field Shadows, Capsule Shadows, Ray-Traced Shadows, Cloud Shadows, Shadow Bias / Slope Bias
- **Ambient & Local Occlusion:** Ambient Occlusion (AO), SSAO, HBAO+, GTAO, Ray-Traced AO (RTAO), Distance Field AO, Baked AO, Specular Occlusion, Micro-Shadowing, Horizon-Based Occlusion

### 3. Reflections
- **Capture & Screen-Space:** Screen-Space Reflections (SSR), Hi-Z SSR, Stochastic SSR, Reflection Probes, Reflection Captures, Box-Projected / Parallax-Corrected Cubemaps, Planar Reflections
- **Ray-Traced & Specular Response:** Ray-Traced Reflections, Hybrid Reflections (SSR + RT Fallback), Glossy Reflections, Fresnel, Specular Highlights, Specular Anti-Aliasing

### 4. Ray Tracing & Path Tracing
- **Acceleration & Pipeline:** Hardware Ray Tracing, Ray Queries / Inline Ray Tracing, BVH (Bounding Volume Hierarchy), TLAS / BLAS
- **RT Effects:** RT Global Illumination (RTGI), RT Reflections, RT Shadows, RT Translucency, RT Caustics, Path Tracing
- **Sampling & Denoising:** Denoising, SVGF / Temporal Denoiser, NRD-style Denoising, Importance Sampling, Blue Noise Sampling

---

## Pillar 2: Surfaces & Geometry

### 5. Materials & Surfaces
- **Core PBR & Maps:** PBR (Physically Based Rendering), Metallic / Roughness Workflow, Albedo / Base Color, Normal Maps, Detail Normal Maps, Roughness Maps, Height Maps, GGX / Microfacet BRDF, Multi-Scatter Energy Compensation
- **Relief & Layering:** Parallax Occlusion Mapping (POM), Displacement, Tessellation, Micro-Displacement, Triplanar Mapping, Layered Materials, Material Blending, Vertex Color Blending, Height-Based Blending
- **Advanced Shading Models:** Clear Coat, Anisotropy, Sheen, Thin-Film Iridescence, Subsurface Scattering (SSS), Screen-Space Subsurface Scattering, Translucency, Two-Sided Foliage Shading, Transmission
- **Texturing & Decals:** Detail Textures, Texture Atlases, Trim Sheets, Tileable Textures, Texture Bombing / Anti-Tiling, Stochastic Texturing, Decals, Deferred Decals, Mesh Decals, Procedural Materials
- **Surface Storytelling & Aging:** Wear & Tear / Edge Wear, Weathering, Grime / Dirt Masks, Curvature Maps, Wetness / Rain Puddles, Snow Accumulation, Moss / Age Layers

### 6. Geometry & Detail
- **LOD & Modern Geometry:** Level of Detail (LOD), HLOD (Hierarchical LOD), Virtual Geometry (Nanite-style), Meshlets / Cluster Culling, GPU-Driven Rendering, Indirect Draw, Instancing, Hierarchical Instanced Meshes, Impostors, Octahedral Impostors, Billboards, Mesh Simplification
- **Modeling Craft:** Bevel / Chamfer Edges, Weighted Normals, Smoothing Groups, Silhouette Detail, Kitbashing, Modular Assets
- **Culling & Streaming:** Frustum Culling, Occlusion Culling, Hi-Z Occlusion, Distance Culling, Streaming, Virtual Texturing, Runtime Virtual Texturing, Mipmapping, Texture Streaming

---

## Pillar 3: World & Environment

### 7. Atmosphere & Sky
- **Sky & Scattering:** Physical Sky Atmosphere, Rayleigh Scattering, Mie Scattering, Aerial Perspective, Sky Dome, Star Field / Night Sky, Moonlight
- **Fog & Volumetrics:** Height Fog, Exponential Height Fog, Volumetric Fog, Froxel Fog, God Rays / Light Shafts, Crepuscular Rays, Volumetric Clouds, Cloud Shadows
- **Weather & Air:** Weather System, Rain / Snow Particles, Wind System, Dust / Haze, Heat Shimmer

### 8. Water
- **Waves & Motion:** FFT Ocean, Gerstner Waves, Shoreline Waves, Flow Maps, Ripples
- **Optics & Interaction:** Water Caustics, Underwater Fog, Refraction, Foam, Depth-Based Water Color, Water Reflections, Wet Surfaces

### 9. Foliage & Nature
- **Wind & Interaction:** Foliage Wind Animation, Vertex Wind, Pivot Painter, Grass Instancing, Grass Interaction
- **Shading & LOD:** Tree Impostors, Foliage Translucency, Leaf Backlighting, Alpha-to-Coverage, Dithered LOD Transition
- **Scattering & Terrain:** Procedural Scattering, Biome Rules, Ground Cover, Rocks & Debris Scattering, Terrain Blending, Landscape Layers

### 10. World Building
- **Scale & Streaming:** World Partition / Streaming, Open World Streaming, Procedural Content Generation (PCG), Data Layers, Level Instances
- **Terrain & Layout Tools:** Landscape Sculpting, Spline Tools, Road Generation, Set Dressing, Clutter / Props
- **Art Direction & Readability:** Environmental Storytelling, Composition, Leading Lines, Value Hierarchy, Color Scripting, Silhouette Readability, Scale Reference

---

## Pillar 4: Camera, Motion & Feel

### 11. Post-Processing & Camera
- **HDR, Tone Mapping & Color:** HDR Rendering, Tone Mapping, ACES, Filmic Tone Curve, AgX, Color Grading, LUTs, Auto-Exposure / Eye Adaptation, EV100 Exposure, Local Exposure, White Balance
- **Optical & Screen Effects:** Bloom, Lens Flare, Anamorphic Flare, Depth of Field (DoF), Bokeh, Motion Blur, Per-Object Motion Blur, Chromatic Aberration, Vignette, Film Grain, Lens Distortion, Sharpening
- **Camera Systems:** Physical Camera (Aperture, Shutter, ISO), Cine Camera, Focal Length / Sensor Size, Camera Shake

### 12. Animation & Characters
- **Rigging & IK:** Skeletal Animation, Control Rig, IK (Inverse Kinematics), Full-Body IK, Foot IK / Foot Placement, Retargeting
- **Locomotion & State Control:** Motion Matching, Animation Blending, Blend Spaces, State Machines, Root Motion, Motion Warping, Procedural Animation, Additive Animation
- **Physics & Secondary Motion:** Ragdoll, Physical Animation, Cloth Simulation, Secondary Motion
- **Character Fidelity:** Hair / Groom, Strand Hair, Facial Animation, Blend Shapes / Morph Targets, Eye Shading, Skin Shading

### 13. VFX & Physics
- **Particles & Simulations:** Particle Systems, GPU Particles, Niagara-style VFX, Flipbook Textures, Soft Particles, Fluid Simulation, Smoke / Fire Simulation, Screen-Space Effects
- **Destruction & Dynamics:** Destruction, Fracture, Rigid Body Physics, Vehicle Physics, Soft Body, Debris, Impact Effects

### 14. Game Feel
- **Combat & Impact:** Hit Stop, Screen Shake, Juice, Haptics / Rumble
- **Camera & Responsiveness:** Camera Lag / Smoothing, Camera Look-Ahead, Coyote Time, Input Buffering, Animation Canceling, Responsive Controls
- **Motion Principles:** Easing Curves, Squash & Stretch, Anticipation, Follow-Through

### 15. Audio
- **Spatial & Acoustic Modeling:** Spatial Audio, HRTF, Occlusion / Obstruction, Reverb Zones, Convolution Reverb, Ambisonics, Doppler Effect
- **Dynamic & Surface Audio:** Procedural Audio, Adaptive Music, Dynamic Mixing, Footstep Surface Detection, Ambient Soundscapes

---

## Pillar 5: Rendering & Performance

### 16. Anti-Aliasing & Upscaling
- **Temporal & Upscaling:** TAA (Temporal Anti-Aliasing), TSR (Temporal Super Resolution), DLSS, FSR, XeSS, Temporal Reprojection, Jitter, Motion Vectors, Dynamic Resolution, Frame Generation
- **Spatial AA:** MSAA, FXAA, SMAA

### 17. Performance
- **Budgeting & Profiling:** Frame Budget, GPU Profiling, Overdraw Reduction
- **Pipeline & Memory:** Draw Call Batching, Async Compute, Shader Caching, PSO Precaching, Variable Rate Shading, Memory Streaming, Bindless Rendering, Render Graph
