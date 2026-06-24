# Klein-Gordon-Field-Simulation

A scientific visualization project that simulates the evolution of a 2D Klein-Gordon scalar field using Fourier spectral methods.

The simulation begins with a Gaussian pulse and evolves it through time according to the relativistic Klein-Gordon equation.

---

## Features

- 2D Scalar Field Evolution
- Fourier Spectral Solver
- Klein-Gordon Dynamics
- Real-Time Visualization
- Contour Mapping
- Gradient Vector Field
- Dark Theme Support
- Scientific Plotting
- Energy Distribution Visualization
- Research-Style Graphics

---

## Mathematical Background

The simulation solves the Klein-Gordon equation:

∂²φ/∂t² = ∇²φ − m²φ

where:

- φ = scalar field
- m = field mass
- ∇² = Laplacian operator

The field is evolved in Fourier space using the exact dispersion relation:

ω = √(kₓ² + kᵧ² + m²)

---

## Technologies Used

- Python
- NumPy
- SciPy
- Matplotlib
