# The "Pro Enough" Guide to Physics

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! If you're a student or an early-career engineer, physics probably arrived in your life as a wall of formulas and a professor who seemed to enjoy inclined planes a little too much. Here's the secret nobody says out loud in week one: physics is not a pile of formulas. It's a small number of big ideas (forces change motion, energy is conserved, fields carry influence, waves add up) plus a handful of habits for turning a messy real situation into a problem you can actually solve.

Those habits are what make engineers good. The person who can glance at a design and say "that bracket sees about 200 newtons and the motor needs about 40 watts" didn't memorize more than you. They practiced estimating, drawing the right picture, and noticing when an answer smells wrong.

You don't need to be a theorist to use physics well. You need to be **Pro Enough**: comfortable reading the notation, setting a problem up from a sketch, solving the standard cases by hand, checking them with a few lines of Python, and recognizing nonsense before it ships. The deep stuff (Lagrangians, field theory, the full proofs) can wait until a project or a course demands it.

**What you need:** algebra and trigonometry. When calculus shows up (and it will, because physics is where calculus was born), we introduce it gently, in words first, and point to *The "Pro Enough" Guide to Calculus* for the full treatment. *The "Pro Enough" Guide to Trigonometry* covers the sines and cosines if they're rusty.

**How it's laid out.** **Part 1** sets up your toolkit: Python, units, significant figures, dimensional analysis, Fermi estimates and vectors. **Part 2** is mechanics, from kinematics to orbits, ending with a section on simulating motion in code. **Part 3** covers oscillations, waves, fluids and heat. **Part 4** is electricity, magnetism, light, relativity, and a doorway into modern physics. **Part 5** is the running project: **fly a model rocket on paper and in code**, from a thrust curve to a simulated flight, an energy check, a stability check, a parachute, and a comparison with real sensor data. **Part 6** covers fitting models to data, a "My answer is wrong, now what?" playbook, and where to go next. The appendices are a formula cheat sheet, a glossary, reading suggestions, and answers to every exercise.

*Last updated: December 2026. The physics here is old and settled, but software moves: double-check Python package APIs, phone sensor apps, and rocketry safety codes against their current official versions.*

---

## Part 1: The Physicist's Toolkit

First, the tools every physicist carries: a computer for checking, units, honest numbers, estimates, and vectors.

### 1. Why Physics? (And the 90-Second History Lesson)

Every device you will ever build obeys physics, whether or not you consulted it first. Bridges, batteries, drone propellers and earbud antennas succeed or fail because of forces, energy, heat, fields and waves. Physics is the operating manual; engineering is reading the right page quickly.

Physics also trains a way of thinking: **simplify ruthlessly, solve the simple version, then add back what you threw away.** A planet becomes a point; air resistance gets ignored, then added back. That habit transfers to debugging software, sizing a server, and arguing about a budget.

#### The 90-Second History

1. **Ancient world:** Archimedes worked out levers and buoyancy; Aristotle taught that heavy things fall faster, which was wrong for nearly two thousand years.
2. **1600s, the Scientific Revolution:** Galileo rolled balls down ramps and measured instead of arguing. Kepler squeezed three laws of planetary motion out of Tycho Brahe's observations. Newton published the *Principia* in 1687, with three laws of motion and universal gravitation, and (alongside Leibniz) invented calculus to do it.
3. **1800s, energy and fields:** Engineers building steam engines discovered thermodynamics: heat is energy, and some of it is always lost. Faraday discovered electromagnetic induction in 1831, and Maxwell unified electricity, magnetism and light into one set of equations in the 1860s.
4. **1900–1930, the double revolution:** Planck introduced energy quanta in 1900. Einstein published special relativity (and the photon idea) in 1905. By the late 1920s quantum mechanics was a working theory. Classical physics didn't die; we learned where its edges are.
5. **Today:** the "classical" physics of Parts 2–4 is still what engineers use daily; relativity keeps GPS accurate and quantum mechanics runs every transistor.

#### How Physicists Actually Solve Problems

Almost every problem in this guide follows the same loop. Memorize the loop, not the formulas.

```mermaid
flowchart LR
    A["Sketch it and list what you know"] --> B["Pick the big idea: forces, energy, momentum?"]
    B --> C["Write equations with symbols"]
    C --> D["Solve with symbols first"]
    D --> E["Plug in numbers with units"]
    E --> F{"Sensible? Units, size, limits"}
    F -- "No" --> A
    F -- "Yes" --> G["Done: box it and state it in words"]
```

*Figure 1. The problem-solving loop. The check at the end is where pros earn their pay.*

> [!TIP]
> **Solve with symbols, plug numbers in last.** An answer like $v = \sqrt{2gh}$ tells you how speed depends on height, lets you check units, and catches mistakes. An answer like "14.3" tells you nothing.

> **Try It Yourself (5 mins):** Write down three devices you used today (a kettle, a phone, a bicycle...). For each, name one physics idea that makes it work and one way it could fail for physical reasons. There's no wrong answer; the point is to start seeing physics everywhere.

### 2. Your Physics Workbench: Python, a Notebook, and Your Phone

Pencil-and-paper solving is the core skill, but a computer is how you check it, plot it, and handle the cases (air drag, orbits, real data) that have no tidy formula. Your phone is a surprisingly good physics lab, too.

#### Python in Two Minutes

We use **Python 3** with **NumPy** (fast arrays), **SciPy** (integrators, curve fitting, constants), **SymPy** (algebra by computer) and **matplotlib** (plots). The fastest clean setup is **uv**, a Python package and project tool that fetches what a script needs on the fly. Install it once (see its official docs; *The "Pro Enough" New User's Guide to Linux* covers terminals if you're new to them), then:

```bash
# Run any script with the libraries it needs, no virtual-env fuss
uv run --with numpy --with scipy --with matplotlib --with sympy python hello_physics.py

# Prefer notebooks? Start Jupyter with the same libraries
uv run --with jupyter --with numpy --with scipy --with matplotlib --with sympy jupyter lab
```

Here's a first script. Save it as `hello_physics.py`:

```python
import numpy as np
from scipy import constants as c

print("speed of light c =", c.c, "m/s (exact by definition)")
print("standard gravity g =", c.g, "m/s^2")

# How long does a dropped phone take to fall 1.5 m? t = sqrt(2h/g)
h = 1.5
t = np.sqrt(2 * h / c.g)
print(f"fall time from {h} m: {t:.2f} s")
```

```text
speed of light c = 299792458.0 m/s (exact by definition)
standard gravity g = 9.80665 m/s^2
fall time from 1.5 m: 0.55 s
```

`scipy.constants` carries the official CODATA values of the physical constants, so you never have to type Planck's constant from memory.

For quick checks, **Desmos** and **GeoGebra** graph anything in the browser, **Wolfram Alpha** gives a second opinion on an integral or a unit conversion, and **SymPy** does algebra in your own code.

#### Your Phone Is a Lab

Modern phones contain an accelerometer, gyroscope, magnetometer, barometer (on many models), microphone and light sensor. The free app **phyphox**, developed at RWTH Aachen University, records all of them and exports the data as CSV. We'll use it in Part 5 for a drop test.

> **Try It Yourself (10 mins):** Install uv and run `hello_physics.py`. Then change `h` to the height of your desk and predict the fall time before you run it. If you have phyphox, open its "Acceleration (without g)" experiment, set the phone flat on the table, and watch the readings hover near zero. Tilt it and see what changes.

### 3. Units, SI, and Why the Kilogram Changed in 2019

A number without a unit is a rumor. "The beam can hold 500" is useless until you know whether that's newtons, pounds or kilograms, and confusing them has crashed spacecraft: NASA lost the Mars Climate Orbiter in 1999 because one team's software reported thruster impulse in pound-force seconds while another team's expected newton-seconds.

#### The SI in One Table

The **International System of Units (SI)** has seven base units. Everything else is built from them.

| Quantity | Unit | Symbol |
|---|---|---|
| time | second | s |
| length | metre | m |
| mass | kilogram | kg |
| electric current | ampere | A |
| temperature | kelvin | K |
| amount of substance | mole | mol |
| luminous intensity | candela | cd |

Derived units are just combinations with names: a **newton** is $1\ \text{N} = 1\ \text{kg·m/s}^2$, a **joule** is $1\ \text{J} = 1\ \text{N·m}$, a **watt** is $1\ \text{W} = 1\ \text{J/s}$, a **pascal** is $1\ \text{Pa} = 1\ \text{N/m}^2$. Prefixes scale by powers of ten: nano ($10^{-9}$), micro ($10^{-6}$), milli ($10^{-3}$), kilo ($10^{3}$), mega ($10^{6}$), giga ($10^{9}$).

#### The 2019 Redefinition

Until May 2019, the kilogram was literally a platinum-iridium cylinder in a vault near Paris, and every scale on Earth traced back to it. If it picked up a fingerprint, the kilogram changed. Since 20 May 2019, all seven base units are defined by fixing the values of physical constants exactly:

| Constant | Exact value |
|---|---|
| speed of light $c$ | 299 792 458 m/s |
| Planck constant $h$ | 6.626 070 15 × 10⁻³⁴ J·s |
| elementary charge $e$ | 1.602 176 634 × 10⁻¹⁹ C |
| Boltzmann constant $k_B$ | 1.380 649 × 10⁻²³ J/K |
| Avogadro constant $N_A$ | 6.022 140 76 × 10²³ mol⁻¹ |
| caesium hyperfine frequency | 9 192 631 770 Hz |
| luminous efficacy $K_{\text{cd}}$ (at 540 THz) | 683 lm/W |

Others, like the gravitational constant $G \approx 6.674 \times 10^{-11}\ \text{N·m}^2/\text{kg}^2$, are measured and only known to a few digits.

#### Converting Units Without Tears

Multiply by fractions equal to one. To convert 60 mph to m/s:

$$
60\ \frac{\text{mi}}{\text{h}} \times \frac{1609.344\ \text{m}}{1\ \text{mi}} \times \frac{1\ \text{h}}{3600\ \text{s}} = 26.8\ \text{m/s}
$$

The miles cancel, the hours cancel, and metres per second is what's left. If the unwanted units don't cancel, you flipped a fraction.

> [!WARNING]
> **Degrees vs radians.** Python's `math.sin` and `numpy.sin` expect **radians**. `np.sin(30)` is not 0.5; `np.sin(np.radians(30))` is. This one bug has eaten more physics homework than any other.

> **Try It Yourself (5 mins):** Convert (a) 1 kWh to joules, (b) 9.81 m/s² to ft/s², (c) a 100 W bulb running 24 hours to kWh. Check (a) with Wolfram Alpha or with `3600 * 1000` in Python.

### 4. Significant Figures, Uncertainty, and Honest Numbers

Every measurement is a little bit wrong. A ruler reading of 15.2 cm really means "somewhere around 15.15 to 15.25 cm." Pros say so, and they don't pretend their calculator's ten digits mean anything.

#### Significant Figures (the Quick Rules)

- Report a result with about as many significant figures as your least precise input. $2.5\ \text{m} / 3.14159\ \text{s}$ is $0.80\ \text{m/s}$, not $0.795774...$
- Leading zeros don't count (0.0042 has two sig figs); trailing zeros after a decimal point do (4.20 has three).
- Keep extra digits during the calculation and round at the end.

#### Uncertainty Is Better Than Sig Figs

Sig figs are a rough proxy. The honest version writes the uncertainty explicitly: $L = 0.750 \pm 0.005\ \text{m}$. When you combine measurements, uncertainties combine too. For a product or quotient of independent quantities, **relative** uncertainties add in quadrature (square, add, square root), and a power multiplies its relative uncertainty:

$$
\frac{\delta f}{f} = \sqrt{\left(\frac{\delta a}{a}\right)^2 + \left(n\,\frac{\delta b}{b}\right)^2} \quad \text{for } f = a\,b^{n}
$$

#### Worked Example: g From a Pendulum

You time a pendulum: length $L = 0.750 \pm 0.005\ \text{m}$, period $T = 1.74 \pm 0.02\ \text{s}$. A small-swing pendulum obeys $T = 2\pi\sqrt{L/g}$ (Section 16), so $g = 4\pi^2 L / T^2$.

1. Central value: $g = 4\pi^2 (0.750) / (1.74)^2 = 29.61 / 3.028 = 9.78\ \text{m/s}^2$.
2. Relative uncertainties: $\delta L/L = 0.0067$; $\delta T/T = 0.0115$, doubled because $T$ is squared, gives $0.0230$.
3. Combined: $\sqrt{0.0067^2 + 0.0230^2} = 0.024$, so $\delta g = 0.024 \times 9.78 = 0.23$.
4. Result: $g = 9.8 \pm 0.2\ \text{m/s}^2$. Consistent with 9.81. The timing dominates, so time more swings.

The computer version, a **Monte Carlo** check, simulates thousands of plausible measurements and looks at the spread. No formulas to misremember:

```python
import numpy as np

rng = np.random.default_rng(1)
L = rng.normal(0.750, 0.005, 100_000)   # metres
T = rng.normal(1.74, 0.02, 100_000)     # seconds
g = 4 * np.pi**2 * L / T**2
print(f"g = {g.mean():.2f} +/- {g.std():.2f} m/s^2")
```

```text
g = 9.78 +/- 0.23 m/s^2
```

> **Try It Yourself (10 mins):** Time 10 swings of any pendulum (a key on a string works) instead of one, and divide by 10. Why does that shrink $\delta T$ by about a factor of 10? Re-run the Monte Carlo with your numbers.

### 5. Dimensional Analysis and Fermi Estimates

Two superpowers that need no lab and catch most wrong answers early.

#### Dimensional Analysis

Every equation must balance in **dimensions**: mass [M], length [L], time [T] (plus current, temperature and so on). You can't add metres to seconds, and both sides of an equals sign must have the same dimensions. That makes dimensions a free error check: if you derive a speed and the units come out as $\text{m/s}^2$, stop.

It's also a way to **guess formulas**. What sets a pendulum's period $T$? Candidates: length $L$ [L], mass $m$ [M], gravity $g$ [L T⁻²]. Try $T = L^a m^b g^c$:

$$
\text{[T]} = \text{[L]}^a\,\text{[M]}^b\,\text{[L]}^c\,\text{[T]}^{-2c}
$$

Matching powers: time gives $-2c = 1$, so $c = -1/2$; length gives $a + c = 0$, so $a = 1/2$; mass gives $b = 0$. Therefore $T \propto \sqrt{L/g}$. The mass drops out, which surprises people, and the only thing dimensional analysis can't give you is the $2\pi$ out front.

#### Fermi Estimates

Enrico Fermi was famous for getting within a factor of a few on questions that seemed impossible. The method: break the question into pieces you can guess, round boldly to powers of ten, and multiply. Errors in different directions tend to cancel.

**Worked example: how much does Earth's atmosphere weigh?**

1. Air pressure at sea level is about $10^5\ \text{Pa}$, which means $10^5$ newtons pushing on every square metre. That push is the weight of the air column above.
2. Earth's surface area: $4\pi R^2$ with $R \approx 6.4 \times 10^6\ \text{m}$ gives about $5 \times 10^{14}\ \text{m}^2$.
3. Weight: $10^5 \times 5 \times 10^{14} = 5 \times 10^{19}\ \text{N}$.
4. Mass: divide by $g \approx 10$: about $5 \times 10^{18}\ \text{kg}$.

The accepted value is about $5.1 \times 10^{18}$ kg. Four lines, no internet.

> [!TIP]
> **Keep a list of anchor numbers.** A person is about 70 kg and 100 W at rest; a car is about 1,500 kg; sunlight delivers about 1 kW per square metre at noon; water is 1,000 kg/m³; air is about 1.2 kg/m³. Estimates are only as good as your anchors.

> **Try It Yourself (10 mins):** (a) Use dimensional analysis to find how the speed $v$ of a wave on deep water might depend on wavelength $\lambda$ and $g$. (b) Fermi-estimate the kinetic energy of a car on the highway, then of a thrown baseball. How many baseballs equal one car?

### 6. Vectors: Arrows You Can Add

20 m/s east and 20 m/s north are very different trips. Quantities with a size *and* a direction are **vectors**, and most of physics is written in them.

#### The Picture

A vector is an arrow. Adding vectors means laying arrows tip to tail; the sum is the arrow from the first tail to the last tip. Walk 3 km east, then 4 km north, and you end up 5 km from where you started, not 7.

#### Components

Arrows are great for intuition but awkward for arithmetic, so we split each vector into **components** along $x$ and $y$ (and $z$). A vector of length $A$ at angle $\theta$ from the $x$-axis has

$$
A_x = A\cos\theta, \qquad A_y = A\sin\theta, \qquad A = \sqrt{A_x^2 + A_y^2}
$$

and its direction is $\theta = \operatorname{atan2}(A_y, A_x)$. Adding vectors is then just adding components. We write vectors in bold, $\vb{A}$, or with unit vectors: $\vb{A} = A_x\,\hat{\vb{x}} + A_y\,\hat{\vb{y}}$.

#### Two Kinds of Multiplication

- **Dot product** $\vb{A}\cdot\vb{B} = AB\cos\theta = A_xB_x + A_yB_y + A_zB_z$: a number that measures how much two vectors point the same way. Work (Section 11) is a dot product.
- **Cross product** $\vb{A}\times\vb{B}$: a vector perpendicular to both, with size $AB\sin\theta$, direction by the right-hand rule. Torque (Section 13) and magnetic force (Section 23) are cross products.

#### Worked Example and Code

A hiker walks 3.0 km east, then 4.0 km at 30° west of north. Where does she end up? East is $+x$, north is $+y$.

1. Leg 1: $(3.0, 0)$ km.
2. Leg 2: 30° west of north points at 120° from the $+x$ axis: $(4.0\cos 120°, 4.0\sin 120°) = (-2.0, 3.46)$ km.
3. Sum: $(1.0, 3.46)$ km. Distance $\sqrt{1.0^2 + 3.46^2} = 3.6$ km, direction $\operatorname{atan2}(3.46, 1.0) = 73.9°$ from east, about 16° east of north.

```python
import numpy as np

leg1 = np.array([3.0, 0.0])
ang = np.radians(120)
leg2 = 4.0 * np.array([np.cos(ang), np.sin(ang)])
total = leg1 + leg2
print("displacement (km):", total.round(2))
print(f"distance {np.linalg.norm(total):.2f} km at {np.degrees(np.arctan2(total[1], total[0])):.1f} deg from east")

# Dot and cross products in 3D
A, B = np.array([1, 2, 0]), np.array([3, -1, 0])
print("A.B =", A @ B, "  AxB =", np.cross(A, B))
```

```text
displacement (km): [1.   3.46]
distance 3.61 km at 73.9 deg from east
A.B = 1   AxB = [ 0  0 -7]
```

> **Try It Yourself (8 mins):** A plane points due north at 70 m/s while the wind blows 20 m/s toward the east. Find its ground speed and heading by hand, then with NumPy. Bonus: what heading should the pilot point to actually travel due north?

## Part 2: Motion and Forces (Mechanics)

Mechanics is the part engineers use most: how things move, why they move, and the two great bookkeeping tricks, energy and momentum. We finish with simulation, for everything the tidy formulas can't handle.

### 7. Kinematics in 1D: Position, Velocity, Acceleration

Kinematics describes motion without asking why: "how far does a car travel before it stops?"

#### Three Quantities, One Chain

- **Position** $x$: where it is (metres).
- **Velocity** $v$: how fast position changes, with a sign for direction (m/s). *Speed* is its size, without the sign.
- **Acceleration** $a$: how fast velocity changes (m/s²).

Picture a graph of position against time. Velocity is the **slope** of that graph; acceleration is the slope of the velocity graph. Run it backwards: displacement is the **area** under the velocity graph. That's calculus in one paragraph: slopes are **derivatives** ($v = \dv{x}{t}$), areas are **integrals** ($\Delta x = \int v\,dt$). *The "Pro Enough" Guide to Calculus* builds both properly; here you only need the picture.

#### The Constant-Acceleration Equations

When $a$ is constant (a dropped ball, a car braking steadily), the slopes and areas give three equations worth knowing cold:

$$
\begin{aligned}
v &= v_0 + a t \\
x &= x_0 + v_0 t + \tfrac{1}{2} a t^2 \\
v^2 &= v_0^2 + 2a\,(x - x_0)
\end{aligned}
$$

Pick the one that contains the thing you want and doesn't contain the thing you don't know. Near Earth's surface, free fall has $a = -g = -9.81\ \text{m/s}^2$ (taking up as positive).

#### Worked Example: Stopping Distance

A driver at 27 m/s (about 60 mph) sees a hazard. Reaction time is 1.5 s, then the brakes give a steady deceleration of $7.0\ \text{m/s}^2$. How far does the car travel?

1. **Reaction phase**, constant speed: $d_1 = v t = 27 \times 1.5 = 40.5\ \text{m}$.
2. **Braking phase**: we know $v_0 = 27$, $v = 0$, $a = -7.0$, and want distance without time, so use the third equation: $0 = 27^2 + 2(-7.0)d_2$, so $d_2 = 729 / 14 = 52.1\ \text{m}$.
3. **Total**: $92.6\ \text{m}$, about the length of a football field. Notice that braking distance grows with $v^2$: double the speed, four times the braking distance.

```python
v0, t_react, decel = 27.0, 1.5, 7.0
d_react = v0 * t_react
d_brake = v0**2 / (2 * decel)
print(f"reaction {d_react:.1f} m + braking {d_brake:.1f} m = {d_react + d_brake:.1f} m")
for v in (13.5, 27.0, 40.5):
    print(f"  at {v:4.1f} m/s: total {v * t_react + v**2 / (2 * decel):5.1f} m")
```

```text
reaction 40.5 m + braking 52.1 m = 92.6 m
  at 13.5 m/s: total  33.3 m
  at 27.0 m/s: total  92.6 m
  at 40.5 m/s: total 177.9 m
```

> **Try It Yourself (8 mins):** Drop a ball from 2.0 m. (a) How long does it fall? (b) How fast is it going at the floor? (c) If you throw it straight up at 5.0 m/s from the same height, when does it land? Use the quadratic formula for (c) and check with `numpy.roots`.

### 8. Motion in 2D and Projectiles

Throw a ball and it traces an arc. The beautiful trick, first understood by Galileo: **horizontal and vertical motion are independent.** Gravity only pulls down, so (ignoring air) horizontal velocity never changes, while vertical motion is plain free fall. A 2D problem becomes two 1D problems that share one clock.

#### The Equations

Launch at speed $v_0$ and angle $\theta$ above horizontal:

$$
\begin{aligned}
x(t) &= v_0 \cos\theta \; t \\
y(t) &= v_0 \sin\theta \; t - \tfrac{1}{2} g t^2
\end{aligned}
$$

Setting $y = 0$ gives the flight time $t_f = 2v_0\sin\theta / g$, and plugging that into $x$ gives the range on level ground:

$$
R = \frac{v_0^2 \sin 2\theta}{g}
$$

Range is largest at $\theta = 45°$, and complementary angles (30° and 60°) land at the same spot.

![Trajectories for a 30 m/s launch at 15, 30, 45, 60 and 75 degrees, plus a dashed 45-degree trajectory with air drag that falls well short](figures/fig_projectiles.svg)

*Figure 2. Launches at 30 m/s. Without air, 45° goes farthest and 30°/60° tie. The dashed curve is a baseball at 45° with realistic drag: it peaks lower, comes down steeper, and lands at about two-thirds the range. Section 15 shows how to compute it.*

#### Worked Example: Off the Edge of a Table

A marble rolls off a 1.20 m table at 2.00 m/s. Where does it land?

1. Vertical: starts with zero vertical speed, falls 1.20 m: $1.20 = \tfrac{1}{2}(9.81)t^2$, so $t = 0.495\ \text{s}$.
2. Horizontal: constant 2.00 m/s for 0.495 s: $x = 0.990\ \text{m}$.
3. Landing speed: $v_x = 2.00$, $v_y = 9.81 \times 0.495 = 4.85\ \text{m/s}$, so $v = \sqrt{2.00^2 + 4.85^2} = 5.25\ \text{m/s}$.

Notice the time depends only on the height. A marble shot off at 10 m/s lands at the same instant as one dropped straight down.

> [!NOTE]
> **The engineer's version.** Real projectiles feel drag, spin and wind. The no-air formulas still give the upper limit and tell you whether drag is worth modeling.

> **Try It Yourself (10 mins):** A soccer ball is kicked at 20 m/s and 35°. Find its range, flight time and maximum height by hand. Then plot $y$ against $x$ in Python for 20°, 35° and 50° on one chart.

### 9. Newton's Three Laws

Kinematics describes motion; Newton explains it. His three laws are the most useful sentences in engineering.

1. **First law (inertia):** an object keeps its velocity (which may be zero) unless a net force acts on it. Motion doesn't need a force; *changes* in motion do. A hockey puck glides because almost nothing is stopping it.
2. **Second law:** the net force equals mass times acceleration, $\vb{F}_{\text{net}} = m\,\vb{a}$. Force is a vector, and it's the **sum** of all forces that matters. One newton accelerates one kilogram at one metre per second squared.
3. **Third law:** forces come in pairs. If A pushes on B, B pushes on A with equal size and opposite direction. The two forces act on **different objects**, which is why they don't cancel. Your feet push the ground backward; the ground pushes you forward; you walk.

**Mass vs weight.** Mass ($m$, kg) is how much stuff and how hard it is to accelerate. Weight is the gravitational force on it, $W = mg$, in newtons. An astronaut on the Moon has the same mass and about one-sixth the weight.

#### Worked Example: The Elevator Scale

A 70 kg person stands on a bathroom scale in an elevator accelerating upward at $1.5\ \text{m/s}^2$. What does the scale read?

1. Forces on the person: weight $mg$ down, the scale's normal force $N$ up.
2. Newton's second law, up positive: $N - mg = ma$.
3. Solve: $N = m(g + a) = 70(9.81 + 1.5) = 792\ \text{N}$.
4. A scale calibrated in kilograms divides by 9.81 and shows **80.7 kg**. Accelerating downward, it would show less; in free fall, zero. That's why astronauts float: they're falling, not gravity-free (Section 14).

> [!CAUTION]
> **The most common Newton mistake:** treating $ma$ as a force and drawing it on the diagram. It isn't a force; it's the *result* of the forces. Draw only real pushes and pulls (gravity, normal, tension, friction, drag, thrust), add them up, and set the sum equal to $ma$.

> **Try It Yourself (6 mins):** A 1,200 kg car accelerates from 0 to 27 m/s in 9.0 s. What average net force does it need? Name the third-law partner of the force that pushes the car forward (hint: it's not the engine).

### 10. Free-Body Diagrams, Friction, and Drag

A **free-body diagram** (FBD) shows the object alone with an arrow for every force acting **on it**. Draw it before any equation; most wrong answers come from a missing or extra arrow.

#### Recipe

1. Isolate one object.
2. Draw gravity ($mg$, straight down).
3. Everywhere something touches it, draw the contact forces: normal force (perpendicular to the surface), friction (along the surface), tension (along a rope, pulling).
4. Add non-contact forces: drag, thrust, magnetic.
5. Pick axes that make life easy, often along and perpendicular to a slope.
6. Write $\sum F_x = m a_x$ and $\sum F_y = m a_y$.

![Block on a 25 degree incline with weight pointing down, normal force perpendicular to the slope, and friction pointing up the slope](figures/fig_incline_fbd.svg)

*Figure 3. A free-body diagram for a block sliding down a ramp. Tilting the axes to match the slope makes the normal force and friction lie on axes, so only gravity needs splitting.*

#### Friction

Friction resists sliding. The engineer's model:

- **Static friction** holds things still up to a maximum: $f_s \le \mu_s N$.
- **Kinetic friction** acts once sliding: $f_k = \mu_k N$, usually a bit less than the static maximum.

The coefficients $\mu$ are measured, not derived: rubber on dry concrete is high (near 1), steel on ice is tiny. Treat textbook values as rough.

#### Worked Example: Block on a Ramp

A block slides down a 25° ramp with $\mu_k = 0.30$. Find its acceleration.

1. Perpendicular to slope: no acceleration, so $N = mg\cos\theta$.
2. Along the slope (down positive): $mg\sin\theta - \mu_k N = ma$.
3. Substitute and cancel $m$: $a = g(\sin\theta - \mu_k\cos\theta)$.
4. Numbers: $a = 9.81(0.423 - 0.30 \times 0.906) = 1.48\ \text{m/s}^2$.

Mass cancelled, so a heavy and a light block (same material) slide identically. And a block at rest starts to slip when $\tan\theta > \mu_s$, a neat way to measure $\mu_s$ with a book and a protractor.

#### Air Drag

At everyday speeds through air, drag grows with the square of speed:

$$
F_D = \tfrac{1}{2}\,\rho\, C_d\, A\, v^2
$$

Here $\rho$ is air density (about $1.2\ \text{kg/m}^3$ at sea level), $A$ is the frontal area, and $C_d$ is the **drag coefficient**, a measured number that captures shape (around 0.5 for a sphere at moderate speeds, 0.3 for a sleek car, 1 or more for a flat plate). For tiny or slow objects, like dust or a bead sinking in honey, drag is instead proportional to $v$ (Stokes drag).

When drag grows until it equals weight, acceleration stops: that's **terminal velocity**,

$$
v_t = \sqrt{\frac{2mg}{\rho\, C_d\, A}}
$$

A skydiver of 80 kg falling belly-down with $C_dA \approx 0.43\ \text{m}^2$ gets $v_t = \sqrt{2(80)(9.81)/(1.225 \times 0.43)} \approx 55\ \text{m/s}$, around 200 km/h. A parachute raises $C_dA$ about a hundredfold. We'll size one in Section 34.

> **Try It Yourself (10 mins):** Put a phone (in a case) on a hardcover book and slowly tilt the book until the phone slides. Measure the angle with a protractor app or the phone's own level, and compute $\mu_s = \tan\theta$. Then estimate the terminal velocity of a ping-pong ball (2.7 g, 40 mm diameter, $C_d \approx 0.5$).

### 11. Work, Energy, and Power

**Energy** lets you jump from start to finish without tracking the middle, because it is **conserved**: it changes form but the total never changes.

#### Work

A force does **work** when it moves something along its direction:

$$
W = \vb{F}\cdot\vb{d} = F d \cos\theta
$$

Carrying a box horizontally at steady speed? Your upward force is perpendicular to the motion, so (physically, not physiologically) you do no work on it. Friction does negative work: it removes energy.

#### Forms of Energy

| Form | Formula | Example |
|---|---|---|
| Kinetic | $\tfrac{1}{2}mv^2$ | moving car |
| Gravitational potential | $mgh$ (near Earth) | water behind a dam |
| Spring (elastic) potential | $\tfrac{1}{2}kx^2$ | drawn bow |
| Thermal | (Section 19) | warm brakes |
| Chemical | (stored in bonds) | rocket propellant, food, batteries |

The **work-energy theorem** says the net work done on an object equals its change in kinetic energy. With only gravity and springs doing work, mechanical energy $KE + PE$ stays constant. With friction or drag, some leaks into heat; the total (including heat) is still conserved.

#### Worked Example: Roller Coaster

A coaster starts at rest 40 m above the bottom of its first drop. Ignoring friction, how fast is it at the bottom?

$$
mgh = \tfrac{1}{2}mv^2 \;\Rightarrow\; v = \sqrt{2gh} = \sqrt{2(9.81)(40)} = 28\ \text{m/s}
$$

The track's shape doesn't matter, and neither does the mass. Doing this with forces along a curvy track would be miserable; energy makes it one line.

#### Power

**Power** is how fast energy moves: $P = W/t$, measured in watts. For a force pushing something at speed $v$, $P = Fv$. Climb 3.0 m of stairs in 4.0 s as a 70 kg person and you're producing $70 \times 9.81 \times 3.0 / 4.0 \approx 515\ \text{W}$ of useful mechanical power, which is why you can't do it for long. The kilowatt-hour on your electric bill is energy: $1\ \text{kWh} = 3.6 \times 10^6\ \text{J}$.

> **Try It Yourself (8 mins):** (a) A 0.50 kg ball is dropped from 10 m and hits the ground at 12 m/s. How much energy went into air drag? (b) A 2.0 kW kettle heats water for 3 minutes. How much energy, in joules and kWh?

### 12. Momentum, Impulse, and Collisions

**Momentum** $\vb{p} = m\vb{v}$ is "how hard it is to stop something," and when outside forces are negligible, total momentum is **conserved**. Unlike kinetic energy, it survives crashes intact, which makes it the tool for collisions.

#### Impulse

Newton's second law can be written as force equals rate of change of momentum. Over a short interaction, the **impulse** is

$$
\vb{J} = \vb{F}_{\text{avg}}\,\Delta t = \Delta \vb{p}
$$

The same change in momentum can come from a big force for a short time or a small force for a long time. That's the physics of airbags, crumple zones, bending your knees on landing, and (in Part 5) rocket motors, which are rated by total impulse.

**Worked example: the egg drop.** A 60 g egg falls 1.0 m, hitting at $\sqrt{2 g h} = 4.43\ \text{m/s}$. Its momentum change on stopping is $0.060 \times 4.43 = 0.266\ \text{N·s}$. Stopping in 1 ms on concrete takes an average force of $0.266/0.001 = 266\ \text{N}$, plenty to crack it. Stopping in 50 ms on a cushion takes $5.3\ \text{N}$. Same impulse, fifty times less force.

#### Collisions

- **Perfectly inelastic** (objects stick): momentum conserved, kinetic energy is not.
- **Elastic** (bounce, no energy lost): both conserved. Billiard balls and atoms come close.
- Real collisions sit in between.

**Worked example.** A 1,000 kg car at 20 m/s rear-ends a stationary 1,500 kg car, and they lock together. Momentum before: $1000 \times 20 = 20{,}000\ \text{kg·m/s}$. After: $(2500)v$. So $v = 8.0\ \text{m/s}$. Kinetic energy drops from $200\ \text{kJ}$ to $\tfrac{1}{2}(2500)(8.0)^2 = 80\ \text{kJ}$: 120 kJ went into bent metal, heat and sound.

For a 1D **elastic** collision of $m_1$ (speed $u_1$) hitting a stationary $m_2$, solving both conservation laws gives

$$
v_1 = \frac{m_1 - m_2}{m_1 + m_2}\,u_1, \qquad v_2 = \frac{2m_1}{m_1 + m_2}\,u_1
$$

Equal masses swap velocities: Newton's cradle.

```python
def elastic_1d(m1, m2, u1):
    v1 = (m1 - m2) / (m1 + m2) * u1
    v2 = 2 * m1 / (m1 + m2) * u1
    return v1, v2

for m2 in (0.5, 1.0, 2.0, 1000.0):
    v1, v2 = elastic_1d(1.0, m2, 3.0)
    p_ok = abs(1.0 * 3.0 - (1.0 * v1 + m2 * v2)) < 1e-9
    print(f"m2={m2:6.1f}: v1={v1:+.2f}  v2={v2:+.3f}  momentum conserved: {p_ok}")
```

```text
m2=   0.5: v1=+1.00  v2=+4.000  momentum conserved: True
m2=   1.0: v1=+0.00  v2=+3.000  momentum conserved: True
m2=   2.0: v1=-1.00  v2=+2.000  momentum conserved: True
m2=1000.0: v1=-2.99  v2=+0.006  momentum conserved: True
```

The last line is a ball bouncing off a wall.

> **Try It Yourself (8 mins):** A 0.16 kg hockey puck at 30 m/s is stopped by a goalie's glove in 0.02 s. Find the impulse and average force. Then a 50 g dart at 8.0 m/s sticks in a 200 g block of foam on ice. How fast does the block slide, and what fraction of the kinetic energy survived?

### 13. Rotation, Torque, and Angular Momentum

Wheels, motors, drills, planets: a lot of engineering spins. Rotation mirrors straight-line motion, so learn the translation table and you know most of it.

| Straight line | Rotation | Link |
|---|---|---|
| position $x$ (m) | angle $\theta$ (rad) | arc length $s = r\theta$ |
| velocity $v$ | angular velocity $\omega$ (rad/s) | $v = r\omega$ |
| acceleration $a$ | angular acceleration $\alpha$ (rad/s²) | $a_t = r\alpha$ |
| mass $m$ | moment of inertia $I$ (kg·m²) | $I = \sum m r^2$ |
| force $F$ | torque $\tau$ (N·m) | $\tau = rF\sin\phi$ |
| $F = ma$ | $\tau = I\alpha$ | |
| $p = mv$ | $L = I\omega$ | |
| $\tfrac{1}{2}mv^2$ | $\tfrac{1}{2}I\omega^2$ | |

#### Torque: Twisting Force

**Torque** is force times lever arm: $\vb{\tau} = \vb{r}\times\vb{F}$, with size $rF\sin\phi$, where $\phi$ is the angle between the lever and the force. That's why door handles sit far from the hinges and why a longer wrench loosens a stuck bolt. Push 40 N at right angles on the end of a 0.25 m wrench: $\tau = 0.25 \times 40 = 10\ \text{N·m}$. Push at 30° to the handle and you only get half that.

An object is in **static equilibrium** when both the net force and the net torque are zero. That pair of equations is how engineers size shelves, cranes and bridges.

#### Moment of Inertia

$I$ measures how hard something is to spin up, and it depends on **where** the mass is, not just how much. Mass far from the axis counts a lot (it enters as $r^2$). For mass $M$ and radius $R$: a thin hoop has $I = MR^2$, a solid cylinder $\tfrac{1}{2}MR^2$, a solid sphere $\tfrac{2}{5}MR^2$.

#### Worked Example: The Rolling Race

Release a hoop, a solid cylinder and a frictionless sliding block from rest at the top of a ramp 1.0 m high. Who wins? Energy (Section 11) handles it. A rolling object has both translational and rotational kinetic energy, with $\omega = v/R$:

$$
mgh = \tfrac{1}{2}mv^2 + \tfrac{1}{2}I\omega^2 \;\Rightarrow\; v = \sqrt{\frac{2gh}{1 + I/(mR^2)}}
$$

```python
import numpy as np

g, h = 9.81, 1.0
for name, k in [("sliding block", 0.0), ("solid sphere", 0.4), ("solid cylinder", 0.5), ("hoop", 1.0)]:
    v = np.sqrt(2 * g * h / (1 + k))       # k = I / (m R^2)
    print(f"{name:15s} v = {v:.2f} m/s")
```

```text
sliding block   v = 4.43 m/s
solid sphere    v = 3.74 m/s
solid cylinder  v = 3.62 m/s
hoop            v = 3.13 m/s
```

The hoop loses because it has to pour more of its energy into spinning. Size and mass don't matter, only shape: a soup can beats a ring every time.

#### Angular Momentum

$L = I\omega$ is conserved when no outside torque acts. A skater pulling in her arms shrinks $I$, so $\omega$ must grow. The same law keeps a spinning gyroscope (and a spin-stabilized football, and Earth's axis) pointing steadily, and it's why a helicopter needs a tail rotor: without one, the body would spin the opposite way from the main rotor.

> **Try It Yourself (8 mins):** Sit on a swivel chair holding two heavy books at arm's length. Have a friend spin you gently, then pull the books in. Explain what you feel with $L = I\omega$. Then compute the torque from a 25 N push applied 0.80 m from a door's hinges at 60° to the door.

### 14. Gravitation and Orbits

Newton's great leap was realizing that the force pulling an apple down is the same force holding the Moon in its orbit. **Universal gravitation** says every mass attracts every other:

$$
F = \frac{G\,M\,m}{r^2}
$$

with $G \approx 6.674 \times 10^{-11}\ \text{N·m}^2/\text{kg}^2$ and $r$ the center-to-center distance. Near Earth's surface this reduces to $F = mg$, with $g = GM_E/R_E^2 \approx 9.8\ \text{m/s}^2$. Doubling the distance from Earth's center cuts gravity to a quarter: the **inverse-square law**, which also shows up for light intensity and electric fields.

#### Why Orbits Work

Throw a ball horizontally and it curves to the ground. Throw it faster and it lands farther away. Throw it fast enough and the ground curves away beneath it as fast as it falls: it's in **orbit**, falling forever and always missing. Astronauts on the International Space Station feel weightless not because gravity is absent (at their height it's about 90% of surface gravity) but because they and the station fall together.

For a circular orbit, gravity supplies exactly the centripetal force needed to bend the path, $mv^2/r$:

$$
\frac{GMm}{r^2} = \frac{mv^2}{r} \;\Rightarrow\; v = \sqrt{\frac{GM}{r}}, \qquad T = 2\pi\sqrt{\frac{r^3}{GM}}
$$

The second result is **Kepler's third law**: the square of the period grows as the cube of the orbit's size. Kepler found it empirically from planetary data in 1619; Newton showed why.

#### Worked Example: The Space Station

The ISS orbits roughly 420 km up (its altitude drifts and is boosted from time to time). With $GM_E = 3.986 \times 10^{14}\ \text{m}^3/\text{s}^2$ and $R_E = 6371\ \text{km}$:

1. $r = 6371 + 420 = 6791\ \text{km} = 6.791 \times 10^6\ \text{m}$.
2. $v = \sqrt{3.986 \times 10^{14} / 6.791 \times 10^6} = 7.66\ \text{km/s}$, about 27,600 km/h.
3. $T = 2\pi r / v = 5570\ \text{s} \approx 93$ minutes, about 15.5 orbits per day.

```python
import numpy as np

GM, R = 3.986e14, 6.371e6        # Earth, SI units
for name, alt_km in [("ISS", 420), ("GPS", 20_200), ("geostationary", 35_786)]:
    r = R + alt_km * 1e3
    v = np.sqrt(GM / r)
    T = 2 * np.pi * np.sqrt(r**3 / GM)
    print(f"{name:14s} v = {v/1e3:5.2f} km/s   T = {T/3600:5.2f} h")
print(f"escape speed from the surface: {np.sqrt(2 * GM / R)/1e3:.1f} km/s")
```

```text
ISS            v =  7.66 km/s   T =  1.55 h
GPS            v =  3.87 km/s   T = 11.97 h
geostationary  v =  3.07 km/s   T = 23.93 h
escape speed from the surface: 11.2 km/s
```

Geostationary satellites take one *sidereal* day (23.93 h, one turn relative to the stars), so they hover over one spot. GPS satellites go around twice a day.

Kepler's other two laws: orbits are ellipses with the central body at one focus, and a planet moves fastest when closest (conservation of angular momentum again).

> **Try It Yourself (8 mins):** The Moon orbits at about 384,000 km. Use Kepler's third law (scale from the ISS: $T \propto r^{3/2}$) to predict its period in days, then compare with the familiar 27.3-day sidereal month. Then compute $g$ at the ISS's altitude as a fraction of surface $g$.

### 15. Simulating Motion in Python

The tidy formulas cover constant forces and a few special cases. Add air drag, a changing mass, or three gravitating bodies, and there's usually no formula at all. The way out is **numerical integration**: chop time into tiny steps, and in each step use Newton's second law to nudge the velocity and position forward. Game engines and spacecraft navigation work this way, and so does Part 5.

#### The Loop

```mermaid
flowchart LR
    S["State now: position, velocity"] --> F["Sum the forces"]
    F --> A["a = F / m"]
    A --> V["v += a dt"]
    V --> X["x += v dt"]
    X --> T["t += dt"]
    T --> S
```

*Figure 4. One time step of a motion simulation. Repeat thousands of times.*

That's **Euler's method**. There's a subtle choice in it: update position with the *old* velocity (plain Euler) or the *new* one (semi-implicit, or symplectic, Euler). It sounds like a nitpick. It isn't.

#### Euler vs Semi-Implicit Euler on an Orbit

Let's put Earth around the Sun using astronomical units and years, where $GM_\odot = 4\pi^2$, so a circular orbit at 1 AU has speed $2\pi$ AU/yr.

```python
import numpy as np

GM, dt, steps = 4 * np.pi**2, 0.01, 1000      # AU^3/yr^2, 10 years total

def energy(r, v):
    return 0.5 * v @ v - GM / np.linalg.norm(r)

for method in ("euler", "semi-implicit"):
    r, v = np.array([1.0, 0.0]), np.array([0.0, 2 * np.pi])
    E0 = energy(r, v)
    for _ in range(steps):
        a = -GM * r / np.linalg.norm(r)**3
        if method == "euler":
            r, v = r + v * dt, v + a * dt     # position uses the OLD velocity
        else:
            v = v + a * dt                    # velocity first...
            r = r + v * dt                    # ...then position with the NEW velocity
    print(f"{method:14s} final distance {np.linalg.norm(r):.3f} AU, energy drift {100 * (energy(r, v) - E0) / abs(E0):+.1f}%")
```

```text
euler          final distance 2.432 AU, energy drift +66.9%
semi-implicit  final distance 1.004 AU, energy drift +0.0%
```

![Two orbit plots: plain Euler spirals outward over ten years, while semi-implicit Euler stays on a closed circle](figures/fig_orbit_integrators.svg)

*Figure 5. Same physics, same step size, different update order. Plain Euler adds a little energy every step and spirals away; semi-implicit Euler keeps the orbit closed for as long as you care to run it.*

**Lesson:** when your simulation gains or loses energy that physics says it shouldn't, suspect the integrator before the physics. Checking a conserved quantity is the best test of any simulation.

#### The Pro Move: `solve_ivp`

For real work, let SciPy do the stepping. `scipy.integrate.solve_ivp` uses adaptive, higher-order methods that pick their own step size to hit an error tolerance. You write one function that returns the derivatives of the state. Here's the baseball from Figure 2, with quadratic drag:

```python
import numpy as np
from scipy.integrate import solve_ivp

g, rho, Cd = 9.81, 1.225, 0.35
m, r = 0.145, 0.037                        # baseball: kg, m
k = 0.5 * rho * Cd * np.pi * r**2 / m      # drag factor per unit mass

def rhs(t, s):
    x, y, vx, vy = s
    v = np.hypot(vx, vy)
    return [vx, vy, -k * v * vx, -g - k * v * vy]   # drag opposes velocity

def hit_ground(t, s):
    return s[1]
hit_ground.terminal, hit_ground.direction = True, -1

v0, ang = 30.0, np.radians(45)
sol = solve_ivp(rhs, (0, 10), [0, 0, v0 * np.cos(ang), v0 * np.sin(ang)],
                events=hit_ground, max_step=0.01)
print(f"with drag: range {sol.y[0, -1]:.1f} m, flight {sol.t[-1]:.2f} s, peak {sol.y[1].max():.1f} m")
print(f"no drag:   range {v0**2 / g:.1f} m")
```

```text
with drag: range 64.5 m, flight 3.90 s, peak 18.7 m
no drag:   range 91.7 m
```

The **event** function stops the integration when $y$ crosses zero going down. We'll reuse exactly this pattern for the rocket's apogee.

> **Try It Yourself (12 mins):** (a) Halve `dt` (and double `steps` to keep the total time at 10 years) in the orbit code and re-run. How much does plain Euler's energy drift shrink? Compare with semi-implicit Euler at the original step. (b) In the baseball code, find the launch angle that gives the longest range with drag. Hint: loop over angles from 30° to 50°. It's less than 45°.

## Part 3: Vibrations, Waves, Fluids, and Heat

Everything that wobbles, rings, flows or warms up, built from the same tools as Part 2: Newton's second law and energy conservation.

### 16. Oscillations: Springs, Pendulums, and Resonance

A guitar string, a car's suspension, a quartz watch crystal, a swaying skyscraper: to a first approximation, all of them are a mass on a spring. Learn that and you've learned a hundred systems.

#### Simple Harmonic Motion

A spring pulls back with a force proportional to how far you stretch it, **Hooke's law**: $F = -kx$, where $k$ is the spring constant (N/m). Newton's second law then says $m\,a = -kx$: the acceleration is always toward the center and proportional to the distance from it. The solution is a pure sine wave:

$$
x(t) = A\cos(\omega t + \phi), \qquad \omega = \sqrt{\frac{k}{m}}, \qquad T = \frac{2\pi}{\omega}
$$

$A$ is the amplitude, $\omega$ the angular frequency (rad/s), and the ordinary frequency is $f = \omega/2\pi$ in hertz. The striking fact: **the period doesn't depend on the amplitude.** Big swing or small, same tempo. That's what makes oscillators good clocks. (Finding that sine solution from $\ddot{x} = -\omega^2 x$ is the first real differential equation most people meet; *The "Pro Enough" Guide to Differential Equations* takes it from there.)

**Worked example.** A 0.50 kg mass hangs on a spring with $k = 200\ \text{N/m}$. Then $\omega = \sqrt{200/0.50} = 20\ \text{rad/s}$, $T = 2\pi/20 = 0.314\ \text{s}$, and $f = 3.18\ \text{Hz}$. Energy sloshes between $\tfrac{1}{2}kx^2$ at the ends and $\tfrac{1}{2}mv^2$ in the middle, so the top speed for a 5.0 cm amplitude is $v_{\max} = A\omega = 1.0\ \text{m/s}$.

#### The Pendulum

For small swings, gravity's restoring force along the arc is approximately proportional to the displacement, so a pendulum is also simple harmonic:

$$
T = 2\pi\sqrt{\frac{L}{g}}
$$

A 1.0 m pendulum has a period of 2.0 s. The approximation is good: at a 30° amplitude the true period is only about 1.7% longer. Past that, it's time for the computer (Section 15's tools work perfectly).

#### Damping and Resonance

Real oscillators lose energy, so the swings die away. The **damping ratio** $\zeta$ measures how fast: $\zeta \ll 1$ rings for a long time (a bell), $\zeta = 1$ returns to rest as fast as possible without overshooting (a good car shock absorber or a door closer).

Now push the oscillator periodically. If you push near its natural frequency, each push adds to the motion in step and the amplitude builds up: **resonance**. It's how you pump a swing and tune a radio. The lighter the damping, the taller and narrower the peak, roughly $1/(2\zeta)$ times the static stretch.

![Resonance curves of amplitude versus driving frequency for damping ratios 0.05, 0.1, 0.25 and 0.5, with tall narrow peaks for light damping](figures/fig_resonance.svg)

*Figure 6. Steady-state amplitude of a driven, damped oscillator. Light damping gives a tall, sharp peak at the natural frequency; heavy damping flattens it.*

> [!NOTE]
> **About that famous bridge.** The 1940 Tacoma Narrows Bridge collapse is often called "resonance." Engineers describe it as **aeroelastic flutter**: wind and the deck's twisting fed energy into each other, related to but not the same as a steady push at the natural frequency.

> **Try It Yourself (10 mins):** Hang a small weight from a rubber band or spring and time 10 bounces. Add weight and repeat. Does $T^2$ grow in proportion to $m$, as $T = 2\pi\sqrt{m/k}$ predicts? Then compute the length of a pendulum with a 1.00 s period.

### 17. Waves and Sound

A wave is a disturbance that travels, carrying energy but not the stuff it moves through. Sound, light, earthquakes and Wi-Fi share one vocabulary.

#### The Vocabulary

- **Wavelength** $\lambda$: distance between crests (m). **Frequency** $f$: crests passing per second (Hz). **Period** $T = 1/f$.
- **Wave speed**: $v = f\lambda$. This one equation does an amazing amount of work.
- **Transverse** waves wiggle across the travel direction (a string, light). **Longitudinal** waves squeeze along it (sound in air).
- The medium sets the speed: sound in air at 20°C travels about 343 m/s, in water about 1,480 m/s, in steel about 5,000 m/s. A string with tension $F_T$ and mass per length $\mu$ carries waves at $v = \sqrt{F_T/\mu}$.

#### Superposition and Interference

When two waves overlap, their displacements simply **add**. Crest meets crest: bigger wave (**constructive interference**). Crest meets trough: they cancel (**destructive interference**). Noise-cancelling headphones generate the opposite of incoming sound on purpose. Two notes that are slightly out of tune produce **beats**, a slow throb at $f_{\text{beat}} = \abs{f_1 - f_2}$, which is how musicians tune by ear.

#### Standing Waves

Pin a string at both ends and pluck it. Waves reflect back and forth and interfere into a **standing wave**: fixed **nodes** that never move and **antinodes** that swing the most. Only wavelengths that fit a whole number of half-waves survive:

$$
L = n\,\frac{\lambda}{2} \;\Rightarrow\; f_n = n\,\frac{v}{2L}, \quad n = 1, 2, 3, \ldots
$$

![The first three standing-wave modes on a string fixed at both ends, with one, two and three loops](figures/fig_standing_waves.svg)

*Figure 7. Harmonics on a string. The fundamental ($n = 1$) sets the pitch; the higher harmonics set the timbre, which is why a guitar and a violin playing the same note sound different.*

A guitar's open A string is 0.65 m long and sounds 110 Hz, so its wave speed is $v = 2Lf = 143\ \text{m/s}$. Press a fret to shorten $L$ and the pitch rises.

#### The Doppler Effect

A siren sounds higher coming toward you and lower going away. A moving source bunches its waves up ahead and stretches them behind. For sound, with source speed $v_s$ and observer speed $v_o$ (positive when moving toward each other):

$$
f' = f\,\frac{v + v_o}{v - v_s}
$$

**Worked example.** An ambulance with a 700 Hz siren drives at 25 m/s. Approaching a standing listener: $f' = 700 \times 343/(343 - 25) = 755\ \text{Hz}$. Receding: $700 \times 343/(343 + 25) = 652\ \text{Hz}$. The same effect, for light and radio, measures the speed of cars (radar guns), storms (weather radar) and distant galaxies.

#### Loudness and Your Ears

Sound level in **decibels** is logarithmic: $L = 10\log_{10}(I/I_0)$ with $I_0 = 10^{-12}\ \text{W/m}^2$. Every +10 dB is ten times the intensity. Long exposure above roughly 85 dB (a loud lawnmower) can damage hearing over time; concerts and power tools run well above that. Wear earplugs when you build things.

> **Try It Yourself (10 mins):** (a) A note at 440 Hz: what is its wavelength in air? (b) Two tuning forks at 440 and 444 Hz: what do you hear? (c) Generate both tones in Python (`numpy.sin` at a 44.1 kHz sample rate), add them, and plot the first 0.5 s to *see* the beats.

### 18. Fluids: Pressure, Buoyancy, and Bernoulli

Liquids and gases flow, so we describe them with pressure and density instead of individual forces and masses.

#### Pressure

**Pressure** is force per area, $P = F/A$, in pascals. Sea-level air pressure is about 101 kPa (one **atmosphere**). In a fluid at rest, pressure grows with depth because of the weight of fluid above:

$$
P = P_0 + \rho g h
$$

Every 10 m of water adds about one atmosphere, which is why divers must equalize their ears and why dams are thicker at the bottom. Car tire gauges read **gauge pressure**, the amount above atmospheric; physics formulas usually want **absolute** pressure. Mixing them up is a classic error (see Section 19).

**Hydraulics** uses the fact that pressure spreads evenly through a confined fluid (Pascal's principle): a small force on a small piston makes a big force on a big piston. That's how a car lift raises a car with a hand pump.

#### Buoyancy

**Archimedes' principle:** a submerged object feels an upward buoyant force equal to the weight of the fluid it displaces, $F_B = \rho_{\text{fluid}}\,V_{\text{displaced}}\,g$. If that beats the object's weight, it floats. Ice (about 917 kg/m³) floats in fresh water (1,000 kg/m³) with about 92% of its volume below the surface. A steel ship floats because its hull displaces a lot of water for its mass.

#### Flow: Continuity and Bernoulli

For a liquid flowing through a pipe, what goes in must come out: $A_1 v_1 = A_2 v_2$ (**continuity**). Squeeze a garden hose and the water speeds up.

**Bernoulli's equation** is energy conservation for a flowing fluid. Along a streamline:

$$
P + \tfrac{1}{2}\rho v^2 + \rho g h = \text{constant}
$$

Where the fluid speeds up, its pressure drops. **Worked example:** water leaves a 2.0 cm hose at 1.0 m/s into a 0.50 cm nozzle. Continuity: the area shrinks by 16, so $v_2 = 16\ \text{m/s}$. Bernoulli at the same height: the pressure difference driving that is $\tfrac{1}{2}(1000)(16^2 - 1^2) = 128\ \text{kPa}$, a bit over one atmosphere above the nozzle exit.

> [!CAUTION]
> **Bernoulli's honest caveats.** The equation assumes steady flow, an incompressible fluid (fine for air below about a third of the speed of sound), **no viscosity**, and points on the **same streamline**. Real pipes lose pressure to friction, which Bernoulli ignores, and turbulence breaks it further. And the popular "equal transit time" explanation of wing lift (air over the top must "catch up" with air underneath) is simply false: air over the top actually arrives *earlier*. A wing makes lift by turning the airflow downward; the pressure difference and the downward-pushed air (Newton's third law) are two descriptions of the same thing. Use Bernoulli as a tool, not a magic word.

> **Try It Yourself (8 mins):** (a) What is the absolute pressure 5.0 m under a lake's surface? (b) A water tank has a small hole 2.0 m below its surface. Use Bernoulli to show the jet leaves at $\sqrt{2gh}$ (Torricelli's result) and compute it. (c) Hold a strip of paper under your lower lip and blow across the top. Which explanation fits what you see, and what does the caveat box say about it?

### 19. Temperature, Heat, and the Ideal Gas

Every engine, battery and computer chip deals with heat, usually as the thing you're trying to get rid of.

#### Temperature and Heat Are Different

**Temperature** measures the average kinetic energy of the jiggling molecules. **Heat** ($Q$) is energy transferred because of a temperature difference. A bathtub of warm water holds far more thermal energy than a red-hot needle, even though the needle is hotter. Physics uses **kelvin**: $T_K = T_{°C} + 273.15$, with zero at absolute zero, where molecular motion is at its minimum. Any formula involving gas laws or efficiency needs kelvin.

#### Heating Things Up

Raising a mass $m$ by $\Delta T$ takes

$$
Q = m\,c\,\Delta T
$$

where $c$ is the **specific heat**. Water's is famously large, about 4,186 J/(kg·K), which is why oceans moderate climates and why water is a great coolant. Changing phase takes **latent heat** with no temperature change: about 334 kJ/kg to melt ice and 2,260 kJ/kg to boil water.

**Worked example.** Boil 1.0 kg of water from 20°C in a 2.0 kW kettle. $Q = 1.0 \times 4186 \times 80 = 335\ \text{kJ}$. At 2,000 J/s that's 167 s, about 2.8 minutes, if no heat escapes.

#### Heat Moves Three Ways

- **Conduction:** through a material, molecule to molecule (a hot pan handle). Metals conduct well; air, foam and wool are insulators.
- **Convection:** carried by moving fluid (a fan over a heatsink, rising hot air).
- **Radiation:** infrared light, which needs no medium. Power grows as $T^4$ (the Stefan-Boltzmann law), which is why the Sun heats Earth across empty space.

#### The Ideal Gas Law

For most gases at everyday conditions:

$$
PV = nRT = N k_B T
$$

with $n$ in moles, $R = N_A k_B \approx 8.314\ \text{J/(mol·K)}$, $N$ the number of molecules, and $T$ in kelvin. It ties pressure, volume and temperature together.

**Worked example: tire on a hot road.** A tire reads 220 kPa (gauge) at 10°C. After a highway drive the air is at 40°C. Assume the volume barely changes.

1. Convert to absolute pressure and kelvin: $P_1 = 220 + 101 = 321\ \text{kPa}$; $T_1 = 283\ \text{K}$, $T_2 = 313\ \text{K}$.
2. At constant $V$ and $n$: $P_2 = P_1 T_2/T_1 = 321 \times 313/283 = 355\ \text{kPa}$.
3. Back to gauge: about **254 kPa**. Using gauge pressure and Celsius directly would have given 880 kPa, an obviously wrong answer.

> **Try It Yourself (8 mins):** (a) How much energy does it take to melt a 50 g ice cube at 0°C and warm it to 20°C? (b) How many air molecules are in a 1.0 L bottle at 20°C and 101 kPa? Check with `scipy.constants.k`.

### 20. The Laws of Thermodynamics, Entropy, and Engines

Thermodynamics was born from steam engines and turned out to govern everything. Its laws are simple to state and impossible to cheat.

#### The Four Laws (in Plain English)

- **Zeroth:** if A is in thermal equilibrium with B, and B with C, then A is with C. This is what makes thermometers meaningful.
- **First:** energy is conserved. The change in a system's internal energy is heat added minus work done by the system: $\Delta U = Q - W$. You can't get out more energy than you put in.
- **Second:** heat flows on its own only from hot to cold, and the total **entropy** of an isolated system never decreases. You can't even break even: some heat must always be dumped.
- **Third:** you can't reach absolute zero in a finite number of steps.

#### Entropy

Entropy counts the number of microscopic arrangements consistent with what you see: $S = k_B \ln \Omega$. A shuffled deck has many more possible orders than a sorted one, which is why shuffling never sorts it. Heat spreading out, ink mixing in water, and eggs not unscrambling are all the same statistics. For heat $Q$ added at constant temperature $T$, the entropy change is $\Delta S = Q/T$. Melting 1.0 kg of ice at 273 K adds $334{,}000/273 = 1{,}220\ \text{J/K}$ to its entropy.

#### Heat Engines

A heat engine takes heat from a hot source, turns some of it into work, and dumps the rest into a cold sink. The second law caps its efficiency at the **Carnot limit**:

```mermaid
flowchart TD
    H["Hot reservoir at T_hot"] -- "heat Q_hot in" --> E["Engine"]
    E -- "useful work W out" --> W["Wheels, generator"]
    E -- "waste heat Q_cold out" --> C["Cold reservoir at T_cold"]
```

*Figure 8. Every heat engine, from a car to a power station. Energy in equals work plus waste heat (first law); the waste can never be zero (second law).*

$$
\eta = \frac{W}{Q_{\text{hot}}} \le 1 - \frac{T_{\text{cold}}}{T_{\text{hot}}}
$$

**Worked example.** A power plant's steam is at 550°C (823 K) and its cooling water at 30°C (303 K). The Carnot limit is $1 - 303/823 = 63\%$. Real plants of that kind land well below the limit, because of friction, heat leaks and finite-speed processes. No engineering can beat 63% at those temperatures, which is why designers chase hotter steam and colder sinks.

Run an engine backwards and you have a **refrigerator** or **heat pump**: work moves heat from cold to hot. Because it *moves* heat rather than making it, its coefficient of performance (COP) can exceed 1; the theoretical limit is $T_{\text{hot}}/(T_{\text{hot}} - T_{\text{cold}})$.

> **Try It Yourself (8 mins):** (a) Compute the Carnot efficiency of a car engine running between 900 K and 350 K. (b) Compute the ideal heat-pump COP for heating a 20°C house from 0°C outside air, then from -15°C air. Why do heat pumps work harder in deep cold?

## Part 4: Electricity, Magnetism, Light, and Beyond

Electromagnetism runs every circuit, motor and antenna. Then light, which is an electromagnetic wave, and the two revolutions of the early 1900s at "pro enough" depth.

### 21. Charge, Fields, and Potential

Rub a balloon on your hair and it sticks to the wall: the same force that holds atoms together and carries every bit through your laptop.

#### Charge and Coulomb's Law

Electric **charge** comes in two kinds, positive and negative. Likes repel, opposites attract. Charge is measured in coulombs (C) and comes in lumps of the **elementary charge** $e = 1.602\,176\,634 \times 10^{-19}\ \text{C}$ (exact). Electrons carry $-e$, protons $+e$. Charge is conserved: you can move it around but never create or destroy net charge.

The force between two point charges looks just like gravity, with charge instead of mass:

$$
F = k\,\frac{q_1 q_2}{r^2}, \qquad k = \frac{1}{4\pi\varepsilon_0} \approx 8.99 \times 10^{9}\ \text{N·m}^2/\text{C}^2
$$

Two 1.0 μC charges 10 cm apart push on each other with $8.99 \times 10^9 \times (10^{-6})^2 / 0.10^2 = 0.90\ \text{N}$. That's from a millionth of a coulomb. Electric forces are enormously stronger than gravity; we just rarely notice because matter is almost perfectly neutral.

#### The Field Idea

Instead of "charge A pushes charge B across empty space," physicists say charge A creates an **electric field** $\vb{E}$ everywhere around it, and charge B feels a force $\vb{F} = q\vb{E}$ from the field where it sits. Fields are measured in N/C (equivalently V/m). Field lines point away from positive charges and toward negative ones; closer lines mean a stronger field. Fields turn out to be real: they carry energy, and waves in them are light (Section 24).

#### Potential and Voltage

**Electric potential** $V$ is potential energy per unit charge, in volts (1 V = 1 J/C). A charge $q$ moving through a potential difference $\Delta V$ gains or loses energy $q\,\Delta V$. Voltage is like height for water: current flows "downhill" from high to low potential through a circuit. An electron accelerated through 1 V gains one **electron-volt**, $1\ \text{eV} = 1.602 \times 10^{-19}\ \text{J}$, the natural energy unit for atoms (Section 27).

In a uniform field (between two parallel plates), $E = \Delta V/d$. Plates 1 mm apart at 9 V have a field of 9,000 V/m.

#### Capacitors

A **capacitor** is two conductors separated by an insulator; it stores charge $Q = CV$ and energy $\tfrac{1}{2}CV^2$. For parallel plates, $C = \varepsilon_0 A/d$ (times a material factor if there's something between them), with $\varepsilon_0 \approx 8.854 \times 10^{-12}\ \text{F/m}$. Capacitors smooth power supplies, time circuits, and fire camera flashes.

> [!WARNING]
> **Stored charge bites.** Large capacitors (camera flashes, microwave ovens, power supplies) can hold a dangerous charge long after unplugging. Don't open mains-powered equipment; leave high-voltage repairs to qualified technicians.

> **Try It Yourself (8 mins):** (a) How many electrons make up 1 C of charge? (b) Find the energy stored in a 1,000 μF capacitor charged to 12 V. (c) An electron crosses a 2.0 kV potential difference in an old CRT. What is its kinetic energy in eV and in joules?

### 22. Circuits: Ohm, Kirchhoff, and RC

Circuits are physics you can debug with a \$15 multimeter. Three ideas carry you a long way.

#### Current, Voltage, Resistance

**Current** $I$ is charge flow per second, in amperes. **Voltage** $V$ is the push. **Resistance** $R$, in ohms (Ω), is how hard the material fights the flow. For many materials they're related by **Ohm's law**:

$$
V = I R, \qquad P = I V = I^2 R = \frac{V^2}{R}
$$

The power line tells you how much a resistor heats up, and whether it'll burn.

**Worked example: an LED resistor.** A red LED drops about 2.0 V and wants about 15 mA. From a 5.0 V supply, the resistor must drop the other 3.0 V at 15 mA: $R = 3.0/0.015 = 200\ \Omega$. It dissipates $3.0 \times 0.015 = 45\ \text{mW}$, so a common 1/4 W resistor is fine.

Resistors in **series** add: $R = R_1 + R_2$. In **parallel**, reciprocals add: $1/R = 1/R_1 + 1/R_2$, so two equal resistors in parallel give half the resistance.

#### Kirchhoff's Two Laws

Every circuit, however tangled, obeys two conservation laws:

- **Current law (KCL):** current into any junction equals current out (charge is conserved).
- **Voltage law (KVL):** voltage changes around any closed loop sum to zero (energy is conserved).

Write one equation per unknown and solve. Computers love this, because the equations are linear. Here a 9.0 V battery feeds node A through $R_1 = 100\ \Omega$; from A, $R_2 = 200\ \Omega$ goes to ground and $R_3 = 300\ \Omega$ goes to node B, which returns to ground through $R_4 = 400\ \Omega$. KCL at each node, rearranged into matrix form:

```python
import numpy as np

V0, R1, R2, R3, R4 = 9.0, 100, 200, 300, 400
# KCL at A: (V0-VA)/R1 = VA/R2 + (VA-VB)/R3     KCL at B: (VA-VB)/R3 = VB/R4
G = np.array([[1/R1 + 1/R2 + 1/R3, -1/R3],
              [-1/R3,               1/R3 + 1/R4]])
b = np.array([V0 / R1, 0.0])
VA, VB = np.linalg.solve(G, b)
print(f"VA = {VA:.3f} V, VB = {VB:.3f} V, battery current = {1000 * (V0 - VA) / R1:.2f} mA")
```

```text
VA = 5.478 V, VB = 3.130 V, battery current = 35.22 mA
```

This is **nodal analysis**, and it's exactly what circuit simulators like SPICE do, at scale.

#### RC Circuits: Physics With a Clock

Charge a capacitor $C$ through a resistor $R$ and the voltage doesn't jump; it creeps up exponentially with **time constant** $\tau = RC$:

$$
V_C(t) = V_0\left(1 - e^{-t/RC}\right)
$$

After one $\tau$ it's at 63%; after five, it's essentially full. Discharging is the mirror image, $V_0 e^{-t/RC}$.

![Charging and discharging curves of a capacitor plotted against time in units of RC, crossing 63 and 37 percent at one time constant](figures/fig_rc.svg)

*Figure 9. RC charging and discharging. The same exponential shows up in cooling coffee, radioactive decay and a falling object approaching terminal velocity.*

A 10 kΩ resistor with a 100 μF capacitor gives $\tau = 10^4 \times 10^{-4} = 1.0\ \text{s}$: a simple timer. RC filters also set which frequencies pass, which is how audio tone controls and sensor smoothing work. *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices* puts these to work with real parts.

> **Try It Yourself (10 mins):** (a) Three 1 kΩ resistors: find every resistance you can make with them. (b) Simulate a short at $R_4$ by setting it in the code to a tiny value like `1e-9` Ω (literally setting `R4 = 0` divides by zero in `1/R4`, a classic quirk of conductance-based nodal analysis). Predict $V_B$ first. (c) How long until a 470 μF capacitor charged through 2.2 kΩ reaches 90% of the supply?

### 23. Magnetism and Induction: Motors, Generators, Transformers

Magnetism looked like a separate force for centuries. Then in 1820 Ørsted noticed a current deflecting a compass needle, and in 1831 Faraday found the reverse: a changing magnetic field makes a current. Those two facts built the electrical age.

#### Magnetic Forces

Moving charges make **magnetic fields** $\vb{B}$ (measured in teslas; Earth's field is a few tens of microtesla, a fridge magnet around a few millitesla). And magnetic fields push on moving charges, sideways:

$$
\vb{F} = q\,\vb{v}\times\vb{B}, \qquad \vb{F} = I\,\vb{L}\times\vb{B} \ \ \text{(for a wire)}
$$

The cross product means the force is perpendicular to both the motion and the field. That sideways push makes charged particles circle in a field (the principle behind particle accelerators and mass spectrometers) and makes current-carrying wires move.

**Motors.** Put a loop of wire carrying current in a magnetic field. The two sides of the loop feel opposite forces: a torque. Flip the current every half turn (with a commutator or electronics) and the loop keeps spinning. Every electric motor, from a phone's vibration buzzer to an electric car, is this idea.

#### Faraday's Law of Induction

The **magnetic flux** $\Phi = BA\cos\theta$ is how much field passes through a loop. Change it (move a magnet, spin the loop, vary the current in a nearby coil) and you induce a voltage:

$$
\mathcal{E} = -N\,\frac{\Delta \Phi}{\Delta t}
$$

for a coil of $N$ turns. The minus sign is **Lenz's law**: the induced current opposes the change that caused it. Drop a strong magnet down a copper pipe and it falls slowly, braked by the currents it induces. Induction runs **generators** (a motor in reverse: spin it and current comes out), wireless phone chargers, electric guitar pickups, and the regenerative brakes of electric cars.

#### Transformers and Why the Grid Uses High Voltage

Two coils on one iron core: alternating current in the first makes a changing flux that induces voltage in the second. The voltage ratio is the turns ratio:

$$
\frac{V_2}{V_1} = \frac{N_2}{N_1}
$$

Power is conserved (minus small losses), so stepping voltage up steps current down. **Worked example:** send 10 MW through lines with 5.0 Ω total resistance. At 10 kV the current is 1,000 A and the line loss is $I^2R = 5\ \text{MW}$, half the power! At 100 kV the current is 100 A and the loss is 50 kW, half a percent. That $I^2R$ argument is why transmission lines run at hundreds of kilovolts and transformers near your house step it back down.

> **Try It Yourself (8 mins):** (a) A phone charger steps 120 V AC down to 6 V AC before rectifying it. What turns ratio does it need? (b) Wave a magnet quickly near a coil of wire connected to a multimeter on its millivolt range, then slowly. What changes, and which law says so?

### 24. Light: Reflection, Refraction, and Lenses

In the 1860s Maxwell's equations predicted electromagnetic waves traveling at exactly the measured speed of light. Light *is* an electromagnetic wave, one narrow band of a spectrum that runs from radio through microwaves, infrared, visible (about 380 to 750 nm), ultraviolet, X-rays and gamma rays. All travel at $c = 299\,792\,458\ \text{m/s}$ in vacuum.

#### Rays: the Engineer's Shortcut

When objects are much bigger than the wavelength, light travels in straight lines we call **rays**. Two rules cover most optics:

- **Reflection:** angle of incidence equals angle of reflection (measured from the normal, the line perpendicular to the surface).
- **Refraction:** light slows in a material by its **index of refraction** $n = c/v$ (about 1.00 for air, 1.33 for water, 1.5 for glass), and bends at a boundary according to **Snell's law**:

$$
n_1 \sin\theta_1 = n_2 \sin\theta_2
$$

Going into a denser material, light bends toward the normal; coming out, away from it. That's why a straw looks broken in a glass of water and pools look shallower than they are.

**Total internal reflection.** Light going from glass to air bends away from the normal; past the **critical angle** $\theta_c = \arcsin(n_2/n_1)$, it can't get out at all and reflects perfectly. Optical fibers trap light this way for kilometers.

```python
import numpy as np

def refract(theta1_deg, n1, n2):
    s = n1 * np.sin(np.radians(theta1_deg)) / n2
    return None if s > 1 else np.degrees(np.arcsin(s))   # None = total internal reflection

print("air -> water at 40 deg:", round(refract(40, 1.00, 1.33), 1), "deg")
print("critical angle, water -> air:", round(np.degrees(np.arcsin(1 / 1.33)), 1), "deg")
print("critical angle, glass -> air:", round(np.degrees(np.arcsin(1 / 1.50)), 1), "deg")
print("glass -> air at 50 deg:", refract(50, 1.50, 1.00))
```

```text
air -> water at 40 deg: 28.9 deg
critical angle, water -> air: 48.8 deg
critical angle, glass -> air: 41.8 deg
glass -> air at 50 deg: None
```

The index also varies a little with wavelength (**dispersion**), so a prism spreads white light into a rainbow, and raindrops do the same in the sky.

#### Thin Lenses

A converging lens brings parallel rays to a **focal point** at distance $f$. Object distance $d_o$ and image distance $d_i$ obey the **thin-lens equation**, with magnification $m$:

$$
\frac{1}{f} = \frac{1}{d_o} + \frac{1}{d_i}, \qquad m = -\frac{d_i}{d_o}
$$

**Worked example.** A camera's 50 mm lens photographs a person 2.0 m away. $1/d_i = 1/50 - 1/2000$, so $d_i = 51.3$ mm: the lens must sit 1.3 mm farther from the sensor than for a distant scene. That small shift is focusing. The magnification is $-51.3/2000 = -0.026$: the image is small and upside down (cameras and your eye both flip images; your brain and software flip them back).

> **Try It Yourself (8 mins):** (a) A fish looks up at the surface. Beyond what angle from vertical does it see a mirror instead of the sky? (b) A magnifying glass with $f = 10$ cm holds a stamp 8.0 cm away. Find $d_i$ and $m$. What does a negative $d_i$ mean?

### 25. Waves of Light: Interference and Diffraction

Ray optics says light goes in straight lines. Squeeze it through a slit about as narrow as its wavelength and it spreads out and makes patterns of bright and dark bands, proof that it's a wave. Thomas Young's double-slit experiment around 1801 is the classic demonstration.

#### The Double Slit

Two narrow slits a distance $d$ apart act like two in-step sources. On a far screen, the paths from the two slits differ by $d\sin\theta$. Where that difference is a whole number of wavelengths, the waves arrive crest to crest and add up: a bright band.

$$
d \sin\theta = m\lambda, \qquad m = 0, \pm 1, \pm 2, \ldots
$$

A **diffraction grating** is the same with thousands of slits; the bright lines become very sharp, which makes gratings the heart of spectrometers that identify chemicals by the colors they emit.

**Worked example: a CD as a grating.** The tracks on a CD are about 1.6 μm apart. A red 650 nm laser reflected off it makes a first-order spot at $\sin\theta = 0.650/1.6 = 0.41$, so $\theta \approx 24°$. That rainbow sheen on a CD is diffraction.

#### Diffraction and the Limit of Sharpness

A single opening of width $a$ spreads light into a central blob with its first dark edge at $a\sin\theta = \lambda$. For a circular lens or mirror of diameter $D$, the smallest angle it can resolve is about

$$
\theta_{\min} \approx 1.22\,\frac{\lambda}{D}
$$

This **diffraction limit** is why telescopes are big, why microscopes can't see much smaller than the wavelength of light, and why chip makers moved to extreme-ultraviolet light to print ever-smaller transistors.

#### Polarization, Briefly

Light's electric field wiggles perpendicular to its travel; a polarizing filter passes one direction. Glare off water is partly polarized, which is why polarized sunglasses cut it.

> [!WARNING]
> **Laser safety comes first.** For hands-on optics, use only low-power visible lasers: Class 1 or Class 2 (at most 1 mW) under the international IEC 60825-1 classes. Never look into the beam or aim it at people, animals, vehicles or aircraft (aiming at aircraft is a federal crime in the US). Cheap pointers sold as "under 5 mW" often measure far higher. Class 3B and 4 lasers can blind instantly and need wavelength-specific safety glasses and training. *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices* covers laser classes in depth.

> **Try It Yourself (10 mins):** (a) A grating with 600 lines/mm is lit by 532 nm green light. Find the first- and second-order angles. Is there a third order? (b) Estimate the smallest angle your eye (pupil about 3 mm) can resolve in green light, and how far away two car headlights 1.5 m apart can be before they blur into one.

### 26. Special Relativity Basics

In 1905 Einstein took two simple-sounding statements seriously: (1) the laws of physics are the same for everyone moving at constant velocity, and (2) the speed of light in vacuum is the same for every such observer, no matter how fast they or the source move. The second breaks common sense: for it to hold, time and space themselves must stretch.

#### The Lorentz Factor

Everything in special relativity flows from one number:

$$
\gamma = \frac{1}{\sqrt{1 - v^2/c^2}}
$$

At everyday speeds $\gamma$ is 1 to many decimal places, which is why Newton works for cars and rockets. Near $c$ it shoots toward infinity.

- **Time dilation:** a moving clock ticks slow. A process lasting $\Delta t_0$ in its own rest frame takes $\Delta t = \gamma\,\Delta t_0$ as measured by someone it moves past.
- **Length contraction:** a moving object is shorter along its motion by $1/\gamma$.
- **Simultaneity is relative:** two events at the same time for one observer can happen at different times for another.
- **Mass-energy:** an object at rest has energy $E = mc^2$; its total energy moving is $\gamma mc^2$. Nothing with mass reaches $c$, because that would take infinite energy.

#### Two Real-World Checks

**Muons.** Cosmic rays make muons about 10–15 km up. A muon at rest lives about 2.2 μs on average; even at nearly $c$, that's only about 660 m of travel. Yet plenty reach the ground. At $v = 0.995c$, $\gamma \approx 10$: from our frame their clocks run ten times slow, so they last long enough.

**GPS.** Satellite clocks move fast (they tick slower by about 7 μs per day from special relativity) and sit higher in Earth's gravity (they tick faster by about 45 μs per day from general relativity). The net is about 38 μs per day, and the system corrects for it. Light travels about 11 km in 38 μs, so ignoring relativity would ruin positioning within a day.

```python
import numpy as np
c = 299_792_458.0
for frac in (1e-6, 0.1, 0.5, 0.9, 0.995, 0.9999):
    gamma = 1 / np.sqrt(1 - frac**2)
    print(f"v = {frac:<7} c  ->  gamma = {gamma:10.6f}")
print(f"GPS: 38 microseconds of light travel = {c * 38e-6 / 1000:.1f} km")
```

```text
v = 1e-06   c  ->  gamma =   1.000000
v = 0.1     c  ->  gamma =   1.005038
v = 0.5     c  ->  gamma =   1.154701
v = 0.9     c  ->  gamma =   2.294157
v = 0.995   c  ->  gamma =  10.012523
v = 0.9999  c  ->  gamma =  70.712446
GPS: 38 microseconds of light travel = 11.4 km
```

> **Try It Yourself (8 mins):** (a) A spacecraft passes Earth at $0.6c$. Find $\gamma$ (it's a nice number). If its trip takes 10 years by Earth clocks, how long by the crew's clocks? (b) How much energy, in joules, is locked in 1 g of mass? Compare to the roughly 4 GJ released by a tonne of TNT.

### 27. A Doorway to Modern Physics: Photons, Atoms, Nuclei

Around 1900, classical physics started failing for very small things. The fix, quantum mechanics, has its own guide (*The "Pro Enough" Guide to Quantum Mechanics*); here's the doorway.

#### Photons

Light comes in lumps called **photons**, each carrying energy

$$
E = hf = \frac{hc}{\lambda}, \qquad hc \approx 1240\ \text{eV·nm}
$$

with $h = 6.626\,070\,15 \times 10^{-34}\ \text{J·s}$ (exact). A 530 nm green photon carries $1240/530 = 2.34\ \text{eV}$. In the **photoelectric effect**, light knocks electrons out of a metal only if each photon has enough energy, however bright the light is. Explaining that won Einstein his Nobel Prize, and it's how solar cells and camera sensors work: one photon, one electron.

#### Atoms

Electrons in atoms can only have certain energies. For hydrogen,

$$
E_n = -\frac{13.6\ \text{eV}}{n^2}, \qquad n = 1, 2, 3, \ldots
$$

When an electron drops from level 3 to level 2, it emits a photon of $13.6(1/4 - 1/9) = 1.89\ \text{eV}$, wavelength $1240/1.89 = 656\ \text{nm}$: the red line astronomers see in glowing hydrogen nebulae. Each element has its own fingerprint of lines, which is how we know what stars are made of. Particles have waves too: an electron's **de Broglie wavelength** is $\lambda = h/p$, which is why electron microscopes can see things far smaller than light can.

#### Nuclei

The nucleus packs protons and neutrons into about $10^{-15}$ m, held by the strong nuclear force. Nuclear energies are about a million times chemical ones (MeV instead of eV), which is why a kilogram of uranium fuel goes so much further than a kilogram of coal. **Fission** splits heavy nuclei; **fusion** joins light ones (the Sun). Both release energy because the products are slightly lighter, and $E = mc^2$ accounts for the difference.

Unstable nuclei decay randomly, but in bulk they follow a **half-life**: after each half-life, half remain.

$$
N(t) = N_0 \left(\tfrac{1}{2}\right)^{t / t_{1/2}}
$$

Carbon-14's half-life is about 5,730 years, which makes it a clock for dating once-living material.

```python
h, c, eV = 6.62607015e-34, 299792458.0, 1.602176634e-19
for name, nm in [("red 656 nm", 656), ("green 530 nm", 530), ("UV-C 254 nm", 254)]:
    E = h * c / (nm * 1e-9) / eV
    print(f"{name:13s} photon: {E:.2f} eV")
print(f"C-14 left after 10,000 years: {100 * 0.5 ** (10_000 / 5730):.0f}%")
```

```text
red 656 nm    photon: 1.89 eV
green 530 nm  photon: 2.34 eV
UV-C 254 nm   photon: 4.88 eV
C-14 left after 10,000 years: 30%
```

The UV photon's 4.9 eV can break bonds in DNA, which is why UV-C lamps sterilize and UV burns skin while red light doesn't, however bright.

> **Try It Yourself (8 mins):** (a) Find the wavelength of the hydrogen photon from level 2 to level 1. Is it visible? (b) A sample has 1/8 of its original carbon-14. How old is it? (c) Your phone's camera sensor is silicon, which needs about 1.1 eV per photon to free an electron. What's the longest wavelength it can detect?

## Part 5: Hands-On: Fly a Model Rocket on Paper and in Code

Time to use everything at once: over eight sections you'll take one model rocket from a thrust curve to a flight prediction, using impulse, Newton's second law with changing mass, drag, numerical integration, an energy audit, stability, terminal velocity, and real sensor data. 

### 28. The Plan, and Safety First

#### The Rocket

Our example is a classic beginner model: a cardboard body tube 25 mm across, a plastic nose cone, three balsa fins, and a parachute. With an empty motor case it masses 62 g; the propellant adds 12 g, for 74 g at liftoff. It flies on a C-class motor. These numbers are typical of small kits but invented for this guide; your rocket will differ, and the point is that you'll be able to plug in yours.

#### The Flight, Phase by Phase

```mermaid
flowchart LR
    A["On the pad"] -- "ignition" --> B["Powered ascent (burn)"]
    B -- "burnout" --> C["Coast upward"]
    C -- "delay charge fires" --> D["Ejection near apogee"]
    D --> E["Descent under parachute"]
    E --> F["Landing and recovery"]
```

*Figure 10. A model rocket's flight. A standard single-use motor has three jobs: thrust, then a smoke-tracking delay while it coasts, then a small ejection charge that pops the nose cone and parachute out.*

#### Safety Is Not Optional

Model rocketry has a good safety record because hobbyists follow written safety codes. In the US that's the **National Association of Rocketry (NAR) Model Rocket Safety Code** (the Tripoli Rocketry Association has matching rules for high-power flying); other countries have their own national bodies and laws. Read the current code from the official source before you fly. The core rules, in spirit:

- **Use only commercially made, certified motors**, exactly as the manufacturer directs. Never modify a motor, and **never make your own motors or propellant.** Homemade propellant is how people get badly hurt, and in many places it's illegal.
- Launch with an **electrical launch system** that has a safety interlock (a removable key) and a countdown. Never use fuses or matches.
- Stand back the required distance, and never approach a rocket that misfired until the waiting period has passed and the system is disarmed.
- Launch nearly vertically from a launch rod or rail, never at a target, and never in high winds (the NAR code sets a 20 mph limit), near aircraft, power lines, buildings, dry grass or people who aren't expecting it.
- Use a recovery system (parachute or streamer) so the rocket returns safely, and never try to catch it or retrieve it from power lines or trees.
- Check local laws and get permission for the field. Better yet, fly your first rockets at a club launch, where experienced people run the range.

> [!IMPORTANT]
> **This part teaches analysis, not motor making.** Everything here takes the motor as a sealed, certified black box with a published thrust curve. We never discuss propellant chemistry or construction, and you shouldn't either.

> **Try It Yourself (5 mins):** Find your country's model-rocketry body and read its safety code. Write down the three rules you think a beginner is most likely to break and why each one exists, in physics terms.

### 29. The Thrust Curve and Total Impulse

#### Reading a Motor

Model rocket motors are labeled with a code like **C6-5**: the letter is the **total impulse** class, the first number is the average thrust in newtons, and the last number is the delay in seconds between burnout and the ejection charge. Each letter doubles the impulse range of the one before: an A motor delivers 1.26–2.50 N·s, B up to 5.00, C up to 10.00, D up to 20.00, and so on. A C motor delivers roughly twice the total impulse (momentum push) of a B.

Certification agencies test-fire motors and publish the **thrust curve** (force against time); community sites such as ThrustCurve.org collect them.

#### Our Illustrative Curve

We use an **illustrative curve made up for teaching**, shaped like real black-powder motors: a sharp ignition spike to get off the rod fast, then a long, lower sustain phase.

![Thrust versus time for the illustrative C-class motor: a spike to 14 N at 0.2 s, then about 4.5 N until burnout at 1.85 s, with the area under the curve shaded](figures/fig_thrust_curve.svg)

*Figure 11. The illustrative C-class thrust curve used in Part 5. Not data for any real motor. The shaded area is the total impulse.*

#### Impulse Is the Area

Section 12 said impulse is force times time. When the force changes, impulse is the **area under the force-time curve**, $J = \int F\,dt$. With a curve made of straight segments, the trapezoid rule is exact:

```python
import numpy as np

# Illustrative C-class thrust curve (time in s, thrust in N). Made up for teaching,
# shaped like real black-powder motors: NOT data for any real product.
T_PTS = np.array([0.00, 0.05, 0.20, 0.35, 0.50, 1.70, 1.85])
F_PTS = np.array([0.0, 6.0, 14.0, 6.0, 4.5, 4.5, 0.0])

impulse = np.trapezoid(F_PTS, T_PTS)          # area under the curve, N*s
burn = T_PTS[-1]
letters = "ABCDEFG"                            # A tops out at 2.5 N*s; each letter doubles
cls = letters[int(np.ceil(np.log2(impulse / 2.5)))] if impulse > 1.25 else "smaller than A"
print(f"total impulse {impulse:.2f} N*s over {burn:.2f} s -> class {cls}")
print(f"average thrust {impulse / burn:.1f} N, peak {F_PTS.max():.0f} N")
liftoff_weight = 0.074 * 9.81
print(f"peak thrust-to-weight {F_PTS.max() / liftoff_weight:.0f}:1, average {impulse / burn / liftoff_weight:.1f}:1")
```

```text
total impulse 9.67 N*s over 1.85 s -> class C
average thrust 5.2 N, peak 14 N
peak thrust-to-weight 19:1, average 7.2:1
```

So our motor would be labeled roughly "C5". (`np.trapezoid` is the NumPy 2 name; older NumPy calls it `np.trapz`.)

**Thrust-to-weight** matters because the rocket must be moving fast when it leaves the rod, where the fins take over steering (Section 33). A common rule of thumb is at least 5:1 average; our 7:1 is comfortable.

> **Try It Yourself (8 mins):** (a) Compute the impulse of the curve by hand by splitting it into triangles and rectangles. (b) Look up the published curve for a real C-class motor and compare its peak, burn time and total impulse with ours.

### 30. The Back-of-Envelope Flight

Before simulating, a pro asks: "Roughly what should I expect?"

#### Step 1: Speed at Burnout (Impulse, Ignoring Drag)

The impulse changes momentum. Gravity steals some during the burn. Treating the mass as its average, about 68 g:

$$
v_{\text{bo}} \approx \frac{J}{m} - g\,t_b = \frac{9.67}{0.068} - 9.81 \times 1.85 \approx 142 - 18 = 124\ \text{m/s}
$$

#### Step 2: Height at Burnout

Speed rises from 0 to about 124 m/s, unevenly. If it rose steadily, the average speed would be half the final, giving $\tfrac{1}{2}(124)(1.85) \approx 115\ \text{m}$.

#### Step 3: Coast Height (Energy, Ignoring Drag)

After burnout the rocket coasts upward, trading kinetic for potential energy (Section 11): $h = v^2/2g = 124^2/19.6 \approx 780\ \text{m}$.

#### Step 4: Total, and a Drag Warning

No-drag apogee: about $115 + 780 \approx 900\ \text{m}$.

Now the sanity check on the sanity check. How big is drag at 124 m/s? $F_D = \tfrac{1}{2}(1.225)(0.5)(4.9 \times 10^{-4})(124)^2 \approx 2.3\ \text{N}$, more than **three times the rocket's weight**. Drag is not a small correction here; it will cut the answer by a large factor. The no-drag number is an upper limit and nothing more. That's precisely the situation where a simulation earns its keep.

> [!TIP]
> **Always estimate before you simulate.** If your code later says 9,000 m or 9 m, you know instantly that something is broken.

> **Try It Yourself (8 mins):** Redo the estimate for the same rocket on a B-class motor with half the impulse and the same burn time. Does the no-drag apogee halve? (It doesn't. Why?)

### 31. Simulating the Flight With Gravity and Drag

Now the real thing. The state is altitude $y$ and vertical velocity $v$. The forces are thrust (from the curve), drag (opposing velocity) and weight, with a mass that drops as propellant burns. Newton's second law gives the acceleration:

$$
a = \frac{F_{\text{thrust}}(t) - \tfrac{1}{2}\rho C_d A\, v\abs{v}}{m(t)} - g
$$

Writing drag as $v\abs{v}$ instead of $v^2$ keeps it pointing against the motion whichever way the rocket moves. We assume the propellant mass burns away in proportion to the impulse delivered so far, a standard simple model.

Save this as `rocket_sim.py`; later sections import it.

```python
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid

# --- motor: illustrative C-class curve (time s, thrust N); NOT real motor data ---
T_PTS = np.array([0.00, 0.05, 0.20, 0.35, 0.50, 1.70, 1.85])
F_PTS = np.array([0.0, 6.0, 14.0, 6.0, 4.5, 4.5, 0.0])
T_BURN = T_PTS[-1]
I_TOTAL = np.trapezoid(F_PTS, T_PTS)

# --- rocket ---
M_DRY, M_PROP = 0.062, 0.012        # kg: airframe + empty motor case, propellant
DIAM, CD = 0.025, 0.5               # m, drag coefficient (a typical model-rocket value)
G, RHO = 9.81, 1.225
AREA = np.pi * (DIAM / 2) ** 2
RAIL = 1.0                          # m of launch rod

tt = np.linspace(0, T_BURN, 500)
I_cum = cumulative_trapezoid(np.interp(tt, T_PTS, F_PTS), tt, initial=0)

def thrust(t):
    return np.interp(t, T_PTS, F_PTS, left=0.0, right=0.0)

def mass(t):  # propellant burns in proportion to impulse delivered
    return M_DRY + M_PROP * (1 - np.interp(t, tt, I_cum) / I_TOTAL)

def drag(v, cd=CD):
    return 0.5 * RHO * cd * AREA * v * abs(v)

def rhs(t, s, cd=CD):
    y, v = s
    a = (thrust(t) - drag(v, cd)) / mass(t) - G
    if y <= 0 and a < 0:            # sitting on the pad until thrust beats weight
        a = 0.0
    return [v, a]

def apogee(t, s, cd=CD):
    return s[1] if t > T_BURN else 1.0
apogee.terminal, apogee.direction = True, -1

def fly(cd=CD):
    return solve_ivp(rhs, (0, 60), [0.0, 0.0], args=(cd,), events=apogee, max_step=0.005)

if __name__ == "__main__":
    sol = fly()
    t, y, v = sol.t, sol.y[0], sol.y[1]
    i_rail = np.argmax(y >= RAIL)
    i_bo = np.argmax(t >= T_BURN)
    print(f"leaves the {RAIL:.0f} m rod at {v[i_rail]:.1f} m/s (t = {t[i_rail]:.2f} s)")
    print(f"burnout:  t = {t[i_bo]:.2f} s, altitude {y[i_bo]:.0f} m, speed {v[i_bo]:.0f} m/s")
    print(f"max speed {v.max():.0f} m/s, peak acceleration {np.gradient(v, t).max() / G:.0f} g")
    print(f"apogee:   {y[-1]:.0f} m at t = {t[-1]:.1f} s  (coast {t[-1] - T_BURN:.1f} s)")
    for cd in (0.0, 0.3, 0.5, 0.7):
        s = fly(cd)
        print(f"  Cd = {cd:.1f}: apogee {s.y[0, -1]:4.0f} m at {s.t[-1]:4.1f} s")
```

```text
leaves the 1 m rod at 16.9 m/s (t = 0.18 s)
burnout:  t = 1.85 s, altitude 121 m, speed 102 m/s
max speed 104 m/s, peak acceleration 19 g
apogee:   385 m at t = 8.4 s  (coast 6.6 s)
  Cd = 0.0: apogee  924 m at 14.5 s
  Cd = 0.3: apogee  479 m at  9.6 s
  Cd = 0.5: apogee  385 m at  8.4 s
  Cd = 0.7: apogee  328 m at  7.7 s
```

![Altitude and vertical speed against time for the model rocket, with and without drag; drag cuts the apogee from about 920 m to about 385 m](figures/fig_flight_profile.svg)

*Figure 12. Simulated flight. The shaded band is the 1.85 s burn. Drag barely matters at first, when the rocket is slow, then dominates: it cuts the apogee by more than half.*

#### Reading the Results

- **Check against Section 30.** The no-drag run gives 924 m, matching our 900 m estimate. The code and the pencil agree where they should, which is good evidence the code is right.
- **Rod exit at about 17 m/s.** Fast enough for the fins to have real authority; a common guideline is at least about 15 m/s.
- **Choosing a delay.** The rocket coasts 6.6 s after burnout. Delays come in a few standard lengths. Ejecting a little early (while still rising slowly) is gentler than ejecting late (while diving fast), so a 5 or 6 s delay suits this rocket better than 8.
- **Drag uncertainty dominates.** Changing $C_d$ from 0.3 to 0.7 moves the apogee from 479 m to 328 m. If you want a better prediction, the most valuable thing to measure is drag. Free **OpenRocket** estimates $C_d$ from your rocket's shape and adds wind, launch angle and more.

> **Try It Yourself (12 mins):** (a) Add 20 g of mass (a payload) and re-run. How much apogee do you lose, and does the rod-exit speed stay above 15 m/s? (b) Plot acceleration against time from `np.gradient(v, t)` and find the instant of peak g.

### 32. Check It With Energy

A plausible number is not a correct one. A strong independent check is an **energy audit**: every joule the motor puts in must end up somewhere.

#### Where the Energy Goes

The motor does work on the rocket, $W = \int F_{\text{thrust}}\,v\,dt$. That work ends up as:

1. **Energy lost to drag**, $\int F_D\,v\,dt$, heating and stirring the air;
2. **Energy left in the rocket** at apogee, $mgh$ (it's momentarily stopped, so no kinetic energy);
3. A subtle one: **energy carried off with the burned propellant.** The propellant was lifted and accelerated along with the rocket before it burned. When it leaves as exhaust, its share of kinetic and potential energy leaves with it.

```python
import numpy as np
from rocket_sim import fly, thrust, drag, mass, G, T_BURN, M_DRY

sol = fly()
t, y, v = sol.t, sol.y[0], sol.y[1]
F, D, m = thrust(t), drag(v), np.array([mass(ti) for ti in t])

W_thrust = np.trapezoid(F * v, t)                 # work done by the motor on the rocket
W_drag = np.trapezoid(D * v, t)                   # energy handed to the air
E_end = 0.5 * m[-1] * v[-1]**2 + m[-1] * G * y[-1]
E_spent = -np.trapezoid(np.gradient(m, t) * (0.5 * v**2 + G * y), t)  # carried off by burned propellant

print(f"work by thrust          {W_thrust:6.1f} J")
print(f"lost to drag            {W_drag:6.1f} J")
print(f"carried off by exhaust  {E_spent:6.1f} J  (KE+PE of propellant before it burned)")
print(f"left at apogee (m g h)  {E_end:6.1f} J")
print(f"balance check: {W_thrust:.1f} vs {W_drag + E_spent + E_end:.1f} J")

# Coast phase only: mass is constant, so the bookkeeping is simple
i = np.argmax(t >= T_BURN)
E_bo = 0.5 * M_DRY * v[i]**2 + M_DRY * G * y[i]
coast_drag = np.trapezoid(D[i:] * v[i:], t[i:])
print(f"coast: {E_bo:.1f} J at burnout = {E_end:.1f} J at apogee + {coast_drag:.1f} J of drag")
```

```text
work by thrust           548.5 J
lost to drag             285.3 J
carried off by exhaust    29.1 J  (KE+PE of propellant before it burned)
left at apogee (m g h)   234.1 J
balance check: 548.5 vs 548.5 J
coast: 398.5 J at burnout = 234.1 J at apogee + 164.5 J of drag
```

The books balance to the last tenth of a joule. That's strong evidence that the integrator, the mass model and the drag sign are all consistent. If you'd accidentally written `+ drag`, the balance would fail loudly.

#### What the Audit Teaches

- **More than half the motor's useful work goes into the air.** Drag is the enemy of altitude; that's why competition rockets are slim, smooth and sanded.
- **The rocket is a terrible engine, and that's fine.** The propellant's chemical energy is far larger than the 549 J of work done on the rocket; most of it leaves as hot, fast exhaust. Rockets trade efficiency for simplicity and enormous power in a tiny package.

> **Try It Yourself (8 mins):** Run the energy audit with $C_d = 0$. What should "lost to drag" be? What happens to the apogee energy? Then deliberately break the code (flip the sign of drag in `rhs`) and watch the balance check fail.

### 33. Will It Fly Straight? Center of Pressure vs Center of Gravity

A rocket that's not **stable** doesn't go up; it loops, cartwheels, and can fly in any direction, including toward people. Stability is pure Section 13: torques about the center of mass.

#### Two Special Points

- The **center of gravity (CG)** is the balance point, where the weight effectively acts. Find it by balancing the fully loaded rocket (motor installed) on a finger or a string.
- The **center of pressure (CP)** is where the aerodynamic forces effectively act when the rocket tilts into the airflow, a bit like the balance point of the rocket's side-on silhouette in the wind. Fins add a lot of side area at the back, which pulls the CP rearward.

![Side view of a model rocket with the center of gravity marked ahead of the center of pressure, separated by one to two body diameters](figures/fig_rocket_cp_cg.svg)

*Figure 13. A stable rocket has its CG ahead of its CP. If a gust tilts the nose, the air pushes on the fins behind the CG and swings the nose back into the wind, like a weathervane or the feathers on an arrow.*

#### The Rule

**The CG must be ahead of (closer to the nose than) the CP.** The distance between them, divided by the body diameter, is the **stability margin** in **calibers**. Hobbyists aim for roughly 1 to 2 calibers. Less, and the rocket wobbles or goes unstable; much more, and it **weathercocks**, turning sharply into any crosswind and flying off at an angle.

**Worked example.** Our 25 mm rocket balances 27 cm from the nose tip with the motor installed. OpenRocket says the CP is 31 cm from the tip. Margin: $(31 - 27)/2.5 = 1.6$ calibers. Good.

#### Finding the CP

- **The cardboard cutout:** the balance point of a cutout of the rocket's side profile is an old, rough, conservative stand-in for the CP (it lands ahead of the true CP).
- **The Barrowman equations:** a set of formulas published by James Barrowman in the 1960s that compute the CP from the nose shape, body and fin geometry. They're what most rocket software uses.
- **OpenRocket:** free, open-source software that draws your rocket, computes CG and CP, and simulates flights. Use it.

#### Fixing an Unstable Design

Move the CG forward (clay in the nose cone) or the CP backward (bigger fins, or fins mounted farther back). A useful side effect: as the motor burns, the tail gets lighter and the CG moves forward, so stability usually improves during the flight. Always check stability with the heaviest motor you plan to fly.

> **Try It Yourself (10 mins):** Our rocket's margin is 1.6 calibers. How far forward does the CG move if you add 5 g of clay at the nose tip (the 74 g rocket balances at 27 cm)? Use the weighted-average formula for the CG: $x_{CG} = \sum m_i x_i / \sum m_i$. What's the new margin?

### 34. Sizing the Parachute From Terminal Velocity

Under its parachute the rocket falls at terminal velocity (Section 10). Too fast and it breaks a fin; too slow and the wind carries it into the next county.

#### The Equation, Turned Around

At terminal velocity, drag balances weight. Solve for the canopy area that gives a chosen descent speed $v$:

$$
mg = \tfrac{1}{2}\rho\,C_d\,A\,v^2 \;\Rightarrow\; A = \frac{2mg}{\rho\,C_d\,v^2}
$$

Hobbyists commonly aim for roughly 3.5–4.5 m/s. A flat round plastic canopy has $C_d$ somewhere around 0.75–0.8 (shaped canopies do better). The descending mass is the rocket plus the empty motor case, 62 g.

```python
import numpy as np

m, g, rho = 0.062, 9.81, 1.225      # descent mass: rocket + empty motor case
cd_chute = 0.8                      # rough value for a flat round plastic canopy
apogee = 385.0                      # m, from the flight simulation

for v_target in (3.5, 4.0, 5.0):
    area = 2 * m * g / (rho * cd_chute * v_target**2)
    diam = np.sqrt(4 * area / np.pi)
    t_down = apogee / v_target
    print(f"descent {v_target:.1f} m/s -> canopy {100 * diam:4.1f} cm across, "
          f"{t_down:4.0f} s to land, drifts {3 * t_down:4.0f} m in a 3 m/s breeze")

# Landing energy: compare 4 m/s on a chute to falling with no recovery at all
v_none = np.sqrt(2 * m * g / (rho * 0.5 * np.pi * 0.0125**2))
print(f"no recovery: terminal ~{v_none:.0f} m/s, landing energy {0.5 * m * v_none**2:.0f} J "
      f"vs {0.5 * m * 4.0**2:.1f} J on the chute")
```

```text
descent 3.5 m/s -> canopy 35.9 cm across,  110 s to land, drifts  330 m in a 3 m/s breeze
descent 4.0 m/s -> canopy 31.4 cm across,   96 s to land, drifts  289 m in a 3 m/s breeze
descent 5.0 m/s -> canopy 25.1 cm across,   77 s to land, drifts  231 m in a 3 m/s breeze
no recovery: terminal ~64 m/s, landing energy 125 J vs 0.5 J on the chute
```

A 30 cm (12 inch) canopy, a very common kit size, gives about 4 m/s. Without recovery, the rocket would hit with about 250 times the energy, which is why the safety code requires a recovery system.

#### The Drift Problem

From 385 m, even a gentle 3 m/s breeze carries the rocket nearly 300 m sideways. On breezy days flyers switch to a **streamer** (a ribbon that falls faster, fine for a light rocket), a smaller motor, or a partly tied-off ("reefed") parachute. Descent rate and drift trade off directly.

> **Try It Yourself (8 mins):** (a) What canopy diameter would bring a 150 g rocket down at 4.0 m/s? (Scaling hint: $A \propto m$, so $D \propto \sqrt{m}$.) (b) How long does the rocket take to reach 95% of its terminal speed after the chute opens? Simulate it with `solve_ivp`, starting from rest. It's well under a second; why does that justify the "falls at terminal velocity" assumption?

### 35. Compare to a Real Measurement

A prediction nobody checks is just a story. If you fly the rocket, a small commercial **altimeter** (a barometric sensor in the payload bay) reports apogee directly. If you don't have a launch handy, your phone and a couple of drop tests check the same physics on the ground.

#### Option A: The Real Flight

Fly with an altimeter and compare. Don't expect a perfect match; common reasons for a gap:

- **Drag coefficient.** Our 0.5 was a guess; launch lugs, rough paint and fin shape all change it (Section 31 showed $\pm$ 0.2 in $C_d$ moves the apogee by about $\pm$ 20%).
- **Wind and weathercocking.** A rocket that tilts into the wind spends impulse going sideways.
- **Motor-to-motor variation.** Real motors vary from their published average curve.

Suppose (an invented example) your altimeter reports 330 m against our predicted 385 m. That's 14% low, inside the range drag uncertainty alone explains. Section 36 turns it into a better $C_d$.

#### Option B: The Phone Drop Test (Free Fall Without a Rocket)

An accelerometer doesn't measure gravity directly; it measures how much the phone is pushed by whatever holds it up. On a table it reads about $9.8\ \text{m/s}^2$ (the table pushing up). **In free fall it reads about zero**, like the astronauts in Section 14.

1. In phyphox, open the "Acceleration with g" experiment (it records the total acceleration magnitude).
2. Hold the phone 1.0 m above a **thick cushion or a pile of pillows**, start recording, and let it drop flat onto the cushion. Keep it low and soft.
3. Export the data as CSV.

![Accelerometer magnitude over two seconds: steady near 9.8 while held, dropping to near zero during a 0.45 s free fall, then a spike on landing](figures/fig_drop_test.svg)

*Figure 14. What a 1 m drop onto a cushion looks like. This trace is synthetic, generated for illustration; yours will be noisier and the landing spike will vary with the cushion.*

The free-fall time tells you the height (or, if you know the height, $g$): $h = \tfrac{1}{2}g t^2$. This script finds the free-fall stretch automatically. It reads a phyphox CSV (the first column is time, the last is the magnitude; check the header of your export, as column names vary by experiment and app version) and falls back to synthetic data if you don't have a file yet:

```python
import sys
import numpy as np

if len(sys.argv) > 1:                        # python drop.py Raw\ Data.csv
    data = np.genfromtxt(sys.argv[1], delimiter=",", skip_header=1)
    t, a = data[:, 0], data[:, -1]
else:                                        # synthetic 1.0 m drop, for trying the code
    rng = np.random.default_rng(7)
    t = np.arange(0, 2.0, 0.005)
    a = np.where((t > 0.60) & (t < 0.60 + 0.4515), 0.0, 9.81) + rng.normal(0, 0.25, t.size)

falling = a < 2.0                            # well below g means "in free fall"
idx = np.flatnonzero(falling)
t_fall = t[idx[-1]] - t[idx[0]]
print(f"free fall lasted {t_fall:.3f} s")
print(f"implied drop height h = g t^2 / 2 = {0.5 * 9.81 * t_fall**2:.2f} m")
```

```text
free fall lasted 0.445 s
implied drop height h = g t^2 / 2 = 0.97 m
```

#### Option C: Drop-Test the Parachute

Drop the actual parachute with a 62 g weight (a bag of coins) from a safe height, such as a stairwell landing with nobody below, and time the fall over a measured distance once it's open. Steady speed $v = d/t$ then gives the real $C_d = 2mg/(\rho A v^2)$ for *your* canopy, replacing the 0.8 guess in Section 34.

> **Try It Yourself (15 mins):** Do Option B with a real phone (onto a cushion, from no more than 1 m). Compare the measured free-fall time with $\sqrt{2h/g}$. Then do Option C with a coffee filter instead of a parachute: drop 1, 2 and 4 stacked filters and check whether terminal speed grows like $\sqrt{m}$.

## Part 6: Real-World Physics

Three last skills: turning measurements into numbers you trust, finding the mistake when an answer is wrong, and knowing where to go next.

### 36. Fitting Models to Data

A **fit** asks which parameter values make a model agree best with data, and how sure we are.

#### Two Workhorses

- **Root finding** (`scipy.optimize.brentq`): "what input makes my model produce this one measured number?" Perfect for tuning a single unknown, like the rocket's drag coefficient.
- **Least-squares fitting** (`scipy.optimize.curve_fit`): "what parameters minimize the squared differences between model and many data points?" It also returns a **covariance matrix**, whose diagonal gives the parameter uncertainties.

```python
import numpy as np
from scipy.optimize import brentq, curve_fit
from rocket_sim import fly

# 1. Back out the drag coefficient that reproduces a measured apogee
measured = 330.0                                   # m (an invented example reading)
cd_fit = brentq(lambda cd: fly(cd).y[0, -1] - measured, 0.2, 1.5)
print(f"Cd that reproduces {measured:.0f} m: {cd_fit:.2f}")

# 2. Fit g from pendulum data: T = 2*pi*sqrt(L/g)   (synthetic example data)
L = np.array([0.20, 0.40, 0.60, 0.80, 1.00])                 # m
T = np.array([0.903, 1.268, 1.556, 1.797, 2.003])             # s, timed over 10 swings
model = lambda L, g: 2 * np.pi * np.sqrt(L / g)
(g_fit,), cov = curve_fit(model, L, T, p0=[9.0])
print(f"g = {g_fit:.2f} +/- {np.sqrt(cov[0, 0]):.2f} m/s^2")
print("residuals (ms):", np.round(1000 * (T - model(L, g_fit)), 1))
```

```text
Cd that reproduces 330 m: 0.69
g = 9.80 +/- 0.02 m/s^2
residuals (ms): [ 5.4 -1.4  1.3  1.8 -4.1]
```

The fitted $C_d$ of 0.69 is an **effective** value that soaks up everything the model leaves out (wind, tilt, motor variation): fine for predicting your next flight, but not a wind-tunnel measurement.

#### Read the Residuals

**Residuals** (data minus model) should look like random scatter around zero. If they curve or trend, the model is missing physics: maybe the pendulum swings were too wide for the small-angle formula, or the string stretched. A fit always returns *a* number; residuals tell you whether to believe it.

> **Try It Yourself (10 mins):** Add a deliberate 3 cm error to every pendulum length (you measured to the wrong end of the bob) and refit. How much does $g$ move, and do the residuals reveal the mistake? Then fit $T^2$ against $L$ with a straight line (`np.polyfit`) and get $g$ from the slope.

### 37. My Answer Is Wrong, Now What? The Physics Troubleshooting Playbook

Everyone gets wrong answers. Pros find them fast by running the same checks, cheapest first.

```mermaid
flowchart TD
    A["Answer looks wrong"] --> B["Check 1: units balance?"]
    B -- "yes" --> C["Check 2: size matches a Fermi estimate?"]
    C -- "yes" --> D["Check 3: signs match one axis convention?"]
    D -- "yes" --> E["Check 4: limiting cases behave?"]
    E -- "yes" --> F["Check 5: second method agrees?"]
    F -- "yes" --> G["Probably right"]
    B -- "no" --> X["Fix that step, then restart the checks"]
    C -- "no" --> X
    D -- "no" --> X
    E -- "no" --> X
    F -- "no" --> X
```

*Figure 15. Run the cheap checks first. Most mistakes die at the first two boxes.*

#### The Checklist

| Check | How | Catches |
|---|---|---|
| **Units** | Carry units through every line; they must cancel to the right result | wrong formula, flipped fraction |
| **Size** | Compare with a Fermi estimate or a known anchor | factor-of-1000 slips (mm, km, g) |
| **Signs** | One axis convention; draw it on the diagram | gravity added instead of subtracted, drag pushing forward |
| **Limiting cases** | Set a parameter to 0 or infinity: does the result do the obvious thing? | algebra errors |
| **Second method** | Solve with energy *and* forces; or by hand *and* in code | everything else |
| **Conservation in code** | Track energy or momentum during a simulation | integrator and sign bugs |
| **Step size** | Halve `dt` (or tighten tolerances): does the answer change? | under-resolved simulations |

#### The Usual Suspects

- **Degrees vs radians** in `sin`, `cos`, and anything from NumPy.
- **Gauge vs absolute pressure**, and **Celsius vs kelvin** in gas laws and efficiencies.
- **Diameter vs radius** in areas: a factor of 4 in drag, which is a factor of 2 in terminal speed.
- **Mass vs weight**: kilograms are not newtons.
- **Off-by-one in arrays and time steps**: a simulation that ends one step early or reads `v[i+1]` where it meant `v[i]`.
- **Small-angle and constant-acceleration formulas** used outside their range.
- **Uncommented units in code**: comment every variable with its unit.

#### Limiting Cases, a Worked Example

Check the rolling-race formula from Section 13, $v = \sqrt{2gh/(1 + I/mR^2)}$. Set $I = 0$ (no rotation): you get $\sqrt{2gh}$, the sliding block. Make $I$ huge: $v \to 0$, a flywheel that barely moves. Make $h = 0$: $v = 0$. Every limit behaves, so the formula is probably right. If one had failed, you'd know which term to doubt.

> **Try It Yourself (10 mins):** A classmate claims the range of a projectile launched from height $H$ is $R = v_0^2\sin 2\theta/g + H$. Use units and limiting cases to show it's wrong without deriving the right answer.

### 38. Where Physics Goes Next

You now have the core of a first-year physics course and, more importantly, the habits: sketch, simplify, solve with symbols, check units, estimate, simulate, compare with data. Here's the map from here.

```mermaid
flowchart LR
    P["This guide"] --> C["Calculus guide: derivatives and integrals properly"]
    P --> D["Differential Equations guide: oscillators, circuits, orbits"]
    P --> Q["Quantum Mechanics guide: photons and atoms in depth"]
    P --> S["Sensing Devices guide: lasers, sonar, real hardware"]
    C --> D
    D --> Q
```

*Figure 16. Where to go next in the Pro Enough series.*

- **More math:** *The "Pro Enough" Guide to Calculus* and *The "Pro Enough" Guide to Differential Equations* turn the "slopes and areas" of this guide into tools. Nearly every section here (oscillators, RC circuits, drag, orbits) is a differential equation in disguise.
- **Quantum:** *The "Pro Enough" Guide to Quantum Mechanics* picks up exactly where Section 27 stops.
- **Hardware:** *The "Pro Enough" Guide to Building Lasers, Sonar & Sensing Devices* turns waves, optics and circuits into things that measure the world.
- **Beyond first year:** Lagrangian mechanics, Maxwell's equations in full, statistical mechanics, general relativity; or the engineering branches (mechanical, electrical, aerospace, materials), which are applied physics with a budget.

The best next step is a project. Fly the rocket, build a pendulum clock, measure something. Physics sticks when it predicts something you then go and see.

> **Try It Yourself (open-ended):** Pick one everyday system (a bicycle, a kettle, a phone battery), Fermi-estimate one number about it, model it in Python, and measure it. Write one paragraph on why the model and the measurement disagree.

## Appendix A: The "Pro Enough" Physics Cheat Sheet

### Constants and Handy Values

| Quantity | Value | Note |
|---|---|---|
| speed of light $c$ | 299 792 458 m/s | exact |
| Planck constant $h$ | 6.626 070 15 × 10⁻³⁴ J·s | exact; $hc \approx 1240$ eV·nm |
| elementary charge $e$ | 1.602 176 634 × 10⁻¹⁹ C | exact; also 1 eV in joules |
| Boltzmann constant $k_B$ | 1.380 649 × 10⁻²³ J/K | exact |
| Avogadro constant $N_A$ | 6.022 140 76 × 10²³ /mol | exact; $R = N_A k_B \approx 8.314$ J/(mol·K) |
| gravitational constant $G$ | about 6.674 × 10⁻¹¹ N·m²/kg² | measured |
| Coulomb constant $k$ | about 8.99 × 10⁹ N·m²/C² | $1/4\pi\varepsilon_0$ |
| standard gravity $g$ | 9.80665 m/s² | use 9.81 |
| Earth: $GM_E$, $R_E$ | 3.986 × 10¹⁴ m³/s², 6371 km | |
| air density (sea level) | about 1.2 kg/m³ | |
| water: density, specific heat | 1000 kg/m³, 4186 J/(kg·K) | |
| speed of sound in air, 20°C | about 343 m/s | |
| 1 atm | 101.325 kPa | |

### Motion and Forces

| Job | Formula | Note |
|---|---|---|
| constant acceleration | $v = v_0 + at$, $x = x_0 + v_0t + \tfrac{1}{2}at^2$, $v^2 = v_0^2 + 2a\Delta x$ | §7 |
| projectile range | $R = v_0^2\sin 2\theta/g$ | level ground, no air |
| Newton's second law | $\vb{F}_{\text{net}} = m\vb{a}$ | sum of real forces |
| friction | $f_s \le \mu_s N$, $f_k = \mu_k N$ | |
| drag, terminal speed | $F_D = \tfrac{1}{2}\rho C_d A v^2$, $v_t = \sqrt{2mg/\rho C_d A}$ | §10, §34 |
| work, power | $W = Fd\cos\theta$, $P = W/t = Fv$ | |
| energies | $\tfrac{1}{2}mv^2$, $mgh$, $\tfrac{1}{2}kx^2$, $\tfrac{1}{2}I\omega^2$ | |
| momentum, impulse | $p = mv$, $J = F\Delta t = \Delta p = \int F\,dt$ | |
| torque, rotation | $\tau = rF\sin\phi = I\alpha$, $L = I\omega$, $v = r\omega$ | |
| gravity, orbits | $F = GMm/r^2$, $v = \sqrt{GM/r}$, $T = 2\pi\sqrt{r^3/GM}$ | |

### Oscillations, Waves, Fluids, Heat

| Job | Formula | Note |
|---|---|---|
| spring, pendulum | $T = 2\pi\sqrt{m/k}$, $T = 2\pi\sqrt{L/g}$ | small swings |
| waves | $v = f\lambda$, string $v = \sqrt{F_T/\mu}$, $f_n = nv/2L$ | |
| Doppler (sound) | $f' = f(v + v_o)/(v - v_s)$ | + when approaching |
| decibels | $L = 10\log_{10}(I/I_0)$ | |
| pressure, buoyancy | $P = P_0 + \rho gh$, $F_B = \rho_{\text{fluid}} V g$ | |
| continuity, Bernoulli | $A_1v_1 = A_2v_2$, $P + \tfrac{1}{2}\rho v^2 + \rho gh = $ const | read §18 caveats |
| heat | $Q = mc\Delta T$, $Q = mL$ | |
| ideal gas | $PV = nRT = Nk_BT$ | absolute $P$, kelvin |
| thermodynamics | $\Delta U = Q - W$, $\Delta S = Q/T$, $\eta \le 1 - T_c/T_h$ | |

### Electricity, Light, Modern Physics

| Job | Formula | Note |
|---|---|---|
| Coulomb, field, potential | $F = kq_1q_2/r^2$, $F = qE$, $\Delta U = q\Delta V$ | |
| capacitor | $Q = CV$, $U = \tfrac{1}{2}CV^2$, $C = \varepsilon_0 A/d$ | |
| Ohm, power | $V = IR$, $P = IV = I^2R$ | |
| series, parallel | $R = R_1 + R_2$; $1/R = 1/R_1 + 1/R_2$ | |
| RC circuit | $\tau = RC$, $V = V_0(1 - e^{-t/RC})$ | |
| magnetic force, induction | $F = qvB\sin\theta$, $\mathcal{E} = -N\Delta\Phi/\Delta t$ | |
| transformer | $V_2/V_1 = N_2/N_1$ | |
| Snell, thin lens | $n_1\sin\theta_1 = n_2\sin\theta_2$, $1/f = 1/d_o + 1/d_i$ | |
| interference, resolution | $d\sin\theta = m\lambda$, $\theta_{\min} \approx 1.22\lambda/D$ | |
| relativity | $\gamma = 1/\sqrt{1 - v^2/c^2}$, $E = mc^2$ | |
| photons, hydrogen, decay | $E = hf$, $E_n = -13.6\ \text{eV}/n^2$, $N = N_0(1/2)^{t/t_{1/2}}$ | |

### Greek Letters Used in This Guide

| Letter | Name | Usually means |
|---|---|---|
| $\alpha$ | alpha | angular acceleration |
| $\gamma$ | gamma | Lorentz factor |
| $\Delta$ | delta (capital) | "change in" |
| $\varepsilon_0$ | epsilon nought | permittivity of free space |
| $\zeta$ | zeta | damping ratio |
| $\eta$ | eta | efficiency |
| $\theta$, $\phi$ | theta, phi | angles |
| $\lambda$ | lambda | wavelength |
| $\mu$ | mu | friction coefficient; mass per length; micro- |
| $\pi$ | pi | 3.14159... |
| $\rho$ | rho | density |
| $\tau$ | tau | torque; time constant |
| $\Phi$ | phi (capital) | magnetic flux |
| $\omega$ | omega | angular velocity or frequency |
| $\Omega$ | omega (capital) | ohm; number of microstates |

## Appendix B: The "Pro Enough" Glossary

### A
- **Absolute pressure:** pressure measured from vacuum; gauge pressure plus atmospheric.
- **AC (alternating current):** current that reverses direction periodically; what transformers need.
- **Acceleration:** rate of change of velocity, m/s².
- **Altimeter:** a sensor that reports altitude, in model rockets usually from air pressure.
- **Ampere (A):** SI unit of current, one coulomb per second.
- **Amplitude:** the maximum displacement of an oscillation or wave.
- **Angular momentum ($L$):** $I\omega$; conserved when no outside torque acts.
- **Antinode:** point of maximum motion in a standing wave.
- **Apogee:** the highest point of a flight or orbit.
- **Archimedes' principle:** buoyant force equals the weight of displaced fluid.
- **Avogadro constant ($N_A$):** number of particles in one mole.

### B
- **Barrowman equations:** 1960s formulas for a rocket's center of pressure.
- **Beats:** slow throbbing heard when two close frequencies combine.
- **Bernoulli's equation:** energy conservation along a streamline of ideal flow.
- **Boltzmann constant ($k_B$):** links temperature to molecular energy; exact since 2019.
- **brentq:** SciPy's reliable root finder for a bracketed root.
- **Buoyancy:** upward force from a fluid on an immersed object.

### C
- **Caliber:** one body diameter; the unit of rocket stability margin.
- **Capacitor:** two separated conductors that store charge and energy.
- **Carnot limit:** the maximum efficiency of a heat engine, $1 - T_c/T_h$.
- **Center of gravity (CG):** the balance point where weight effectively acts.
- **Center of pressure (CP):** where aerodynamic side forces effectively act.
- **Centripetal force:** the net inward force needed for circular motion, $mv^2/r$.
- **Certified motor:** a commercial rocket motor tested and approved by a recognized certification body.
- **Charge:** property that causes electric force; measured in coulombs (C).
- **CODATA:** the committee that publishes recommended values of physical constants.
- **Conduction, convection:** heat transfer through a material, and by moving fluid.
- **Conservation law:** a quantity (energy, momentum, charge) whose total never changes in an isolated system.
- **Continuity equation:** $A_1v_1 = A_2v_2$ for incompressible flow.
- **COP (coefficient of performance):** heat moved per unit of work for a heat pump or refrigerator.
- **Coulomb (C), volt (V), farad (F), hertz (Hz):** SI units of charge, potential, capacitance and frequency.
- **Coulomb's law:** force between charges, $kq_1q_2/r^2$.
- **Covariance matrix:** fit output whose diagonal gives parameter variances.
- **Critical angle:** angle beyond which total internal reflection occurs.
- **Cross product:** vector product perpendicular to both inputs, size $AB\sin\theta$.
- **CSV (comma-separated values):** plain-text table format used for sensor exports.
- **curve_fit:** SciPy's least-squares fitting function.

### D
- **Damping, damping ratio ($\zeta$):** energy loss in an oscillator, and its dimensionless measure.
- **de Broglie wavelength:** wavelength of a particle, $h/p$.
- **Decibel (dB):** logarithmic unit of sound level.
- **Delay (motor):** seconds between burnout and ejection charge.
- **Derivative:** rate of change; the slope of a graph.
- **Desmos:** free browser graphing calculator.
- **Diffraction, diffraction grating:** spreading of waves past edges, and a many-slit device that exploits it.
- **Dimensional analysis:** checking or deriving formulas from units.
- **Dispersion:** index of refraction varying with wavelength.
- **Doppler effect:** frequency shift from relative motion.
- **Dot product:** scalar product $AB\cos\theta$.
- **Drag, drag coefficient ($C_d$):** air resistance, and the shape factor in its formula.

### E
- **Efficiency ($\eta$):** useful output energy divided by input.
- **Ejection charge:** small charge in a model motor that deploys the recovery system.
- **Elastic collision:** collision conserving kinetic energy.
- **Electric field ($E$):** force per unit charge, N/C or V/m.
- **Electron, proton, neutron:** the particles of atoms; charges $-e$, $+e$ and 0.
- **Electron-volt (eV):** energy gained by an electron through 1 V.
- **Entropy ($S$):** measure of the number of microscopic arrangements; never decreases in isolation.
- **Escape speed:** launch speed needed to leave a body's gravity for good.
- **Euler's method:** simplest step-by-step numerical integration.
- **Event (solve_ivp):** a function that stops or flags a simulation when it crosses zero.

### F
- **Faraday's law:** a changing magnetic flux induces a voltage.
- **Fermi estimate:** order-of-magnitude reasoning from rough guesses.
- **Fission, fusion:** splitting heavy nuclei; joining light ones.
- **Flutter (aeroelastic):** self-feeding vibration from airflow and structure.
- **Focal length ($f$):** distance where a lens brings parallel rays to a point.
- **Free-body diagram (FBD):** sketch of one object and every force on it.
- **Frequency ($f$):** cycles per second, hertz (Hz).
- **Friction:** contact force resisting sliding.

### G
- **Gauge pressure:** pressure above atmospheric.
- **Generator, electric motor, commutator:** machines converting motion to electricity and back; the switch that flips a motor's current each half turn.
- **GeoGebra:** free graphing and geometry software.
- **Geostationary orbit:** orbit with a one-sidereal-day period, fixed over one spot.
- **GPS (Global Positioning System):** satellite navigation that corrects for relativity.
- **Gravitational constant ($G$):** constant in Newton's law of gravitation.

### H
- **Half-life:** time for half of a radioactive sample to decay.
- **Heat ($Q$):** energy transferred because of a temperature difference.
- **Heat engine, heat pump:** device turning heat into work; device using work to move heat.
- **Hooke's law:** spring force $F = -kx$.
- **Hydraulics, Pascal's principle:** using a confined fluid, in which pressure spreads evenly, to multiply force.

### I
- **Ideal gas law:** $PV = nRT$.
- **IEC 60825-1:** international standard defining laser classes.
- **Impulse ($J$):** force times time; change in momentum; area under a thrust curve.
- **Index of refraction ($n$):** $c$ divided by light's speed in a material.
- **Induction:** creating voltage with a changing magnetic flux.
- **Inelastic collision:** collision that loses kinetic energy.
- **Inertia:** resistance to change in motion.
- **Integral:** accumulated total; the area under a graph.
- **Interference:** adding of overlapping waves, constructive or destructive.
- **Inverse-square law:** strength falling as $1/r^2$ with distance.
- **ISS (International Space Station):** crewed station in low Earth orbit.

### J–K
- **Joule (J):** SI unit of energy, one newton-metre.
- **Jupyter:** notebook environment for running code with notes and plots.
- **Kelvin (K):** SI temperature unit, zero at absolute zero.
- **Kepler's laws:** three laws of planetary orbits.
- **Kilowatt-hour (kWh):** energy unit, $3.6 \times 10^6$ J.
- **Kinematics:** description of motion without causes.
- **Kinetic energy:** energy of motion, $\tfrac{1}{2}mv^2$.
- **Kirchhoff's laws:** current into a node equals current out; voltages around a loop sum to zero.

### L
- **Latent heat:** energy to change phase without changing temperature.
- **Launch rod / rail:** guide that keeps a rocket straight until its fins work.
- **Least squares:** fitting by minimizing squared residuals.
- **LED (light-emitting diode):** semiconductor light source with a fixed forward voltage drop.
- **Lenz's law:** induced current opposes the change causing it.
- **Limiting case:** an extreme parameter value used to test a formula.
- **Lorentz factor ($\gamma$):** relativity's stretch factor.

### M
- **Magnetic field ($B$):** field that pushes on moving charges, in teslas.
- **Magnetic flux ($\Phi$):** field times area through a loop.
- **Mass, weight:** amount of matter (kg); gravitational force on it (N).
- **matplotlib:** Python plotting library.
- **Moment of inertia ($I$):** rotational counterpart of mass.
- **Momentum ($p$):** mass times velocity.
- **Monte Carlo:** estimating results by random sampling.
- **Multimeter:** handheld meter for voltage, current and resistance.
- **Muon:** short-lived heavy cousin of the electron.

### N
- **NAR (National Association of Rocketry):** US hobby rocketry organization that publishes safety codes.
- **Newton (N):** SI unit of force, kg·m/s².
- **Newton's laws:** inertia; $F = ma$; equal and opposite pairs.
- **Nodal analysis:** solving circuits by KCL at each node.
- **Node:** point of zero motion in a standing wave; junction in a circuit.
- **Normal force:** contact force perpendicular to a surface.
- **Nucleus, strong nuclear force:** the dense core of an atom, and the force that holds it together.
- **NumPy:** Python array library.

### O–P
- **Ohm (Ω), Ohm's law:** unit of resistance; $V = IR$.
- **OpenRocket:** free rocket design and flight simulation software.
- **Orbit:** continuous free fall around a body.
- **Pascal (Pa):** SI unit of pressure, N/m².
- **Period ($T$):** time for one cycle.
- **Photoelectric effect:** light ejecting electrons, one photon at a time.
- **Photon:** a quantum of light, energy $hf$.
- **phyphox:** free phone app for recording sensor data, from RWTH Aachen University.
- **Planck constant ($h$):** quantum of action; exact since 2019.
- **Polarization:** direction of light's electric-field oscillation.
- **Potential (electric), voltage:** energy per charge, volts.
- **Potential energy:** stored energy of position or configuration.
- **Power:** rate of energy transfer, watts.
- **Pressure:** force per area.
- **Projectile:** object moving under gravity alone after launch.
- **Python:** the programming language used in this guide.

### R
- **Radian:** angle unit; $2\pi$ rad is a full turn.
- **Radiation (thermal):** heat transfer by infrared light.
- **RC circuit, time constant ($\tau$):** resistor-capacitor circuit; $RC$, the time to reach 63%.
- **Reefing:** shrinking a parachute's opening to fall faster.
- **Refraction:** bending of light at a boundary.
- **Residual:** data minus model.
- **Resistance:** opposition to current, ohms.
- **Resonance:** large response when driven near the natural frequency.

### S
- **Safety code:** a hobby organization's written rules for safe flying.
- **Scalar, vector:** quantity with size only; with size and direction.
- **SciPy:** Python library for scientific computing.
- **Semi-implicit (symplectic) Euler:** Euler variant using new velocity for position; conserves energy well.
- **SI (International System of Units):** the metric system's official form.
- **Sidereal day:** one rotation relative to the stars, about 23.93 h.
- **Significant figures:** digits that carry real information.
- **Simple harmonic motion (SHM):** sinusoidal oscillation from a restoring force proportional to displacement.
- **Snell's law:** $n_1\sin\theta_1 = n_2\sin\theta_2$.
- **solve_ivp:** SciPy's adaptive ordinary differential equation solver.
- **Specific heat ($c$):** energy per kg per kelvin.
- **Spectrometer:** instrument that splits light by wavelength, often with a grating or prism.
- **SPICE:** family of circuit-simulation programs.
- **Stability margin:** CP minus CG distance, in calibers.
- **Standing wave:** fixed pattern of nodes and antinodes.
- **Stefan-Boltzmann law:** radiated power grows as $T^4$.
- **Stokes drag:** drag proportional to speed, for small, slow objects.
- **Streamer:** ribbon recovery device that falls faster than a parachute.
- **SymPy:** Python library for symbolic math.

### T
- **Temperature:** measure of average molecular kinetic energy.
- **Terminal velocity:** speed where drag balances weight.
- **Tesla (T):** SI unit of magnetic field.
- **Thermodynamics, laws of:** rules for heat, work and entropy.
- **Thin-lens equation:** $1/f = 1/d_o + 1/d_i$.
- **Thrust, thrust curve:** a motor's push; its graph against time.
- **Thrust-to-weight ratio:** thrust divided by liftoff weight.
- **Time dilation, length contraction:** moving clocks run slow; moving objects shorten.
- **Torque ($\tau$):** twisting effect of a force, N·m.
- **Total internal reflection:** complete reflection beyond the critical angle.
- **Transformer:** coils that change AC voltage by turns ratio.
- **Trapezoid rule:** approximating an area with straight-line segments (`np.trapezoid`).
- **Tripoli Rocketry Association:** US organization for high-power rocketry.

### U–Z
- **Uncertainty:** honest range around a measured value.
- **uv:** fast Python package and project tool.
- **Velocity:** rate of change of position, with direction.
- **Watt (W):** SI unit of power, J/s.
- **Wavelength ($\lambda$):** distance between wave crests.
- **Weathercocking:** an overstable rocket turning into the wind.
- **Weightlessness:** the sensation of free fall; gravity is still acting.
- **Wolfram Alpha:** online computational knowledge engine.
- **Work:** energy transferred by a force over a distance.

## Appendix C: Where to Learn More

### Books
- **Halliday, Resnick & Walker, *Fundamentals of Physics* (Wiley):** the classic first-year textbook, with endless problems.
- **OpenStax, *University Physics* (free online):** a complete, free three-volume calculus-based course.
- **Kleppner & Kolenkow, *An Introduction to Mechanics* (Cambridge):** the next step up in mechanics, rigorous and beloved.
- ***The Feynman Lectures on Physics* (free at feynmanlectures.caltech.edu):** deep intuition from a great teacher.
- **Chabay & Sherwood, *Matter & Interactions* (Wiley):** an intro course built around computational modeling, like Section 15.
- **Schroeder, *An Introduction to Thermal Physics*:** the clearest route to entropy and statistical mechanics.
- **Griffiths, *Introduction to Electrodynamics*:** the standard next book after Part 4.
- **Sanjoy Mahajan, *Street-Fighting Mathematics* (MIT Press, free online):** estimation and dimensional analysis as an art.
- **Randall Munroe, *What If?*:** absurd questions, careful Fermi estimates, very funny.

### Official References and Tools
- **NIST CODATA constants (physics.nist.gov/constants):** the official values.
- **BIPM SI Brochure:** the definitive description of the SI.
- **SciPy, NumPy and matplotlib documentation:** the APIs used throughout.
- **OpenRocket:** free rocket design and simulation.
- **ThrustCurve.org:** community collection of published motor data.
- **NAR (nar.org) and Tripoli (tripoli.org):** safety codes, clubs and certified motor lists in the US.
- **phyphox (phyphox.org):** free phone sensor lab.
- **Desmos, GeoGebra, Wolfram Alpha:** quick graphing and checking.

### Sites and Simulations
- **PhET Interactive Simulations (University of Colorado Boulder):** free physics simulations you can play with.
- **HyperPhysics (Georgia State University):** a concept map of all of introductory physics.
- **MIT OpenCourseWare 8.01, 8.02, 8.03:** full lecture courses in mechanics, E&M and waves.

### YouTube
- **Veritasium:** experiments and misconceptions, beautifully made.
- **MinutePhysics:** short, clear explanations.
- **Sixty Symbols:** physicists at the University of Nottingham talking about their field.
- **PBS Space Time:** relativity, cosmology and quantum, in depth.
- **Steve Mould:** surprising everyday physics, carefully explained.
- **3Blue1Brown:** the math underneath, visualized.

### Communities and Practice
- **Physics Stack Exchange:** high-quality Q&A; search before asking.
- **r/AskPhysics and r/rocketry:** friendly places for questions.
- **Your local NAR or Tripoli club:** the best way to fly your first rocket safely.
- **Physics olympiad past problems:** hard, beautiful practice.

## Appendix D: Answers to the Try It Yourself Problems

§1, §28 and §38 are open-ended.

- **§2:** for a 0.75 m desk, $t = \sqrt{2(0.75)/9.81} = 0.39$ s.
- **§3:** (a) $3.6 \times 10^6$ J; (b) 32.2 ft/s²; (c) 2.4 kWh.
- **§4:** timing 10 swings spreads the same reaction-time error over 10 periods.
- **§5:** (a) $v \propto \sqrt{g\lambda}$; (b) car ~$7 \times 10^5$ J (1,500 kg at 30 m/s), baseball ~100 J (0.145 kg at 40 m/s): several thousand baseballs.
- **§6:** 72.8 m/s at 15.9° east of north; to track north, point 16.6° west of north (ground speed 67.1 m/s).
- **§7:** (a) 0.64 s; (b) 6.3 m/s; (c) 1.33 s.
- **§8:** $R = 38.3$ m, $t = 2.34$ s, $H = 6.7$ m.
- **§9:** 3,600 N; partner: the tires push the road backward (the road pushes the car forward).
- **§10:** $\mu_s$ depends on your case and book; ping-pong ball $v_t \approx 8.3$ m/s.
- **§11:** (a) $49 - 36 = 13$ J; (b) 360 kJ = 0.1 kWh.
- **§12:** puck: 4.8 N·s, 240 N. Dart: 1.6 m/s; 20% of the KE survives.
- **§13:** you spin faster as $I$ drops; door torque $25 \times 0.80 \times \sin 60° = 17.3$ N·m.
- **§14:** $T \approx 27.4$ days; $g$ at the ISS is about 88% of surface $g$.
- **§15:** (a) plain Euler's drift falls only from about 67% to 58%: it needs tiny steps, while semi-implicit Euler is fine at the original step; (b) about 42°, range about 64.7 m.
- **§16:** $T^2 \propto m$ if the spring is linear; $L = g/4\pi^2 = 0.248$ m.
- **§17:** (a) 0.78 m; (b) a 4 Hz beat; (c) the plot shows an envelope repeating every 0.25 s.
- **§18:** (a) about 150 kPa; (b) $\sqrt{2(9.81)(2.0)} = 6.3$ m/s; (c) the strip rises as the airflow follows and turns along its curve; "fast air is low pressure" alone is not the full story.
- **§19:** (a) 16.7 kJ + 4.2 kJ = 20.9 kJ; (b) about $2.5 \times 10^{22}$ molecules.
- **§20:** (a) 61%; (b) COP 14.7 at 0°C, 8.4 at -15°C: a bigger temperature lift costs more work per joule moved.
- **§21:** (a) $6.24 \times 10^{18}$; (b) 0.072 J; (c) 2,000 eV = $3.2 \times 10^{-16}$ J.
- **§22:** (a) 333 Ω, 500 Ω, 667 Ω, 1 kΩ, 1.5 kΩ, 2 kΩ, 3 kΩ; (b) $V_B = 0$ V and $V_A = 4.91$ V; (c) $t = RC\ln 10 = 2.4$ s.
- **§23:** (a) 20:1; (b) faster motion gives a bigger voltage: Faraday's law depends on the *rate* of flux change.
- **§24:** (a) beyond 48.8° from vertical; (b) $d_i = -40$ cm, $m = +5$: a negative image distance means a virtual, upright image on the same side as the object.
- **§25:** (a) 18.6° and 39.7°; a third order just exists, at about 73° ($\sin\theta = 0.96$); (b) about $2.2 \times 10^{-4}$ rad; headlights merge beyond roughly 7 km.
- **§26:** (a) $\gamma = 1.25$; 8 years for the crew; (b) $9.0 \times 10^{13}$ J, about 21,000 tonnes of TNT.
- **§27:** (a) 122 nm, ultraviolet; (b) three half-lives, about 17,000 years; (c) about 1,130 nm (near infrared).
- **§29:** (a) 9.67 N·s by hand, matching the code; (b) depends on the motor you pick.
- **§30:** $v_{\text{bo}} \approx 53$ m/s, apogee roughly 190 m, far less than half: gravity's loss during the burn is the same, and coast height goes as $v^2$.
- **§31:** (a) apogee drops to about 315 m; rod exit about 15.2 m/s, right at the guideline; (b) peak acceleration comes at the ignition spike, about 0.2 s.
- **§32:** drag loss 0 J; apogee energy rises to about 562 J (924 m). With the drag sign flipped the balance no longer closes.
- **§33:** new CG $= 74(27)/79 = 25.3$ cm; margin $(31 - 25.3)/2.5 = 2.3$ calibers.
- **§34:** (a) about 49 cm; (b) about 0.75 s, tiny compared with a 96 s descent.
- **§35:** free fall from 1.0 m lasts about 0.45 s; terminal speed of stacked filters roughly doubles from 1 to 4 filters.
- **§36:** $g$ jumps to about 10.3 and the residuals trend from negative to positive, revealing the error; the $T^2$ line gives $g \approx 9.85$.
- **§37:** set $v_0 = 0$: the ball just drops and lands at $R = 0$, but the formula gives $R = H$. Wrong.
