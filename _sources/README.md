# Math miscellanea

Main page: https://basics2022.github.io/bbooks-math-miscellanea/intro.html

Quite a practical approach to miscallaneous topics:
* differential geometry
* introduction to tensor algebra and calculus
* complex calculus
* calculus of variations
* ODEs
* System and control theory
* PDEs, with analytical and numerical methods:
  * balance equations and FVM
  * projection and FEM
  * Green's function method and BEM
* RL
* ...




## Install personal libraries

Add the pyproject.toml, and run the last line to build the personal libraries

> python3.11 -m pip install --user wheel
> python3.11 -m pip install --no-build-isolation --user -e .

For using the last updates of the libraries from a notebook, add these two lines at the begiinning of the notebook

> %load_ext autoreload
> %autoreload 2
