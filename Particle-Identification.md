# TPC dE/dx PID

## Overview

The HypTPC particle identification (PID) uses the measured energy loss (`dE/dx`) and the reconstructed track momentum to distinguish charged particles traversing the P10 gas volume.

Since the ionization energy loss depends on the particle velocity, particles with different masses follow distinct Bethe-Bloch curves in the `dE/dx` versus momentum plane.

The current implementation identifies four particle hypotheses:

```text
electron
pion
kaon
proton
```

by comparing the measured `dE/dx` with the expected response calculated from the Bethe-Bloch parameterization for P10 gas.

## Reconstruction Flow

```text
TPC Track
    │
    ▼
Measured dE/dx
    │
    ▼
Bethe-Bloch Expectation
(e, π, K, p)
    │
    ▼
nσ Calculation
    │
    ▼
Electron Rejection
    │
    ▼
π/p Classification
    │
    ▼
Kaon Selection
    │
    ▼
PID Candidate Assignment
```

## Bethe-Bloch Expectation

For each reconstructed track momentum, the expected mean energy loss is calculated for the electron, pion, kaon, and proton hypotheses using the Bethe-Bloch parameterization for P10 gas.

The measured `dE/dx` is then compared with the expected value for each particle species.

Because particles with different masses have different velocities at the same momentum, they populate distinct bands in the `dE/dx` versus momentum plane.

<div align="center">
<img src="fig/bethe-p10.png" width="70%">
</div>

At low momentum, the separation between particle species is large. As the momentum increases, the bands gradually approach each other and partially overlap, making particle identification more challenging.

## n-Sigma Definition

The consistency between the measured `dE/dx` and a given particle hypothesis is quantified using

$$
n_\sigma=\frac{(dE/dx)_{\mathrm{measured}}-(dE/dx)_{\mathrm{expected}}}{\sigma},
$$

where

- $(dE/dx)_{\mathrm{measured}}$ is the measured TPC energy loss,
- $(dE/dx)_{\mathrm{expected}}$ is the expected value from the Bethe-Bloch parameterization,
- $\sigma$ is the momentum-dependent `dE/dx` resolution.

A value close to

$$
n_\sigma = 0
$$

indicates good agreement with the corresponding particle hypothesis.

## Electron Rejection

Electron candidates are identified before the hadron PID assignment.

Tracks classified as electron-like are removed from the subsequent pion, kaon, and proton PID procedure.

This reduces contamination from low-mass particles in the hadron sample.

## Pion-Proton Separation

The separation between pion and proton Bethe-Bloch bands depends strongly on momentum.

At low momentum, the two bands are well separated. At intermediate momentum, the bands overlap and simple threshold cuts become inefficient.

To quantify the separation, the code calculates the π/p separation power:

$$
\mathrm{Separation\ Power}=\frac{\left|(dE/dx)_\pi-(dE/dx)_p\right|}{\sigma_{\mathrm{avg}}},
$$

where

$$
\sigma_{\mathrm{avg}}=\frac{\sigma_\pi+\sigma_p}{2}.
$$

The separation power therefore measures the distance between the pion and proton bands in units of detector resolution.

## Low-Separation Region

When

```text
Separation Power < 6
```

the pion and proton bands overlap significantly.

In this region, particle candidates are selected using n-sigma windows.

### Pion Candidate

$$
-3 < n_\sigma^\pi < 3
$$

### Proton Candidate

$$
n_\sigma^p > -4
$$

Since both conditions are evaluated independently, a track can satisfy both pion and proton hypotheses simultaneously.

This approach preserves PID efficiency in momentum regions where the detector resolution limits the achievable separation.

## High-Separation Region

When

```text
Separation Power ≥ 6
```

the pion and proton bands are sufficiently separated.

Instead of using overlapping n-sigma windows, a momentum-dependent boundary is constructed between the expected pion and proton Bethe-Bloch curves.

Tracks are classified according to their position relative to this boundary:

```text
Measured dE/dx > Separation Boundary
        ↓
 Proton Candidate

Measured dE/dx < Separation Boundary
        ↓
 Pion Candidate
```

This method provides cleaner pion-proton separation in regions where the two particle bands are clearly distinguishable.

<div align="center">
<img src="fig/pion_proton_separation.png" width="60%">
</div>

## Kaon Selection

Kaon candidates are selected independently from the pion-proton classification.

The kaon hypothesis is accepted when

$$
-3 < n_\sigma^K < 3.
$$

Since the kaon selection is performed independently, a track may simultaneously satisfy multiple particle hypotheses in momentum regions where the Bethe-Bloch bands overlap.

## PID Candidate Assignment

The PID result is stored as a three-bit mask.

| Bit Position | Candidate |
|--------------|------------|
| bit 0 (001) | pion |
| bit 1 (010) | kaon |
| bit 2 (100) | proton |

The final PID value is calculated as

$$
\mathrm{PID}=\mathrm{Pion}+2\times\mathrm{Kaon}+4\times\mathrm{Proton}.
$$

Examples are shown below.

| Binary | Decimal | Meaning |
|---------|---------:|---------|
| 000 | 0 | no PID candidate |
| 001 | 1 | pion |
| 010 | 2 | kaon |
| 011 | 3 | pion + kaon |
| 100 | 4 | proton |
| 101 | 5 | pion + proton |
| 110 | 6 | kaon + proton |
| 111 | 7 | pion + kaon + proton |


## dE/dx vs p/q Distribution

The PID performance can be visualized using the `dE/dx` versus `p/q` distribution.

The expected Bethe-Bloch curves and the corresponding PID selection regions can be overlaid on this distribution. The separation between particle species is largest at low momentum and gradually decreases as the momentum increases.

The PID selection described above is designed to maintain both efficiency and purity across the entire momentum range covered by the HypTPC.
