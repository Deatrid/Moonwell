<!--
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
-->

# Moonwell Repository Page Maintenance

**Russian edition:** [Русский](README.md)

This directory contains the source materials and tools for the project's GitHub repository page: the modular banner source, layer-order manifest, builder, and maintenance rules.

## Directory boundaries

The root `README.md` and `README.en-US.md` remain at the repository root because GitHub uses them as the automatic entry points for the repository page. They reference the assembled local banner from this directory.

The shared `examples/media/` gallery, GitHub Pages landing page `index.html`, central `ASSET_PROVENANCE.toml` registry, and normative `docs/` retain their own responsibilities and are not duplicated here.

## Contents

```text
repository-page/
├── README.md
├── README.en-US.md
├── assets/
│   ├── moonwell-repository-banner.svg       # assembled README SVG
│   └── banner/
│       └── layers/                          # semantic source layers
├── banner/
│   └── manifest.toml                        # canvas, metadata, layer order
└── tools/
    └── build_banner.py                      # build and verification tool
```

## Modular banner construction

The banner is one composition on a shared `1200 × 400` canvas, not a set of unrelated illustrations. Each module is stored as a separate source SVG file with the same dimensions and `viewBox`. The modules are assembled in the explicit order declared by `banner/manifest.toml`; shared definitions belong to the first layer, so subsequent modules are intended to be assembled together rather than rendered independently.

| Layer | Contents |
| --- | --- |
| `assets/banner/layers/01-atmosphere.svg` | Atmosphere, shared gradients, night sky and light haze. |
| `assets/banner/layers/02-celestial.svg` | Sparse stars, one shooting star and the crescent moon. |
| `assets/banner/layers/03-wordmark.svg` | The single Moonwell wordmark. |
| `assets/banner/layers/04-distant-landscape.svg` | Distant ridges and terrain that establish landscape depth. |
| `assets/banner/layers/05-woodland.svg` | A grove of simplified trees with varied crown silhouettes and heights. |
| `assets/banner/layers/06-water-reflection.svg` | Still water and a restrained moon reflection in horizontal ripples. |
| `assets/banner/layers/07-stone-arch.svg` | Stone archway with a readable opening, voussoirs, piers, and foundations. |
| `assets/banner/layers/08-foreground.svg` | Near bank, contact stones, and sparse shoreline vegetation. |

Shared gradients and definitions belong to the first layer. Later layers reference them by ID; SVG IDs must be unique across the assembled composition. Do not add external fonts, images, links, scripts, or network dependencies.

## Build and validation

From the repository root:

```sh
python3 repository-page/tools/build_banner.py
python3 repository-page/tools/build_banner.py --check
```

The default command builds the SVG referenced by the root README files. The `--check` mode is read-only and fails when the assembled output differs from its layers or manifest.

After editing a layer, review its proportions and paint order in the complete banner, update its `ASSET_PROVENANCE.toml` record when needed, then run the build and project checks:

```sh
python3 -m unittest discover --start-directory tests --verbose
python3 scripts/check_project.py
```

Every source layer and the assembled SVG are registered in the central asset registry and carry SPDX headers. Tests verify layer presence, assembly order, unique SVG IDs, the absence of external content, and output synchronization. The assembled SVG is committed so GitHub can render it directly without running the builder.
