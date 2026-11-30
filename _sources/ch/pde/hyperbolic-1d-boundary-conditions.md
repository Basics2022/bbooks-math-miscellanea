(pde:hyperbolic:boundary-conditions)=
# Boundary conditions

Boundary conditions in hyperbolic problems must take into account the direction of propagation of the information along characteristic, determined by the eigenvalues $\lambda_i$ of the advection matrix, and the charactersitic variables $\mathbf{v}_i$ whose evolution along the corresponding family of characteristic lines is governed by an ODE.

**Useful topics and links.**

* Characteristics in hyperbolic systems
* Riemann problem, Riemann solvers, and approximate Riemann solvers (Roe linearization)
* ...

(pde:hyperbolic:boundary-conditions:linear)=
## Linear problems

(pde:hyperbolic:boundary-conditions:linear:equation)=
### Linear equation

(pde:hyperbolic:boundary-conditions:linear:system)=
### Linear system

(pde:hyperbolic:boundary-conditions:nonlinear)=
## Non-linear problems

(pde:hyperbolic:boundary-conditions:nonlinear:equation)=
### Non-linear equation

(pde:hyperbolic:boundary-conditions:nonlinear:system)=
### Non-linear system

Hyperbolic system with reaction

$$\begin{aligned}
  \partial_t \mathbf{u} + \partial_x \mathbf{F}(\mathbf{u}) & = \mathbf{a}(\mathbf{u}) && \text{(conservative form)} \\
  \partial_t \mathbf{u} + \mathbf{A}(\mathbf{u}) \partial_x \mathbf{u} & = \mathbf{a}(\mathbf{u}) && \text{(convective form)} \\
\end{aligned}$$

with $\mathbf{A}(\mathbf{u}) = \partial_\mathbf{u} \mathbf{F}(\mathbf{u})$. Spectral decoposition of $\mathbf{A}(\mathbf{u})$ reads $\mathbf{A}(\mathbf{u}) = \mathbf{R}(\mathbf{u}) \boldsymbol\Lambda(\mathbf{u}) \mathbf{L}(\mathbf{u})$, and the characteristic variables $\mathbf{v}$ are definedas a function of theconservative variables $\mathbf{u}$ so that $d \mathbf{v} = \mathbf{L}(\mathbf{u}) d \mathbf{u}$. Multiplying the convective form of the hyperbolic system by $\mathbf{L}(\mathbf{u})$ gives 

$$\partial_t \mathbf{v} + \boldsymbol\Lambda(\mathbf{u}(\mathbf{v})) \partial_x \mathbf{v} = \mathbf{L}(\mathbf{u}(\mathbf{v})) \mathbf{a}(\mathbf{u}(\mathbf{v})) \ ,$$

of in components $\partial_t v_i(x,t) + \lambda_i(x,t) \partial_x v_i(x,t) = \widetilde{a}_i(x,t)$. This PDE becomes an ODEs if evaluated over lines $X_i(t)$, with $\dot{X}_i(t) = \lambda_i(X_i(t),t)$ (this condition defines a families of curves. A curve of thiss family is identified by a initial condition, $X_i(t_0) = x_0$). If this latter condition holds, after defining $V_i(t) := v(X_i(t),t)$, it follows $\tfrac{d V_i}{dt} = \partial_t v(X_i(t),t) + \dot{X}_i(t) \partial_x v_i(X_i(t),t)$. Thus, over characteristic lines $X_i(t; x_0)$ the PDE for the characteristic variable $v_i(x,t)$ becomes

$$\frac{d V_i(t)}{dt} = \widetilde{a}_i(X_i(t),t) \ .$$

**Boundary conditions.** Let $\hat{\mathbf{n}}$ the unit normal vector at the boundary of the domain, pointing outwards. In a 1-dimensional domain, $\hat{\mathbf{n}} = -1 \, \hat{\mathbf{x}}$ on the left boundary, $\hat{\mathbf{n}} = +1 \, \hat{\mathbf{x}}$ on the right boundary. On a domain, the incoming characteristics transports information (the characteristic variables) into the domain.

**Right boundary.** On the right boundary of the domain, the characteristics with $\lambda_i(\mathbf{u}_r(t)) > 0$ are leaving the domain, while the characteristics with $\lambda_i(\mathbf{u}_r(t)) < 0$ are entering the domain, and thus transporting information into the domain.


#### Example: P-sys

Conservative and convective forms of the equations are

$$
 \partial_t \begin{bmatrix} \rho \\ m \end{bmatrix} + \partial_x \begin{bmatrix} m \\ \frac{m^2}{\rho} + \rho a^2 \end{bmatrix} = \mathbf{0}
 \qquad , \qquad 
 \partial_t \begin{bmatrix} \rho \\ m \end{bmatrix} + \partial_x \begin{bmatrix} \cdot & 1 \\ - \frac{m^2}{\rho^2} + a^2 & 2 \frac{m}{\rho} \end{bmatrix} \partial_x \begin{bmatrix} \rho \\ m \end{bmatrix} = \mathbf{0}
$$

being density $\rho$ and momentum $m:=\rho u$ the conservative variables, $\mathbf{u} = ( \rho , m )$, with $u$ the velocity field. The matrices of the spectral decomposition of the convective matrix $\mathbf{A}(\mathbf{u})$ are

$$
\mathbf{R}(\mathbf{u}) = \begin{bmatrix} 1 & 1 \\ u-a & u+a \end{bmatrix} \quad , \quad
\mathbf{L}(\mathbf{u}) = \frac{1}{2 a} \begin{bmatrix} u+a & -1 \\ -u+a & 1 \end{bmatrix} \quad , \quad
\boldsymbol\Lambda = \text{diag}\{ u - a, u + a \}
$$

Thus, the characteristic lines have slope in the space $x-t$ $\dot{X}_i(t) = \lambda_i(\mathbf{u}(X_i(t),t))$, with $\lambda_{1,2} = u \mp a$, and on these lines characteristic variables $V_i(t) := v_i(X_i(t),t)$ are governed by the ODEs

$$\frac{d V_i(t)}{dt} = 0 \ .$$

Since $d \mathbf{v} = \mathbf{L}(\mathbf{u}) d \mathbf{u}$, on the $i^{\rm th}$ family of characteristics,

$$0 = \sum_k L_{ik}(\mathbf{u}) \dfrac{d U_k}{dt} = \frac{1}{2 a} \left\{ \left(a \pm \frac{M}{R} \right) \frac{d R}{d t} \mp \frac{d M}{d t} \right\} \ .$$

having used capital letters for the fields on the characteristic lines. Since $M = R U$, then $\tfrac{d M}{dt} = U \tfrac{d R}{d t} + R \tfrac{d U}{d t}$. The ODEs on the characteristic lines can be written as a function of $R$ and $U$

$$0 = a \dot{R} \pm U \dot{R} \mp \left( R \dot{U} + U \dot{R} \right) = a \dot{R} \mp R \dot{U} \ .$$

These two equations can be integrated in time, using "separation of variables" to recast them as $\tfrac{\dot{R}}{R} = \pm \tfrac{\dot{U}}{a}\ ,$ to get 

$$\ln\tfrac{R}{R_0} = \pm \tfrac{U-U_0}{a} \ ,$$

being $( \cdot )_{0}$ a reference state on a characteristic line.

##### General boundary conditions

Boundary conditions are usually prescribed through the value of flux at boundaries of the domain. (At least) two methods can be used to prescribe boundary conditions:

1. **State at boundary**: evaluate boundary state $\mathbf{u}^{\partial}$, exploiting the characteristic structure of the problem, and then use the boundary state to compute flux at boundary $\mathbf{F}(\mathbf{u}^\partial)$

2. **Ghost cell**: an extra cell is defined outside the domain and a Riemann problem at the boundary is solved. The state of the ghost cell is evaluated, consistently with the characteristic structure of the problem, in order to match the flux prescribed by the desired boundary condition. **Pros.** This method usually exploits the same numerical flux as the one used for inner cells in finite volume solvers. 

##### Wall boundary condition

**Moving wall.** $( \mathbf{u}^\partial - \mathbf{u}_{\rm wall} ) \cdot \hat{\mathbf{n}} = 0$. In terms of momentum, $m_n^\partial = \rho u_{n, \rm wall}$.

* **todo** Add some details
* **Link** ALE in FVM. [Arbitrary Lagrangian-Eulerian description](pde:ale-description), [1-dimensional Euler equations for PIG on a moving mesh](pde:fvm:hyperbolic:examples:euler-1d-ale-piston)



**Wall at rest.** No mass flux across a wall at rest, $m_n^\partial = 0$. 

````{dropdown} Method 1. State at boundary
:open:

Let $\mathbf{u}^i$ the state in the cell with a face on the boundary. Then the state at the boundary consistent with the characteristic structure of the problem is

$$\left( \rho^\partial, m^\partial \right) = \left( \rho^i \exp\left( \frac{u^i}{a} \right), 0 \right) \ .$$ (eq:hyperbolic:bc:p-sys:wall:exact)

```{dropdown} Details

If $m = 0$ (and the solution is smooth), then one family of characteristic is entering the domain and one is leaving. Conservation of characteristic variable on the characteristic line of the second family with $\lambda_2 = a \gt 0$ gives

$$\rho^\partial = \rho^i \exp\left( - \frac{u^\partial - u^i}{a} \right) \ .$$

If on the boundary $m^\partial = 0$, then $u^\partial = 0$ and thus 

$$\rho^\partial = \rho^i \exp\left( \frac{u^i}{a} \right) \ .$$ 

For small values of $u^i$, the exponent is approximately $\exp\left( \tfrac{u^i}{a} \right) \sim 1 + \tfrac{u^i}{a}$, so that $\rho^\partial \sim \rho^i \left( 1 + \tfrac{u^i}{a} \right)$. This approximation provides the same result {eq}`eq:hyperbolic:bc:p-sys:wall:ie` of an (Euler) implicit integration of the discrete version of the ODEs along the characteristic line of family 2, as shown below. A **discrete version** of conservation of characteristic variables on the characteristic lines gives

$$\begin{aligned}
  \text{fam. 1}: & \quad 0 = ( u + a ) \Delta_1 \rho - \Delta_1 m \\
  \text{fam. 2}: & \quad 0 = (-u + a ) \Delta_2 \rho + \Delta_2 m \ ,
\end{aligned}$$

with $\Delta_1 f = f^\partial - f^{\rm ext}$ and $\Delta_2 = f^\partial - f^{i}$.

```

```{dropdown} Examples of discretization

Using:

* an explicit integration along the second family of characteristic, and prescribing $m^\partial = 0$, it follows

   $$
   0 = (-u^i+a) ( \rho^\partial - \rho^i ) + m^\partial - m^i
   \quad \rightarrow \quad
   \rho^\partial = \rho^i + \frac{m^i}{a - u^i} \ .
   $$ (eq:hyperbolic:bc:p-sys:wall:ee)

* an implicit integration along the first family of characteristic, and prescribing $m^\partial = 0$, it follows
   
   $$
   0 = (\underbrace{-u^\partial}_{=0}+a) ( \rho^\partial - \rho^i ) + m^\partial - m^i
   \quad \rightarrow \quad
   \rho^\partial = \rho^i + \frac{m^i}{a} \ .
   $$ (eq:hyperbolic:bc:p-sys:wall:ie)

```
````

````{dropdown} Ghost cell method
:open:

The state in the ghost cell is defined mirroring the normal component of the velocity, $(\mathbf{u}^{\rm g} - \mathbf{u}_{\rm wall}) \cdot \hat{\mathbf{n}} = - (\mathbf{u}^i - \mathbf{u}_{\rm wall}) \cdot \hat{\mathbf{n}}$, and copying all the other variables (tangential component in multi-dimensional domains, thermodynamic variables,...).
The velocity in the ghost cell thus reads

$$\mathbf{u}^{\rm g} = \mathbf{u}^i - 2 ( \mathbf{u}^i - \mathbf{u}_{\rm wall} ) \cdot \hat{\mathbf{n}} \, \hat{\mathbf{n}} \ .$$

For a 1-dimensional problem, there's no tangential component of the velocity, and the velocity in the ghost cell is $u^{\rm g} = - u^i + 2 u_{\rm wall}$. For a solid wall at rest, $\left( \rho^{\rm g}, m^{\rm g} \right) = \left( \rho_i, -m_i \right)$.
The solution of the Riemann problem between these two states, see [Fluid Mechanics: Compressible Fluid Mechanics: Riemann problem: P-system](https://basics2022.github.io/bbooks-fluid-mechanics/ch/compressible/riemann-problem-psys.html#compressible-riemann-problem-psys) is either an **expansion-expansion** (if $u_i \lt 0$) or a **shock-shock** (if $u_i \gt 0$), producing the boundary state for $z = 0$, local coordinate of the interface, equal to the intermediate state, 

$$(\rho^\partial, m^\partial) = (\rho^\partial, 0)$$

with

$$\rho^\partial = \left\{ \begin{aligned} & \rho_i \left( \frac{u^i}{a} + \sqrt{ \left( \frac{u^i}{a} \right)^2 + 4} \right)^2 && , \ \text{S-S} \\ & \rho^i \exp\left( \frac{u^i}{a} \right) && , \ \text{E-E} \end{aligned}\right.$$

```{dropdown} Details S-S

The jump condition across the first wave, after defining non-dimensional variables $\frac{u^i}{a} \to u$, $\frac{\rho^\partial}{\rho^i} \to \rho^\delta$, reads

$$u = \sqrt{\rho^\partial} - \frac{1}{\sqrt{\rho^\partial}} \ ,$$

produces the second degree equation,

$$\left( \sqrt{\rho^\partial} \right)^2 - u \sqrt{\rho^\partial} - 1 = 0 \ ,$$

whose solution is

$$\left(\sqrt{\rho^\partial}\right)_{1,2} = \frac{1}{2} \left( u \mp \sqrt{ u^2 + 4 } \right) \ . $$

The non-negative solution is the only feasible solution, and the density at the boundary becomes

$$\rho^\partial = \frac{2 u^2 + 4 + 2 u \sqrt{u^2 +4}}{4} \ ,$$

and for small $u$, $\rho^\partial = 1 + u + o(u)$, since $\sqrt{4+u^2} = 2 + \left.\frac{2 u}{2 \sqrt{u^2+4}}\right|_{u=0} u + o(u)$. Thus the polynomial approximation of the density in the intermediate state reads

$$\rho^\delta = \rho^i \left( 1 + \frac{u^i}{a} \right) \ ,$$

and thus is consistent with the boundary state evaluated with a first-order imlicit integration along the characteristics, {eq}`eq:hyperbolic:bc:p-sys:wall:ie`.

```

```{dropdown} Details E-E
:open:

The jump condition across the first wave reads 

$$u = a \ln \frac{\rho^\partial}{\rho} \ ,$$

so that the solution for the density in the intermediate state of the Riemann solver (and thus, the boundary state) is

$$\rho^\partial = \rho \exp\left( \frac{u}{a} \right) \ ,$$

that is consistent with the **exact solution** {eq}`eq:hyperbolic:bc:p-sys:wall:exact` of the prolem, using characteristics.

**Remark.** The characteristic method provides the same exact solution as the Riemann problem when the solution is continuous (besides the initial state at most), with two rarefaction waves connecting three states, while it fails to exactly represent a solution where shocks occur: this is not surprising, since the characteristic method finds a solution of the differential equations, and so it needs the differential equations to hold. If a shock occurs, variables are not continuous and thus not differentiable across it, and thus differential equations fail. If shocks are **weak**, characteristic method can provide an approximate solution, as show in the box **Details S-S** with the polynomial expansion of the exact solution in terms of powers of $\tfrac{u}{a}$.


```

````

##### Inflow/outflow

Always talking about the right boundary of the domain. Generalization immediately follows using normal component of the velocity, positive if pointing outwards.

**Supersonic inflow** $u \lt 0$, with $\lambda_{1,2} \lt 0$, i.e. $u \lt -a$. Two families of characteristics entering the domain.

**Subsonic inflow** $u \lt 0$, with $\lambda_{1} \lt 0$, $\lambda_2 \gt 0$, i.e. $0 \gt u \gt -a$. One family of characteristics entering and one leaving the domain.

**Subsonic outflow** $u \gt 0$, with $\lambda_{1} \lt 0$, $\lambda_2 \gt 0$, i.e. $0 \lt u \lt a$. One family of characteristics entering and one leaving the domain.

**Supersonic outflow** $u \gt 0$, with $\lambda_{1} \gt 0$, $\lambda_2 \gt 0$, i.e. $u \gt a$. Two families of characteristics leaving the domain.

```{dropdown} Implementation using ghost cell in FVM
:open:


```


