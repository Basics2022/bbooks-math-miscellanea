(pde:fem:stokes-navier-stokes:intro)=
# Introduction to Stokes and Navier-Stokes problems

(pde:fem:stokes-navier-stokes:intro:non-dimensional equations)=
## Non-dimensional Navier-Stokes equations

Different choices of independent dimensional variables for non-dimensionalization of NS equations exist: usually for low-Re flows, where viscosity dominates, the independent variables are $L$ and $\nu$; for moderate-to-high-Re flows, where convection dominates, the independent variables are $L$, $U$. These variables are used to define characteristic time and pressure dimensions (if the problem doesn't have characteristic time to define a meaningful Strouhal number,...). Thus, 

* low-Re equations read

   $$\left\{ \begin{aligned}
     & \partial_t \mathbf{u} + {\rm Re} ( \mathbf{u} \cdot \nabla ) \mathbf{u} - \nabla^2 \mathbf{u} + \nabla p = \mathbf{0} \\
     & \nabla \cdot \mathbf{u} = 0 \ .
   \end{aligned} \right.$$

   with $T = \tfrac{L^2}{\nu}$, and $P = \tfrac{\mu U}{L}$

* moderate-to-high-Re equations read

   $$\left\{ \begin{aligned}
     & \partial_t \mathbf{u} + ( \mathbf{u} \cdot \nabla ) \mathbf{u} - \frac{1}{\rm Re} \nabla^2 \mathbf{u} + \nabla p = \mathbf{0} \\
     & \nabla \cdot \mathbf{u} = 0 \ .
   \end{aligned} \right.$$
   
   with $T = \tfrac{L}{U}$, and $P = \rho U^2$.

with **Reynolds number** ${\rm Re} = \frac{U L}{\nu}$.

```{dropdown} Details

$$\left\{ \begin{aligned}
  & \frac{U}{T} \partial_t \mathbf{u} + \frac{U^2}{L} ( \mathbf{u} \cdot \nabla ) \mathbf{u} - \frac{\nu U}{L^2} \nabla^2 \mathbf{u} + \frac{P}{\rho L} \nabla p = \mathbf{0} \\
  & \frac{U}{L} \nabla \cdot \mathbf{u} = 0 \ .
\end{aligned} \right.$$

**Low-Re.** At low-Re, a characteristic geometric dimension of the domain $L$ and the viscosity coefficicent $\nu$ are chosen as the independent dimensional variables. Dividing the momentum equation by $\tfrac{\nu U}{L}$ the non-dimensional equations become

$$\left\{ \begin{aligned}
  & \frac{L}{\nu T} \partial_t \mathbf{u} + \frac{U L}{\nu} ( \mathbf{u} \cdot \nabla ) \mathbf{u} + \nabla^2 \mathbf{u} + \frac{P}{\mu U} \nabla p = \mathbf{0} \\
  & \nabla \cdot \mathbf{u} = 0 \ .
\end{aligned} \right.$$

...

**High-Re.** If there's no characteristic time, it's set to $T = \tfrac{L}{U}$. In incompressible NS equations, pressure has no peculiar meaning so the characteristic pressure is set equal to $P = \rho U^2$

...

```

(pde:fem:stokes-navier-stokes:intro:saddle-point)=
## Stokes and Navier-Stokes as saddle-point problems

(pde:fem:stokes-navier-stokes:intro:p-lagrange)=
## Pressure as Lagrange multiplier


**Link:** [Physics Stack Exchange. Answer to: NS equations. Operator P projects any vector field onto its divergence-free part](https://physics.stackexchange.com/q/735232).

(pde:fem:stokes-navier-stokes:intro:p-lagrange:fourier)=
### Projection in Fourier space

$$\left\{ \begin{aligned}
  & \partial_t \widetilde{\mathbf{u}} + \mathscr{F}\{ \left( \mathbf{u} \cdot \nabla \right) \mathbf{u} \} + \nu | \mathbf{k} |^2 \widetilde{\mathbf{u}} + i \mathbf{k} \widetilde{P} = \mathbf{0} \\
  & i \mathbf{k} \cdot \widetilde{\mathbf{u}} = 0 \ .
\end{aligned} \right.$$

Taking the divergence of a vector field means taking the scalar product by $i \mathbf{k}$. Fourier transform of the momentum equation, and using the incompressibility constraint, gives

$$\widetilde{P} = i \frac{\mathbf{k}}{|\mathbf{k}|^2 } \cdot \mathscr{F}\{ ( \mathbf{u} \cdot \nabla ) \mathbf{u} \} \ .$$

Replacing this expression for the Fourier transform of the pressure field into momentum equation gives

$$\partial_t \widetilde{\mathbf{u}} + \nu |\mathbf{k}|^2 \widetilde{\mathbf{u}} + \left( \mathbb{I} - \frac{\mathbf{k} \otimes \mathbf{k}}{|\mathbf{k}|^2} \right) \cdot \mathscr{F}\{ \left( \mathbf{u} \cdot \nabla \right) \mathbf{u} \} = \mathbf{0} \ ,$$

i.e. the gradient of the pressure field, $i \mathbf{k} \widetilde{P}$, is the orthogonal projection of the non-linear term on $\mathbf{k}$, and the combination with the non-linear term provide its projection in the divergence-free space, i.e. in Fourier domain orthogonal to $\mathbf{k}$,

$$i \mathbf{k} \cdot \left( \mathbb{I} - \frac{\mathbf{k}\otimes\mathbf{k}}{|\mathbf{k}|^2} \right) \cdot \mathbf{N}(\mathbf{u}) = 0 \ ,$$

i.e. the Fourier transform of the divergence of the momentum equation, $\nabla \cdot \left\{ \left( \mathbf{u} \cdot \nabla \right) \mathbf{u} + \nabla P \right\} = 0$.

(pde:fem:stokes-navier-stokes:intro:p-lagrange:chorin)=
### Fractional-step algorithm: Chorin algorithm

Chorin algorithm alternatively solves a Poisson equation for the pressure field, and a non-linear advection-diffusion-reaction equation for the velocity field.

---

$$\left\{ \begin{aligned}
  & \partial_t \mathbf{u} + \left( \mathbf{u} \cdot \nabla \right) \mathbf{u} - \nu \nabla^2 \mathbf{u} + \nabla P = \mathbf{0} \\
  & \nabla \cdot \mathbf{u} = 0 \ .
\end{aligned} \right.$$

supplied with proper buondary conditions and initial conditions. Taking the divergence of the momentum equation, a Poisson equation for pressure field $P$ follows

$$- \nabla^2 P = \nabla \cdot \left[ \left( \mathbf{u} \cdot \nabla \right) \mathbf{u} \right] \ ,$$

with b.c. ...

---

Let the Chorin method be applied to time-discrete Navier-Stokes equation using an explicit Euler algorithm,

$$\left\{ \begin{aligned}
  & \frac{\mathbf{u}^{n+1} - \mathbf{u}^{n}}{\Delta t} + \left( \mathbf{u}^n \cdot \nabla \right) \mathbf{u}^n - \nu \nabla^2 \mathbf{u}^{n} + \nabla P^{n+\frac{1}{2}} = \mathbf{0} \\
  & \nabla \cdot \mathbf{u}^{n+1} = 0 \ ,
\end{aligned}\right.$$

supplied with the initial condition for the velocity field $\mathbf{u}(\mathbf{r},0) = \mathbf{u}_0(\mathbf{r})$, and boundary conditions

$$\begin{aligned}
  \mathbf{u} & = \mathbf{u}_d && \mathbf{r} \in S_D \\
  \nu \hat{\mathbf{n}} \cdot \nabla \mathbf{u} - P \hat{\mathbf{n}} & = \mathbf{0} && \mathbf{r} \in S_N \\
\end{aligned}$$

Let's rewrite the momentum equation, introducing a mid-step velocity field $\mathbf{u}^*$, and recast the time derivative as $\frac{\mathbf{u}^{n+1} - \mathbf{u}^* + \mathbf{u}^* - \mathbf{u}^n}{\Delta t}$. The evolution across one time-step is split as two successive problems: the first one takes into account convection and diffusion and produces a non-divergence free intermediate velocity field; the second one computes the pressure to make $\mathbf{u}^{n+1}$ divergence-free, as $\mathbf{u}^{n+1} = \mathbf{u}^* - \Delta t \, \nabla P^{n+\frac{1}{2}}$

**1. Evolve velocity from $\mathbf{u}^n$ to $\mathbf{u}^*$, without incompressibility constraint.** 

$$\mathbf{u}^* = \mathbf{u}^n + \Delta t \left\{ - \mathbf{u}^n \cdot \nabla \mathbf{u}^n + \nu \nabla \mathbf{u}^n \right\} \ .$$

with b.c. ... (**todo**) Any b.c. here? There's no spatial operator acting on $\mathbf{u}^*$ with explicit Euler scheme...

$$\begin{aligned}
  
\end{aligned}$$

**2. Pressure step.** Using the result of the first step, the momentum equation reduces to $\frac{\mathbf{u}^{n+1} - \mathbf{u}^*}{\Delta t} + \nabla P^{n+\frac{1}{2}} = \mathbf{0}$. Prescribing the incompressibility constraint on the veloicty field at $n+1$, $\nabla \cdot \mathbf{u}^{n+1} = 0$, and taking the divergence of the momentum equation, a Poisson equation for the pressure field follows

$$-\nabla^2 P^{n+\frac{1}{2}} = \frac{1}{\Delta t} \nabla \cdot \mathbf{u}^* \ ,$$

with b.c. ... (**todo**)

**3. Velocity update.** After the solution of steps 1. and 2., the velocity update follows

$$\mathbf{u}^{n+1} = \mathbf{u}^* + \Delta t \, \nabla P^{n+\frac{1}{2}} \ .$$


(pde:fem:stokes-navier-stokes:intro:newton-method)=
## Newton's method for Navier-Stokes equations



