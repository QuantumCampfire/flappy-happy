# Flappy Happy

An evolution of a wish I once made one drunken morning whilst walking across a bridge near Melbourne CBD, to catch a tram home from a big night out of working and partying on Chapel street;

"I wish I could someday walk up to a blackboard and write the theorem for the flight behaviour of a flock of birds".

A couple of years later I decided to move to Western Australia to study a bachelor of advanced computer science majoring in AI. That desire to understand, map out and simulate the flight of birds never really left me. Fast forward another 4 years, and I am up to version 19 of what has become known as "Flappy Happy".

Initially intended as a way of entangling my love for programming and my love of nature whilst studying a unit called Computational Thinking in Python @ University of Western Australia in 2023, this thing has evolved and become something I never anticipated it to be - a fully fledged customisable simulator that allows user control of all parameters to 'feel good' and to study the various behaviours of flock mentality of both bots and living creatures alike; their flight behaviours given a certain set of constraints.

This 'grew wings' so to speak and transformed into a therapeutic tool designed to bring peace of mind and calm to those with things like ADHD (I'm not sure about you, but I have it, and using this app brings me much inner peace). I found that, the longer I used the program, the more realistic I was able to dial in the parameters. I was suprised how many minutes 'flew by' (again, pun not intended) whilst playing the game, but not as surprised as I was to learn the next discovery.

The game can also be used as a tool to give the user some type of existential epiphany. To those who enjoy exploring the concept of the Simulation Hypothesis, it can be quite delightful and sometimes profound, to see the result of ones own work, closely resemble that of nature, to the degree that it is actually indistinguishable. 

It's worth noting at this point that I owe full credit to the original mind behind 'Boids Algorithm', Craig Reynolds. You'll learn more about him through playing the game and checking the 'equations' tab for a full brief of the origin story. 

One of my own personal favourite things about the game so far, is the feeling it generates in the user after some time of experimenting with the settings and stumbling upon a combination of variables that feels so life like, and so real, that it actually makes you question reality itself. "If I can make something so realistic with something so simple as a few sliders... mere numbers... then what implications does that have on my own perceptions of reality? Given this, what really IS social dynamics, what ARE animal behaviours? Given this, what are HUMAN behaviours, and what IS, REALITY?" ... these are the sorts of thought paths I've had many times whilst playing this game, and I intend for you to have those experiences too. 

I plan to develop games, tools, and pieces of software/applications over the course of my life that aren't merely games, but give the user a unique and intended experience. However, I want to design them in a way that allows instances of peculiar and fascinating, and with a bit of hope, hard work, and luck (jks I make my own luck), extremely rare types of experiences to happen within the realm of the constraints that each project offers. 

I believe, with the right combination of limits, great creativity and spontaneity can be achieved for each and every user. For more inspiration on this concept (for your own projects) you can research the TE-OP1 portable synthesiser made by Teenage Engineering as a case study into how limiting the capabilities of something, in a certain kind of way, can result in that device ending up in a museum and having a cult following online.

This game/tool continues to evolve each month, sometimes each day. I'm excited to see where this project ends up in another couple years. Who knows, it may even look entirely different than it does now.

I hope you like it.  

Happy Flapping, 




Sandy Bilton-Guise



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
