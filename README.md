# CFD Analysis of Laminar Flow in a Y-Junction Branched Channel

This repository contains the OpenFOAM simulation setup and results for analyzing steady-state laminar airflow through a symmetric Y-junction. This project was developed as part of the FOSSEE (IIT Bombay) OpenFOAM Case Study screening task.

## Project Overview
The objective of this study is to quantify the pressure loss characteristics across a branched channel at varying Reynolds numbers (Re = 30, 60, 90). Understanding flow splitting and pressure drops in pipe junctions is critical for designing efficient piping networks, HVAC systems, and microfluidic devices.

## Geometry and Numerical Setup
The computational domain is a 2D planar Y-junction modeled using **OpenFOAM 12**.

- **Geometry**:
- Inlet width (D): 0.2 m
- Branch widths: 0.1 m each
- Branching angle: 30 degrees
- Channel lengths: 1.5 m (to ensure fully developed steady-state flow)
- **Fluid Properties** (Air at 30 degrees C):
- Kinematic viscosity (nu): 1.6036 x 10^-5 m^2/s
- Density (rho): 1.1644 kg/m^3
- **Meshing**: Generated natively using `blockMesh`. A rigorous mesh convergence study was conducted to ensure grid independence.
- **Solver**: `incompressibleFluid` (executed via the `foamRun` application).

### Boundary Conditions
- **Inlet**: `fixedValue` velocity corresponding to the target Reynolds number (U = 0.002385 m/s, 0.00477 m/s, and 0.007155 m/s respectively); `zeroGradient` pressure.
- **Outlets**: `fixedValue` kinematic pressure (p = 0); `zeroGradient` velocity.
- **Walls**: `noSlip` condition for velocity.
- **Front/Back**: `empty` to enforce 2D flow.

## Key Findings
### 1. Mesh Convergence
The study established a baseline mesh resolution that balances computational efficiency with accurate resolution of the boundary layer and flow separation zones near the junction apex. Residuals for velocity and pressure were strictly monitored, ensuring convergence below 1e-5.

### 2. Pressure Drop Analysis
The physical pressure drop (Delta P) was extracted using the `surfaceFieldValue` function object. Mass conservation across the inlet and branches was verified using the `patchFlowRate` function.

### 3. K-Factor Calculation
Minor loss coefficients (K-factors) were derived from the extracted pressure data, providing practical, scalable engineering parameters for the 30-degree flow split under laminar conditions.

## Repository Structure
- `0/`, `constant/`, `system/`: Core OpenFOAM case directories.
- `ConvergenceStudy/`: Files and logs related to the mesh refinement study.
- `postProcessing/`: Extracted pressure data and surface field values.
- `Allrun` / `Allclean`: Automation scripts for meshing and running the `foamRun` solver.

## Requirements
- **OpenFOAM 12** (compiled and tested on Pop!_OS)
- **ParaView** for flow field visualization

---
*Author: Hanush P V*
