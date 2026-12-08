(pde:function-spaces-and-well-posedness)=
# Function Spaces and Well-Posedness

---

**todo** 

Everything here must be checked, cleaned and/or imporoved

---

To transition from a classical Partial Differential Equation (PDE) to a finite element approximation, we must first relax the regularity requirements on the solution. Instead of requiring derivatives to exist pointwise everywhere, we seek solutions in spaces of functions whose derivatives are integrable in an averaged (weak) sense. 

This section introduces the Sobolev spaces needed for second-order elliptic and mixed PDEs, defines the abstract variational problem, and states the well-posedness theorems that guarantee existence, uniqueness, and stability of both continuous and discrete solutions.

---

(pde:function-spaces-and-well-posedness:L-H-spaces)=
## Lebesgue and Sobolev Spaces

Let $\Omega \subset \mathbb{R}^d$ ($d \in \{1, 2, 3\}$; in this chapter $d = 2$) be a bounded, open domain with a Lipschitz-continuous boundary $\partial \Omega$.

(pde:function-spaces-and-well-posedness:L-H-spaces:L2)=
### The Lebesgue Space $L^2(\Omega)$

The space of square-integrable functions on $\Omega$ is defined as

$$
L^2(\Omega) := \left\{ v : \Omega \to \mathbb{R} \;\middle|\; \int_{\Omega} |v(\mathbf{x})|^2 \, \mathrm{d}\mathbf{x} < \infty \right\}.
$$

Equipped with the inner product and induced norm

$$
(u, v)_{L^2(\Omega)} := \int_{\Omega} u(\mathbf{x}) v(\mathbf{x}) \, \mathrm{d}\mathbf{x}, \qquad \|v\|_{L^2(\Omega)} := \sqrt{(v, v)_{L^2(\Omega)}},
$$

$L^2(\Omega)$ is a Hilbert space. Two functions are identified as equal in $L^2(\Omega)$ if they differ only on a set of measure zero.

### Weak Derivatives

Let $C_0^\infty(\Omega)$ denote the space of infinitely differentiable functions with compact support inside $\Omega$ (i.e., vanishing in a neighborhood of $\partial \Omega$). For a smooth function $u \in C^1(\Omega)$ and any test function $\varphi \in C_0^\infty(\Omega)$, integration by parts yields

$$
\int_{\Omega} \frac{\partial u}{\partial x_i} \varphi \, \mathrm{d}\mathbf{x} = -\int_{\Omega} u \frac{\partial \varphi}{\partial x_i} \, \mathrm{d}\mathbf{x}, \qquad i = 1, \dots, d,
$$

where the boundary term vanishes because $\varphi = 0$ on $\partial \Omega$. This identity motivates a generalized notion of differentiation.

````{prf:definition} Weak Derivative
:label: def-weak-derivative

A locally integrable function $u$ possesses a **weak partial derivative** $w_i \in L^2(\Omega)$ with respect to $x_i$ if

$$
\int_{\Omega} w_i \varphi \, \mathrm{d}\mathbf{x} = -\int_{\Omega} u \frac{\partial \varphi}{\partial x_i} \, \mathrm{d}\mathbf{x} \qquad \forall \varphi \in C_0^\infty(\Omega).
$$

When such a function $w_i$ exists, it is unique (up to a set of measure zero), and we denote $\partial_{x_i} u := w_i$ and $\nabla u := (\partial_{x_1} u, \dots, \partial_{x_d} u)^\top$.
````

```{tip}
**Intuition for Finite Elements:** A continuous, piecewise linear function (such as a hat function on a 2D triangulation) has kinks across element edges and is therefore not classically differentiable everywhere. However, its piecewise constant gradient satisfies the integration-by-parts identity across shared edges, so it belongs to $L^2(\Omega)$ and is a valid weak derivative.
```

(pde:function-spaces-and-well-posedness:L-H-spaces:H1)=
### The Sobolev Space $H^1(\Omega)$ and Trace Spaces

For second-order PDEs such as the Poisson, heat, or advection-diffusion equations, the weak formulation involves integrals of products of first-order derivatives. This requires both the function and its gradient to be square-integrable.

````{prf:definition} The Sobolev Space $H^1(\Omega)$
:label: def-h1-space

The Sobolev space $H^1(\Omega)$ is defined as

$$
H^1(\Omega) := \left\{ v \in L^2(\Omega) \;\middle|\; \nabla v \in [L^2(\Omega)]^d \right\},
$$

equipped with the inner product, norm, and seminorm

$$
(u, v)_{H^1(\Omega)} := \int_{\Omega} \left( u v + \nabla u \cdot \nabla v \right) \mathrm{d}\mathbf{x},
$$

$$
\|v\|_{H^1(\Omega)} := \left( \|v\|_{L^2(\Omega)}^2 + \|\nabla v\|_{L^2(\Omega)}^2 \right)^{1/2}, \qquad |v|_{H^1(\Omega)} := \|\nabla v\|_{L^2(\Omega)}.
$$
````

Because functions in $L^2(\Omega)$ are only defined up to sets of measure zero, restricting an arbitrary $L^2(\Omega)$ function to the $(d-1)$-dimensional boundary $\partial \Omega$ is ill-defined. For $H^1(\Omega)$, however, boundary values remain meaningful via the **trace operator** $\gamma_0 : H^1(\Omega) \to L^2(\partial\Omega)$, which extends the classical boundary restriction $\gamma_0(v) = v|_{\partial \Omega}$ for smooth functions.

This allows us to incorporate homogeneous essential (Dirichlet) boundary conditions directly into the function space:

$$
H_0^1(\Omega) := \left\{ v \in H^1(\Omega) \;\middle|\; v = 0 \text{ on } \partial \Omega \right\},
$$

or, on a Dirichlet subset $\Gamma_D \subseteq \partial \Omega$ with positive measure ($|\Gamma_D| > 0$),

$$
H_{\Gamma_D}^1(\Omega) := \left\{ v \in H^1(\Omega) \;\middle|\; v = 0 \text{ on } \Gamma_D \right\}.
$$

### Vector-Valued and Mean-Zero Spaces

For vector-valued problems (such as velocity in Stokes/Navier-Stokes or displacement in Navier-Cauchy elasticity), we use component-wise product spaces:

$$
\mathbf{H}^1(\Omega) := [H^1(\Omega)]^d, \qquad \mathbf{H}_0^1(\Omega) := [H_0^1(\Omega)]^d,
$$

with inner product $(\mathbf{u}, \mathbf{v})_{\mathbf{H}^1(\Omega)} := \sum_{i=1}^d (u_i, v_i)_{H^1(\Omega)}$.

For incompressible fluid problems with pure Dirichlet velocity boundary conditions, the pressure is determined only up to an additive constant. We fix this constant by restricting pressure to the zero-mean subspace:

$$
L_0^2(\Omega) := \left\{ q \in L^2(\Omega) \;\middle|\; \int_{\Omega} q \, \mathrm{d}\mathbf{x} = 0 \right\}.
$$


(pde:function-spaces-and-well-posedness:inequalities)=
## Key Inequalities

Two foundational inequalities connect norms on $H^1(\Omega)$ and govern coercivity and error analysis.

````{prf:theorem} Cauchy–Schwarz Inequality
:label: thm-cauchy-schwarz

For any $u, v \in L^2(\Omega)$,

$$
\left| \int_{\Omega} u v \, \mathrm{d}\mathbf{x} \right| \le \|u\|_{L^2(\Omega)} \|v\|_{L^2(\Omega)}.
$$
````

````{prf:theorem} Poincaré–Friedrichs Inequality
:label: thm-poincare

Let $\Omega \subset \mathbb{R}^d$ be a bounded domain with Lipschitz boundary, and let $\Gamma_D \subseteq \partial \Omega$ have positive surface measure ($|\Gamma_D| > 0$). Then there exists a constant $C_P > 0$, depending only on $\Omega$ and $\Gamma_D$, such that

$$
\|v\|_{L^2(\Omega)} \le C_P \|\nabla v\|_{L^2(\Omega)} \qquad \forall v \in H_{\Gamma_D}^1(\Omega).
$$
````

**Consequence:** On $H_{\Gamma_D}^1(\Omega)$, the seminorm $|v|_{H^1(\Omega)} = \|\nabla v\|_{L^2(\Omega)}$ is equivalent to the full $H^1(\Omega)$ norm:

$$
\|\nabla v\|_{L^2(\Omega)} \le \|v\|_{H^1(\Omega)} \le \sqrt{1 + C_P^2} \, \|\nabla v\|_{L^2(\Omega)}.
$$

This equivalence is the primary mechanism that makes pure diffusion operators coercive once Dirichlet conditions are imposed on $\Gamma_D$.


(pde:function-spaces-and-well-posedness:variational-form)=
## Abstract Variational Formulation & Lax–Milgram Theorem

Many scalar and vector elliptic problems (Poisson, implicit time-stepped heat, diffusion-advection-reaction, linear elasticity) can be written in the canonical variational form:

 
 $$
 \text{Find $u \in V$ s.t. } a(u, v) = \ell(v) \qquad \forall v \in V,
 $$

where $V$ is a real Hilbert space equipped with norm $\|\cdot\|_V$, $a : V \times V \to \mathbb{R}$ is a bilinear form, and $\ell : V \to \mathbb{R}$ is a linear functional.

(pde:function-spaces-and-well-posedness:variational-form:lax-milgram)=
### Hypotheses for well-posedness and the Lax-Milgram theorem

1. **Continuity (Boundedness) of $a$:** There exists $M > 0$ such that

   $$
   |a(u, v)| \le M \|u\|_V \|v\|_V \qquad \forall u, v \in V.
   $$

2. **Coercivity (Ellipticity) of $a$:** There exists $\alpha > 0$ such that

   $$
   a(v, v) \ge \alpha \|v\|_V^2 \qquad \forall v \in V.
   $$

3. **Continuity of $\ell$:** There exists $C_\ell > 0$ such that

   $$
   |\ell(v)| \le C_\ell \|v\|_V \qquad \forall v \in V.
   $$

````{prf:theorem} Lax–Milgram Lemma
:label: thm-lax-milgram

Let $V$ be a Hilbert space, let $a : V \times V \to \mathbb{R}$ be a continuous, coercive bilinear form with constants $M$ and $\alpha$, and let $\ell : V \to \mathbb{R}$ be a continuous linear functional. Then the variational problem

$$
a(u, v) = \ell(v) \qquad \forall v \in V
$$

admits a **unique** solution $u \in V$. Moreover, the solution depends continuously on the data (a priori stability bound):

$$
\|u\|_V \le \frac{1}{\alpha} \|\ell\|_{V'}, \qquad \text{where } \|\ell\|_{V'} := \sup_{0 \neq v \in V} \frac{|\ell(v)|}{\|v\|_V}.
$$
````

```{note}
**Symmetry is not required:** Notice that Lax–Milgram does **not** require $a(u, v) = a(v, u)$. This makes it directly applicable to non-symmetric problems such as the Diffusion–Advection–Reaction equation, provided the convective term does not destroy coercivity (or is properly stabilized).
```

```{dropdown} Banach fixed-point theorem
:open:

**todo** $(X,d)$ non-empty complete metric space.

Let $T: X \to X$ be a strict contraction on $X$, i.e. $\exists \theta \in [0, 1)$ s.t. $d(T(x),t(y)) \le \theta d(x,y)$, $\forall x,y \in X$. Then $T$ has a **unique** fixed point $x^* \in X$, i.e. there is only one $x^* \in X$ s.t. $T(x*) = x^*$.

**Uniqueness.** If one assumes that there is more than one solution, $x^* = T(x^*)$, $y^* = T(y^*)$. Then

$$d(x^*, y^*) = d(T(x^*), T(y^*)) \le \theta  d(x^*, y^*) \ . $$

After recasting this inequality as $0 \ge ( 1 - \theta ) d(x^*, y^*)$, with $\theta < 1$, the first term is always positive. In order to satisfy the inequality, the distance (non-negative) $d(x^*, y^*)$ must be zero, and thus $x^* = y^*$ (zero distance between two elements implies that these two elements coincide).

**Existence.** Building a Cauchy sequence $\left( x_n \right)$

```

```{dropdown} Proof of Lax-Milgran theorem
:open:


```


(pde:function-spaces-and-well-posedness:variational-form:lax-milgram-examples)=
### Examples

```{dropdown} Poisson equation
:open:

Consider 

$$\left\{ \begin{aligned}
  & -\Delta u = f && \mathbf{r} \in \Omega \\
  & u = 0         && \mathbf{r} \in \partial \Omega\\
\end{aligned} \right.$$

and $f \in L^2(\Omega)$. Here $V = H_0^1(\Omega)$, $a(u, v) = \int_\Omega \nabla u \cdot \nabla v$, and $\ell(v) = \int_\Omega f v$:

* **Continuity of $a$:**

  $$|a(u,v)| \le \|\nabla u\|_{L^2} \|\nabla v\|_{L^2} \le \|u\|_{H^1} \|v\|_{H^1} \quad , \quad M = 1 $$

* **Coercivity of $a$:** Using Poincaré–Friedrichs ({prf:ref}`thm-poincare`),

  $$
  a(v, v) = \|\nabla v\|_{L^2(\Omega)}^2 \ge \frac{1}{1 + C_P^2} \|v\|_{H^1(\Omega)}^2 \implies \alpha = \frac{1}{1 + C_P^2} > 0.
  $$

* **Continuity of $\ell$:** 

  $$|\ell(v)| \le \|f\|_{L^2(\Omega)} \|v\|_{L^2(\Omega)} \le \|f\|_{L^2(\Omega)} \|v\|_{H^1(\Omega)} \ .$$

By {prf:ref}`thm-lax-milgram`, a unique weak solution $u \in H_0^1(\Omega)$ exists.

```

````{dropdown} Steady diffusion-advection-reaction equation
:open:

Consider 

$$\left\{ \begin{aligned}
  & - \nabla \cdot \left( \nu \nabla u \right) + \mathbf{a} \cdot \nabla u + r u = f && \mathbf{r} \in \Omega \\
  & u = 0         && \mathbf{r} \in \partial \Omega\\
\end{aligned} \right.$$

and $f \in L^2(\Omega)$,... The weak formulation of the problem reads

$$\int_{\Omega} \nu \nabla v \cdot \nabla u + \int_{\Omega} v \mathbf{a} \cdot \nabla u + \int_{\Omega} r v u = \int_{\Omega} f v$$

```{dropdown} Continuity of $\ a(v,u)$
:open:

$$\begin{aligned}
  |a(u,v)|
  & = \left| \int_{\Omega} \left\{ \nu \nabla v \cdot \nabla u + v \mathbf{a} \cdot \nabla u + r v u \right\} \right| = \\
  & \le \text{max}_{\mathbf{r}\in\Omega}\{ | \nu | \} \| \nabla v \|_{L^2(\Omega)} \| \nabla u \|_{L^2(\Omega)} + \| v \|_{L^2(\Omega)} \| \mathbf{a} \|_{L^2(\Omega)} \| \nabla u \|_{L^2(\Omega)} + \text{max}_{\mathbf{r}\in\Omega}\{ | r | \} \| v \|_{L^2(\Omega)} \| u \|_{L^2(\Omega)} = \\
  & \le \left( \| \nu \|_{L^\infty(\Omega)} + \| \mathbf{a} \|_{L^2(\Omega)} + \| r \|_{L^\infty(\Omega)} \right) \| v \|_{H^1(\Omega)} \| u \|_{H^1(\Omega)} = \\
  & \le M  v \|_{H^1(\Omega)} \| u \|_{H^1(\Omega)} \ , 
\end{aligned}$$

with $M \ge \| \nu \|_{L^\infty(\Omega)} + \| \mathbf{a} \|_{L^2(\Omega)} + \| r \|_{L^\infty(\Omega)}$.


```

```{dropdown} Coercivity of $\ a(u,v)$
:open:


$$\begin{aligned}
a(v,v)
& = \int_{\Omega} \nu \nabla v \cdot \nabla v + \int_{\Omega} v \mathbf{a} \cdot \nabla v + \int_{\Omega} r v^2 = \\
& = \int_{\Omega} \nu \nabla v \cdot \nabla v + \int_{\Omega} \mathbf{a} \cdot \nabla \frac{v^2}{2} + \int_{\Omega} r v^2 = \\
& = \int_{\Omega} \nu \nabla v \cdot \nabla v - \int_{\Omega} ( \nabla \cdot \mathbf{a} ) \frac{v^2}{2} + \int_{\Omega} r v^2 + \oint_{\partial \Omega} \hat{\mathbf{n}} \cdot \mathbf{a} \frac{v^2}{2} = \\
& \ge \min_{\mathbf{r} \in \Omega}\{ \nu \} \| \nabla v \|_{L^2(\Omega)}^2 + \max_{\mathbf{r} \in \Omega} \left( r - \frac{1}{2} \nabla \cdot \mathbf{a} \right) \| v \|_{L^2(\Omega)}^2
\end{aligned}$$

if $\left. v \right|_{\partial \Omega} = 0$. Using Poincaré–Friedrichs ({prf:ref}`thm-poincare`),

$$\begin{aligned}
 a(v,v)
 & \ge \min_{\mathbf{r} \in \Omega} \{ \nu \} \| \nabla v \|_{L^2(\Omega)}^2 + \min_{\mathbf{r} \in \Omega} \left( r - \frac{1}{2} \nabla \cdot \mathbf{a} \right) \| v \|_{L^2(\Omega)}^2 = \\
\end{aligned}$$

Using $\| v \|_{L^2} \le C_P \| \nabla v \|_{L^2}$, and $\| v \|^{2}_{H^1} \le \| v \|^2_{L^2} + \| \nabla v \|^2_{L^2} \le \left( C_P^2 + 1 \right) \| \nabla v \|^2_{L^2}$, let's distinguish different cases:

1. Non-negative diffusion coefficient $\nu$, and non-negative effective reaction coefficient $r-\frac{1}{2}\nabla \cdot \mathbf{a}$, then both terms of the RHS of the inequality are positive, so not smaller than one of them. Taking the first one, and using Poicaré-Firedrichs lemma,

   $$a(v,v) \ge \min_{\mathbf{r} \in \Omega} \{ \nu \} \| \nabla u \|^2_{L^2(\Omega)} \ge \frac{\min\{ \nu \}}{1 + C_P^2} \| v \|^2_{H^1(\Omega)} \ ,$$

   and thus $\alpha = \frac{\min\{\nu\}}{1+C_P^2}$.

2. Non-negative diffusion coefficient $\nu$, and effective reaction coefficient $r-\frac{1}{2}\nabla \cdot \mathbf{a}$ that can have both positive and negative values. Defining $\mu_0 := - \min_{\mathbf{r} \in \Omega} \left( r - \frac{1}{2} \nabla \cdot \mathbf{a} \right) > 0$, then

   $$\begin{aligned}
     a(v,v) 
     & \ge \min_{\mathbf{r} \in \Omega}\{ \nu \} \| \nabla v \|_{L^2(\Omega)}^2 + \max_{\mathbf{r} \in \Omega} \left( r - \frac{1}{2} \nabla \cdot \mathbf{a} \right) \| v \|_{L^2(\Omega)}^2 = \\
     & \ge \min_{\mathbf{r} \in \Omega} \{ \nu \} \| \nabla u \|^2_{L^2(\Omega)} - \mu_0 \| v \|^2_{L^2(\Omega)} = \\
     & \ge \frac{1}{1 + C_P^2} \left( \min_{\mathbf{r} \in \Omega} \{ \nu \} - \mu_0 C_P^2 \right) \| u \|^2_{H^1(\Omega)} \ .
   \end{aligned}$$

   so that there's a positive coercivity constant $\alpha$ if $\min_{\mathbf{r} \in \Omega}\{ \nu \} \ge \mu_0 C_P^2$.


```

```{dropdown} Continuity of $\ \ell(v)$
:open:

  $$|\ell(v)| \le \ .$$

```

By {prf:ref}`thm-lax-milgram`, a unique weak solution $u \in H_0^1(\Omega)$ exists.

````

(pde:function-spaces-and-well-posedness:saddle-point-pbs)=
## Saddle-Point Problems and the Inf-Sup (LBB) Condition

Incompressible flow models (Stokes and linearized Navier–Stokes) introduce a Lagrange multiplier—the pressure $p$—to enforce the divergence-free constraint $\nabla \cdot \mathbf{u} = 0$. The resulting system is not coercive on the full product space $V \times Q$ because there is no coercive diagonal block for pressure.

Instead, it takes the **mixed saddle-point form**:

$$
  \text{Find $(\mathbf{u}, p) \in V \times Q$ such that }
  \left\{ \begin{aligned}
  a(\mathbf{u}, \mathbf{v}) + b(\mathbf{v}, p) &= \ell(\mathbf{v}) && \forall \mathbf{v} \in V, \\
  b(\mathbf{u}, q) &= g(q) && \forall q \in Q,
  \end{aligned} \right.
$$

where $V$ and $Q$ are Hilbert spaces (e.g., $V = \mathbf{H}_0^1(\Omega)$ and $Q = L_0^2(\Omega)$), and $b : V \times Q \to \mathbb{R}$ is a continuous bilinear form (for Stokes, $b(\mathbf{v}, q) = -\int_\Omega q (\nabla \cdot \mathbf{v}) \, \mathrm{d}\mathbf{x}$).

Define the kernel of the constraint operator:

$$
Z := \left\{ \mathbf{v} \in V \;\middle|\; b(\mathbf{v}, q) = 0 \quad \forall q \in Q \right\}.
$$

````{prf:theorem} Babuška–Brezzi (Inf-Sup) Theorem
:label: thm-babuska-brezzi

Suppose that:
1. $a(\cdot, \cdot)$ is continuous on $V \times V$ and **coercive on the kernel $Z$**:

   $$
   a(\mathbf{v}, \mathbf{v}) \ge \alpha_0 \|\mathbf{v}\|_V^2 \qquad \forall \mathbf{v} \in Z.
   $$

2. $b(\cdot, \cdot)$ is continuous on $V \times Q$ and satisfies the **inf-sup (Ladyzhenskaya–Babuška–Brezzi, LBB) condition**: there exists $\beta > 0$ such that

   $$
   \inf_{0 \neq q \in Q} \sup_{0 \neq \mathbf{v} \in V} \frac{b(\mathbf{v}, q)}{\|\mathbf{v}\|_V \|q\|_Q} \ge \beta.
   $$

Then for any continuous functionals $\ell \in V'$ and $g \in Q'$, there exists a unique solution $(\mathbf{u}, p) \in V \times Q$, and it satisfies continuous dependence bounds in terms of $\|\ell\|_{V'}$, $\|g\|_{Q'}$, $\alpha_0$, and $\beta$.
````

```{warning}
**Why LBB Matters Numerically:** While the continuous spaces $(\mathbf{H}_0^1(\Omega), L_0^2(\Omega))$ satisfy the inf-sup condition, choosing arbitrary finite-dimensional subspaces $V_h \subset V$ and $Q_h \subset Q$ (such as equal-order $\mathbb{P}_1/\mathbb{P}_1$ elements) can violate the **discrete** inf-sup condition with a mesh-independent constant $\beta_h \ge \beta_0 > 0$. When $\beta_h \to 0$, spurious "checkerboard" pressure modes pollute the discrete solution—motivating stable mixed pairs such as **Taylor–Hood ($\mathbb{P}_2/\mathbb{P}_1$)** in the Stokes module.
```

(pde:function-spaces-and-well-posedness:summary)=
## Summary Map: PDEs to Function Spaces

| Model Problem | Trial / Test Spaces | Bilinear Form Type | Well-Posedness Result |
| :--- | :--- | :--- | :--- |
| **Poisson** | $V = H_{\Gamma_D}^1(\Omega)$ | Symmetric, coercive | Lax–Milgram ({prf:ref}`thm-lax-milgram`) |
| **Unsteady Heat** *(per step)* | $V = H_{\Gamma_D}^1(\Omega)$ | Symmetric, coercive ($m + \Delta t \, a$) | Lax–Milgram ({prf:ref}`thm-lax-milgram`) |
| **Diffusion–Advection–Reaction** | $V = H_{\Gamma_D}^1(\Omega)$ | Non-symmetric, coercive | Lax–Milgram ({prf:ref}`thm-lax-milgram`) |
| **Stokes** | $V = \mathbf{H}_0^1(\Omega),\; Q = L_0^2(\Omega)$ | Saddle-point | Babuška–Brezzi ({prf:ref}`thm-babuska-brezzi`) |
| **Navier–Stokes** *(Oseen/Picard step)* | $V = \mathbf{H}_0^1(\Omega),\; Q = L_0^2(\Omega)$ | Non-symmetric saddle-point | Babuška–Brezzi ({prf:ref}`thm-babuska-brezzi`) |
| **Navier–Cauchy Elasticity** | $V = \mathbf{H}_{\Gamma_D}^1(\Omega)$ | Symmetric, coercive *(via Korn's inequality)* | Lax–Milgram ({prf:ref}`thm-lax-milgram`) |
