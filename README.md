# Gerontology-Belmont

A multi-page website showcasing all outputs produced for the **Belmont Council on Aging
Older Residents Needs Assessment (2025)** — based on responses from 1,944 older Belmont residents.

## Live site

If GitHub Pages is enabled for this repo (Settings → Pages → Deploy from `main` / root),
the site is served at:

```
https://nathanrubin2004-glitch.github.io/Gerontology-Belmont/
```

## Pages

| Page | What it is |
|------|-----------|
| `index.html` | Landing page linking to every output |
| `dashboard.html` | Executive Dashboard (embeds `Outputs/belmont_dashboard.html`) |
| `infographic.html` | "By the Numbers" infographic (embeds `Outputs/belmont_infographic.html`) |
| `interactive.html` | Interactive data explorer (embeds `Outputs/belmont_interactive.html`) |
| `reports.html` | Full PDF report (inline preview + download) and the PowerPoint deck |

## Outputs

All source deliverables live in `Outputs/`:

- `belmont_dashboard.html` — executive dashboard
- `belmont_infographic.html` — infographic
- `belmont_interactive.html` — interactive data explorer
- `Belmont_COA_Needs_Assessment_2025.pdf` — full written report
- `Belmont_COA_Needs_Assessment_2025.pptx` — presentation deck

The Python build scripts (`build_*.py`, `belmont_*.py`) that generate these outputs are
kept at the repository root.

## Running locally

It's static HTML — open `index.html` directly, or serve the folder:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

---

*Produced by the Center for Social & Demographic Research on Aging — UMass Boston Gerontology Institute.*
