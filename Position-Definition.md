## Overview
Several coordinate systems are used throughout the analysis. To ensure consistency between the beamline spectrometer, SHS, and HypTPC, all detector positions are converted through a common reference coordinate system.

## FF (Global) System
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/k18br_schem.png" width="50%"/>
</div>
The primary reference frame used in the E72 analysis is the FF (Focal Frame) coordinate system, which is the standard coordinate definition adopted in the K1.8BR beamline analysis framework.

All detector positions and transport matrices are ultimately defined with respect to this coordinate system.

The FF coordinate system is illustrated by the red axes in the figure.

## SHS Coordinate System
The Superconducting Hyperon Spectrometer (SHS) coordinate system is defined relative to the FF coordinate system.

The SHS origin is shifted only along the beam direction:
```
z_{\mathrm{SHS}}=z_{\mathrm{FF}}-150.071~\mathrm{mm}
```
while the x and y coordinates remain unchanged.


<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_local_cord.png" width="50%"/>
</div>