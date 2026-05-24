## Overview

Due to pad-by-pad gain variations in the TPC, the raw energy deposition (de) differs even for identical physical signals.
To equalize the detector response, a gain calibration is applied to each pad using calibration parameters obtained from beam-through and HTOF Calibration runs. 

The calibrated energy deposition (cde) is defined as:

$$\mathrm{cde = (de - offset) \times gain}$$

where:

* de : raw energy deposition
* offset : pedestal/offset correction parameter (set to 0 from the E72 experiment onward)
* gain : pad-wise gain correction factor
* cde : calibrated energy deposition

## Calibration Procedure

### 1. Beam-through Run Analysis
The calibration procedure starts from the beam-through runs because relatively clean pion beam tracks can be identified even with preliminary or not-yet-optimized parameter settings. This allows stable extraction of initial good-hit information and preliminary pad gain distributions before performing the full gain calibration procedure.

In this study, a 1 GeV/c pion beam, HS-On, beam-trigger run was used (E72: run02489).

The USER parameters used for the initial selection are listed below.

|parameter | value|
|-|-|
|MinDeTPC| 20|
|MinCDeTPC| 20|
|MinLayerTPC| 5 | |

Since this calibration step is intended for gain calibration rather than strict physics-event selection, the de-related cuts were intentionally kept as low as possible. Applying overly strong de cuts can introduce an artificial threshold effect in the gain distribution and distort the MPV estimation.

The MinLayerTPC parameter was set to 5, which corresponds to the maximum expected layer multiplicity for tracks originating from the target and traveling toward the upstream side. This condition helps suppress abnormal noise-like events while still maintaining good efficiency for backward-going tracks.

The following quantities were checked

**Cluster size**

**Y Hit position**

**track-to-pad angle ($\alpha$)**




