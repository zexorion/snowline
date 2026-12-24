# Snowline

A minimal monochrome dark theme for [T3 Code](https://t3.codes) built around `#121212` and `#e3e2e2`, featuring a crystallized bottom frost cradle on the composer, slow localized snowfall above the bar, vertical project color pills, an auto-hiding flat send button, and unified 4px monochrome bars for system load, limits, and context.

![Snowline theme in T3 Code with bottom frost cradle, snowfall above the composer, vertical project pills, and monochrome panels](docs/preview.jpg)

## Variants

| Variant | File | Pick it for |
| --- | --- | --- |
| **Snowline** | `snowline.json` | Slow localized snowfall above the composer, thin accumulating snow rim, and crystallized bottom frost cradle |
| **Snowline Clean** | `snowline-clean.json` | Pure minimal monochrome with no snowfall or frost |

Both variants are single-file `.json` themes — no extra background images required.

## Highlights

- **Pure monochrome palette:** `#121212` canvas, `#181818` frosted surfaces, `#e3e2e2` foreground, and flat single-color controls with no color noise.
- **Bottom frost cradle (`Snowline`):** Fresh thin snow gathers slowly along the top lip of the composer while original crystallized monochrome frost wraps the bottom corners and extends softly inward along the bottom edge.
- **Auto-hiding send button:** Stays hidden while the composer is empty and appears smoothly as soon as you type or attach a file.
- **Vertical project pills:** Replaces 2-letter project monogram squares with minimal `3px × 12px` color indicator bars so projects stay distinguishable at a glance.
- **Unified monochrome bars (optional panels):**
  - **Usage (Machine load):** Compact horizontal CPU, Memory, and Disk bars with luminance grading (`<70%` silver, `70–84%` chalk white, `85%+` luminous white).
  - **Context:** Matching 4px monochrome context window bar.
  - **Limits:** Matching 4px monochrome session and weekly quota bars with minimal pace hairlines.

<img src="docs/panels.png" width="320" alt="Unified monochrome CPU, Memory, Disk, Limits, and Context panels in Snowline">

## Quick Install (One-Liner)

No git clone needed — download directly into `~/.t3/userdata/themes/` and select the theme in **Settings → Appearance**.

### macOS / Linux / WSL

**Snowline (with snow & frost + all panels):**
```sh
mkdir -p ~/.t3/userdata/themes && curl -fsSL https://raw.githubusercontent.com/zexorion/snowline/main/themes/all/snowline.json -o ~/.t3/userdata/themes/snowline.json
```

**Snowline Clean (pure monochrome + all panels):**
```sh
mkdir -p ~/.t3/userdata/themes && curl -fsSL https://raw.githubusercontent.com/zexorion/snowline/main/themes/all/snowline-clean.json -o ~/.t3/userdata/themes/snowline-clean.json
```

### Windows PowerShell

**Snowline (with snow & frost + all panels):**
```powershell
New-Item -ItemType Directory -Force "$HOME\.t3\userdata\themes" | Out-Null; Invoke-WebRequest "https://raw.githubusercontent.com/zexorion/snowline/main/themes/all/snowline.json" -OutFile "$HOME\.t3\userdata\themes\snowline.json"
```

**Snowline Clean (pure monochrome + all panels):**
```powershell
New-Item -ItemType Directory -Force "$HOME\.t3\userdata\themes" | Out-Null; Invoke-WebRequest "https://raw.githubusercontent.com/zexorion/snowline/main/themes/all/snowline-clean.json" -OutFile "$HOME\.t3\userdata\themes\snowline-clean.json"
```

### Pick Specific Panels

Replace `all` in the URL (or copy from `themes/<folder>/`) with any combination:

| Panels included | Folder |
| --- | --- |
| Usage, Context, and Limits | `all` |
| Usage and Context | `usage-context` |
| Usage and Limits | `usage-limits` |
| Context and Limits | `context-limits` |
| Usage only | `usage` |
| Context only | `context` |
| Limits only | `limits` |
| Theme only (keep T3 default panels) | `none` |

### Install With an Agent

Give your AI agent this repository URL and say **"install Snowline"**. It follows [AGENTS.md](AGENTS.md), asks which variant and panels you want, and copies the file for you.

## Showing Optional Panels in T3 Code

T3 Code hides these blocks by default:
1. Open any thread and right-click the **thread details card** on the right.
2. Enable **Machine load** (Usage), **Context window** (Context), or **Usage limits** (Limits).
3. Drag blocks inside the card to reorder them anytime.

## Palette

| Role | Hex |
| --- | --- |
| Canvas | `#121212` |
| Panels / Surfaces | `#181818` / `#1a1a1a` |
| Foreground / Accent | `#e3e2e2` |
| Muted text | `#8f8f8f` |

## Editing & Building

| File | Purpose |
| --- | --- |
| `src/theme.json` | Core monochrome colors |
| `src/base.css` | Surfaces, sidebar dividers, auto-hide send button, vertical project pills |
| `src/variants/snow.css`, `src/variants/clean.css` | Variant-specific styling |
| `src/mods/*.css` | Optional panel mods (`usage`, `context`, `limits`) |

Run `python3 tools/build.py` after any edit in `src/` to regenerate every file under `themes/`.

> Note: Theme CSS overrides T3 Code internal classes, so future T3 Code updates that rename them may require a rebuild.
