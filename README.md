# ISR Revision Points — Last-Minute Revision (LMR) Hub

Rapid exam-prep cheat sheet web application built from `ISR/points` (Units I–VI, **43 topics**).

## Features

- **Visual Revision Cards:** Numbered process flow chains (`1 → 2 → 3`), color-coded Pros (`+`) & Cons (`!`) checklists, tag grids, mnemonics (`K · C · L · H · D`), KaTeX formulas, and comparison tables.
- **`Full Unit` / `Topic View` Mode:** Cram one focused topic at a time or view an entire unit on one scrollable sheet.
- **`Recall Blur` Active-Recall Mode:** Blurs key points, steps, formulas, and table values until hovered or clicked to test your memory.
- **Progress Tracking & Checklist Refresh:** Per-topic and per-unit tracking with safe inline reset (`This Unit` / `All Topics`).
- **Instant Filtering & Themes:** `Ctrl+K` / `Cmd+K` search across all 43 topics, `A-` / `A+` sizing, and `Dark`, `OLED`, `Warm`, and `Light` themes.

## Run Locally

```bash
# Optional: rebuild data/revision_points.json after editing build_points.py
python build_points.py

# Serve locally
python -m http.server 4174
```

## Deploy to Vercel

Zero-build static site (`vercel.json` included) — import `naringrekarneel/lmr` into Vercel and deploy immediately.
