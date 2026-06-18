## Overview
Several coordinate systems are used throughout the analysis. To ensure consistency between the beamline spectrometer, SHS, and HypTPC, all detector positions are converted through a common reference coordinate system.

Unless otherwise stated, all position-related quantities described in this document are expressed in **mm**.

## FF (Global) Coordinate System
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/k18br_schem.png" width="50%"/>
</div>
The primary reference frame used in the E72 analysis is the FF (Focal Frame) coordinate system, which is the standard coordinate definition adopted in the K1.8BR beamline analysis framework.

All detector positions and transport matrices are ultimately defined with respect to this coordinate system.

The FF coordinate system is illustrated by the red axes in the figure.

## SHS Coordinate System
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/e72_k18br_z.png" width="50%"/>
</div>
The Superconducting Hyperon Spectrometer (SHS) coordinate system is defined relative to the FF coordinate system.

The SHS origin is shifted only along the beam direction:

$$
z_{\mathrm{SHS}}=z_{\mathrm{FF}}-150.071~\mathrm{mm}
$$

while the x and y coordinates remain unchanged.

This offset was introduced to place the SHS to the beamline detectors and tracking chambers.

$$
(x_\mathrm{SHS}, y_\mathrm{SHS}, z_\mathrm{SHS}) = (x_\mathrm{FF}, y_\mathrm{FF}, z_\mathrm{FF}-150.071)
$$

## HypTPC Local Coordinate System
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_local_cord.png" width="50%"/>
</div>
The HypTPC origin is defined at the target center.

The SHS coordinate system is located 150.071 mm upstream of the FF coordinate system. In addition, the target center is positioned 143.0 mm upstream of the SHS center along the beam direction.

Therefore, the target center is located

$$
150.071 + 143.0 = 293.071
$$

upstream of the FF origin.

For tracking convenience, the local coordinate system is defined as

$$
(x_\mathrm{TPC}, y_\mathrm{TPC}, z_\mathrm{TPC}) = (-x_\mathrm{FF}, z_\mathrm{FF}-293.071, y_\mathrm{FF})
$$