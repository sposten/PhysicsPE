# PhysicsPE — The "Pro Enough" Guide to Physics

A friendly, practical, calculus-light first course in physics for students and young engineers: big ideas, worked examples, Python checks, and a model rocket you fly on paper and in code.

## Files in This Repository

- **[`pro-enough-physics-guide.md`](pro-enough-physics-guide.md)** — Full Markdown source (math, Mermaid diagrams, figures, exercises).
- **[`pro-enough-physics-guide.html`](pro-enough-physics-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-physics-guide.pdf`](pro-enough-physics-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.

## What's Inside

1. **Part 1: The Physicist's Toolkit** — Why physics (and a 90-second history), a Python/uv/Jupyter workbench plus phone sensors, SI units and the 2019 redefinition, significant figures and uncertainty (with a Monte Carlo check), dimensional analysis and Fermi estimates, vectors.
2. **Part 2: Motion and Forces** — 1D and 2D kinematics and projectiles, Newton's laws, free-body diagrams, friction and drag, work/energy/power, momentum and collisions, rotation and torque, gravitation and orbits, and simulating motion in Python (Euler vs semi-implicit Euler, `solve_ivp`).
3. **Part 3: Vibrations, Waves, Fluids, and Heat** — Springs, pendulums and resonance; waves, sound, standing waves and Doppler; pressure, buoyancy and Bernoulli (with honest caveats); temperature, heat and the ideal gas; the laws of thermodynamics, entropy and engines.
4. **Part 4: Electricity, Magnetism, Light, and Beyond** — Charge, fields and potential; Ohm, Kirchhoff and RC circuits; motors, generators and transformers; reflection, refraction and lenses; interference and diffraction (with laser safety); special relativity; a doorway to photons, atoms and nuclei.
5. **Part 5: Fly a Model Rocket on Paper and in Code** — Safety codes first, then an illustrative thrust curve and total impulse, a back-of-envelope flight, a full drag simulation, an energy audit, CP vs CG stability, parachute sizing from terminal velocity, and comparing with an altimeter or a phone drop test.
6. **Part 6: Real-World Physics** — Fitting models to data, the "My answer is wrong, now what?" playbook, and where to go next.
7. **Appendices** — A: formula and constants cheat sheet with Greek letters; B: A–Z glossary; C: where to learn more; D: answers to every Try It Yourself problem.

## Build

```bash
# Regenerate figures (optional)
uv run --no-project --with numpy --with matplotlib --with scipy python figures/make_figures.py
# Build HTML + PDF
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py ~/Claude/PhysicsPE/pro-enough-physics-guide.md
```

## Read It Online

The latest edition of this guide, and the rest of the series, is free at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-physics-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
