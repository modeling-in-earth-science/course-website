```{=html}
<div class="schedule-head"><div>Week</div><div>Monday</div><div>Wednesday</div><div>Reading</div><div></div></div>
```

```{=html}
<div class="unit-label">Unit 1 · What a model is · Weeks 1–2</div>
```

::: {.week-row #week-1 data-start="2027-01-11"}
```{=html}
<div class="wk"><b>Week 1</b>Jan 11–13<div></div></div>
```
::: {.day}
[Mon]{.day-name}

Syllabus and setup (course repo and personal repo), then: what is a model? Reservoirs, fluxes, steps in model building
:::
::: {.day}
[Wed]{.day-name}

Newton's cooling as a model: from a sentence to dT/dt = −k(T − T_env). Live demo: step it forward in a loop
:::
::: {.reading}
S&K Ch 1, pp. 1–11 (skip pp. 14–20). V Ch 2 (Eq. 2.4)
:::
```{=html}
<div class="links"><span class="btn-course soon">Week 1 materials · soon</span></div>
```
:::

::: {.week-row #week-2 data-start="2027-01-18"}
```{=html}
<div class="wk"><b>Week 2</b>Jan 18–20<div></div></div>
```
::: {.day}
[Mon]{.day-name}

Radioactive decay: Δt → 0 and where e comes from
:::
::: {.day}
[Wed]{.day-name}

Analytical solutions for both ODEs: separation of variables. Live demo: exact vs. stepped curve
:::
::: {.reading}
V Ch 2 (Eqs. 2.5–2.9). NB Ch 2. Watch: 3Blue1Brown on e and on differential equations
:::
```{=html}
<div class="links"></div>
```
:::

```{=html}
<div class="unit-label">Unit 2 · Solving ODEs numerically · Weeks 3–7</div>
```

::: {.week-row #week-3 data-start="2027-01-25"}
```{=html}
<div class="wk"><b>Week 3</b>Jan 25–27<div></div></div>
```
::: {.day}
[Mon]{.day-name}

Explicit (forward) Euler. Live demo: the Δt = 15 blow-up
:::
::: {.day}
[Wed]{.day-name}

Stability, and implicit Euler as the fix
:::
::: {.reading}
V 3.1.1–3.1.3
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-4 data-start="2027-02-01"}
```{=html}
<div class="wk"><b>Week 4</b>Feb 1–3<div><span class="tag tag-lab">lab</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Accuracy, error, and Runge-Kutta (RK2, RK4)
:::
::: {.day}
[Wed]{.day-name}

First full lab: Euler vs. RK on decay, then RK4 on the Lorenz equations
:::
::: {.reading}
V 3.1.4. NB Ch 3, §3.1. B&K 3.1–3.3 (pp. 41–50)
:::
```{=html}
<div class="links"><a class="btn-course" href="notebooks/lab04_runge_kutta_lorenz.html">Lab 4 notebook</a></div>
```
:::

::: {.week-row #week-5 data-start="2027-02-08"}
```{=html}
<div class="wk"><b>Week 5</b>Feb 8–10<div><span class="tag tag-lab">lab</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Nonlinear ODEs: soil drainage and bisection
:::
::: {.day}
[Wed]{.day-name}

Lab: the implicit nonlinear solver
:::
::: {.reading}
V 3.2. NB Ch 3, §3.2 and exercises
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-6 data-start="2027-02-15"}
```{=html}
<div class="wk"><b>Week 6</b>Feb 15–17<div><span class="tag tag-lab">lab</span><span class="tag tag-project">project</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Box models I: one reservoir, steady state, residence time
:::
::: {.day}
[Wed]{.day-name}

Lab: a zero-dimensional energy-balance climate model. ODE project assigned
:::
::: {.reading}
S&K Ch 3
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-7 data-start="2027-02-22"}
```{=html}
<div class="wk"><b>Week 7</b>Feb 22–24<div><span class="tag tag-lab">lab</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Box models II: coupled reservoirs (systems of ODEs)
:::
::: {.day}
[Wed]{.day-name}

Lab: a coupled two-box model (carbon cycle, or soil water feeding runoff)
:::
::: {.reading}
S&K Ch 3
:::
```{=html}
<div class="links"></div>
```
:::

```{=html}
<div class="unit-label">Unit 3 · Space and diffusion · Weeks 8–12</div>
```

::: {.week-row #week-8 data-start="2027-03-01"}
```{=html}
<div class="wk"><b>Week 8</b>Mar 1–3<div><span class="tag tag-lab">lab</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Derivatives in space: finite differences and Taylor series
:::
::: {.day}
[Wed]{.day-name}

Lab: checking order of accuracy
:::
::: {.reading}
V Ch 4. NB Ch 4. B&K 4.1 optional. Watch: 3Blue1Brown, Taylor series
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-9 data-start="2027-03-08"}
```{=html}
<div class="wk"><b>Week 9</b>Mar 8–10<div></div></div>
```
::: {.day}
[Mon]{.day-name}

From ODEs to PDEs: the heat equation and hillslope diffusion are the same equation
:::
::: {.day}
[Wed]{.day-name}

FTCS in 1D: a cooling rod and a degrading fault scarp
:::
::: {.reading}
V 6.1–6.2. S&K Ch 4. Watch: 3Blue1Brown, PDEs
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-10 data-start="2027-03-15"}
```{=html}
<div class="wk"><b>Week 10</b>Mar 15–17<div><span class="tag tag-lab">lab</span><span class="tag tag-project">project</span></div></div>
```
::: {.day}
[Mon]{.day-name}

ODE project lightning talks
:::
::: {.day}
[Wed]{.day-name}

Lab: Dirichlet boundaries and stability
:::
::: {.reading}
V 6.3.1–6.3.2. NB Ch 6
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-11 data-start="2027-03-22"}
```{=html}
<div class="wk"><b>Week 11</b>Mar 22–24<div><span class="tag tag-lab">lab</span><span class="tag tag-project">project</span><span class="tag tag-stretch">stretch</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Lab: Neumann (no-flux) boundaries. PDE project assigned
:::
::: {.day}
[Wed]{.day-name}

Implicit diffusion and Crank-Nicolson
:::
::: {.reading}
V 6.3.3. NB Ch 6 exercises. B&K 4.3–4.4
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-12 data-start="2027-03-29"}
```{=html}
<div class="wk"><b>Week 12</b>Mar 29–31<div><span class="tag tag-stretch">stretch</span></div></div>
```
::: {.day}
[Mon]{.day-name}

2D diffusion: hillslopes on a grid, the grid Landlab uses
:::
::: {.day}
[Wed]{.day-name}

Advection: why FTCS fails. A knickpoint migrating upstream, a tracer carried by wind
:::
::: {.reading}
B&K 4.7. V 7.1–7.3
:::
```{=html}
<div class="links"></div>
```
:::

```{=html}
<div class="unit-label">Unit 4 · Transport, Landlab and projects · Weeks 13–15</div>
```

::: {.week-row #week-13 data-start="2027-04-05"}
```{=html}
<div class="wk"><b>Week 13</b>Apr 5–7<div><span class="tag tag-lab">lab</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Lab: upwind scheme, Courant number, numerical diffusion
:::
::: {.day}
[Wed]{.day-name}

Advection-diffusion and the Péclet number. The Exner equation
:::
::: {.reading}
NB Ch 7. V Ch 8. B&K 4.8.3 optional
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-14 data-start="2027-04-12"}
```{=html}
<div class="wk"><b>Week 14</b>Apr 12–14<div><span class="tag tag-lab">lab</span><span class="tag tag-stretch">stretch</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Lab: contaminant transport in an aquifer
:::
::: {.day}
[Wed]{.day-name}

Landlab session: grids, components, and a diffusion plus stream-power landscape
:::
::: {.reading}
NB Ch 8. Landlab tutorials. Hobley et al. (2017)
:::
```{=html}
<div class="links"></div>
```
:::

::: {.week-row #week-15 data-start="2027-04-19"}
```{=html}
<div class="wk"><b>Week 15</b>Apr 19–21<div><span class="tag tag-project">project</span><span class="tag tag-stretch">stretch</span></div></div>
```
::: {.day}
[Mon]{.day-name}

Beyond this course: shallow-water floods; Monte Carlo landslide susceptibility
:::
::: {.day}
[Wed]{.day-name}

PDE project presentations and wrap-up
:::
::: {.reading}
S&K Ch 10 skim. Strauch et al. (2018)
:::
```{=html}
<div class="links"></div>
```
:::
