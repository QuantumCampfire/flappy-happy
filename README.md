# Flappy Happy

A layered boid flight simulator: classic Boids &rarr; golden-ratio styling &rarr; logistic-map personality &rarr; V formation flight. Built from the `flappy_happy_v19` prototype, restructured into a Flask app so the physics, styling, markup, and tests each live in their own file and future changes to one don't risk breaking the others.

## Structure

```
app.py                  Flask app factory + routes (serves the page, /health)
requirements.txt        Python dependencies
templates/index.html    Page markup only (panels, overlays, canvas)
static/css/style.css    All styling
static/js/game.js       All simulation logic: physics, rendering, UI wiring
tests/test_routes.py    Route-level tests (pytest)
```

The simulation code in `static/js/game.js` is organized into independent classes so one part of the physics/UI can be tuned without touching the others: `Vec2` (math), `Bird` (per-bird state/traits), `BirdRenderer` (drawing), `SkyPainter` (backgrounds), `FormationSystem` (V-formation/leader logic), `BoidSimulation` (the update loop and config), `UIController` (sliders/status panel), `AutoHidePanels` (the edge-reveal side panels), and `App` (button wiring/bootstrapping).

## Running locally

```bash
pip install -r requirements.txt
python app.py
# open http://127.0.0.1:5000
```

## Running tests

```bash
pytest
```

## Fixes applied in this build (vs. v19)

1. **Level 4 was flying abnormally fast.** `FormationSystem.apply()` (the V-formation forces: slot pull, wake avoidance, leader thrust) ran *after* each bird's steering force was already capped by `maximumSteeringForce`, so those forces bypassed the cap entirely. The cap now runs after formation forces are added, so level 4 obeys the same steering limit as every other level.
2. **Golden ratio mode's level-2 default was a touch too strong.** The auto-applied defaults (`goldenStyleStrength`, `goldenTurnBias`, `goldenSpeedShimmerDepth`, `goldenSpeedBoost`) were reduced roughly 20% for a more subtle, realistic feel out of the box. Still fully adjustable via the sliders.
3. **Level 4's natural preset was clustering into a hive-mind blob instead of holding a V, and swapped leaders too often.** `leaderRotationRate` was lowered so the leader doesn't rotate as frequently, `vFormationBias`/`formationSlotCommitment` were raised so the V-seeking force competes better against basic flocking cohesion/alignment, and leader-swap candidate selection now favors a bird already heading in roughly the same direction as the outgoing leader (previously it ignored heading entirely, so a swap could yank the whole formation into a new direction).

None of these were meant to be "perfect" tuning passes -- just to fix the specific behaviors flagged. The sliders are all still there for further hand-tuning.

## Roadmap notes

This is meant to be extended with a real backend later (the "quantum engine" backend, per project notes) -- server-side snapshot storage, community-voted flight-style presets, etc. `app.py` is intentionally minimal right now so that seam is easy to build on without needing to touch the frontend.
