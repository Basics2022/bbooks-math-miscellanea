(pde:fem)=
# Finite Element Method

```{dropdown} Foundations of FEM
:open:

* Strong and weak formulation of PDEs
* [Function spaces and well-posedness of the weak formulation of the problem](pde:function-spaces-and-well-posedness)
* Galerkin projection and FE method
* FEM blueprint

**First example.**

* [Poisson problem in 1-dimensional domain](pde:fem:poisson-1d)

```


```{dropdown} [**PDEs in multi-dimensional domains**](pde:fem:nd:introduction)
:open:

* Examples of linear problems:
  * [Poisson](pde:fem:nd:poisson)
  * [Unsteady diffusion equation](pdf:fem:nd:diffusion-unsteady)
  * Diffusion-advection-reaction problem

* [Stokes and Navier-Stokes problems](pde:fem:stokes-navier-stokes:intro):
  * Stokes problem (linear, vector, with incompressibility constraint as an algebraic constraint; last step towards Navier-Stokes equations, that introduce non-linearity through the convection term)
  * Navier-Stokes problem

* Other problems:
  * Boussinesq equations
  * Navier-Cauchy equations of linear elasticity

* Limits of FEM for hyperbolic equations and conservation laws
  * ...
  * ...

```

```{dropdown} Further examples
:open:

* [Structural mechanics of linear beam structures](https://basics2022.github.io/bbooks-physics-continuum-mechanics/ch/solids/small-displacements-fem-beams.html)
* Examples in [modal and non-modal linear stability analyses](system-theory:modal-non-modal-stability) of steady incompressible flows:
  * [Incompressible flow around a cylinder](system-theory:modal-non-modal-stability:ns:cylinder)
  * [Incompressible flow on a backward-facing step](system-theory:modal-non-modal-stability:ns:backward-facing-step)

```
