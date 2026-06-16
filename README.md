# Remotion 3D Logo — Transparent Export for After Effects

## Setup

```bash
npm install
```

## Preview in Studio

```bash
npm start
```

## Render transparent ProRes for After Effects

```bash
npm run render
# Output: out/logo.mov (ProRes 4444 with alpha channel)
```

The render command uses:
- `--codec=prores` — ProRes container (.mov)
- `--prores-profile=4444` — ProRes 4444 profile, which supports alpha
- `--pixel-format=yuva444p10le` — YUVA 10-bit with alpha plane

Import `out/logo.mov` into After Effects — it will have a transparent background.
