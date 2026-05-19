## Overview

Due to pad-by-pad gain variations in the TPC, the raw energy deposition (de) differs even for identical physical signals.
To equalize the detector response, a gain calibration is applied to each pad using calibration parameters obtained from beam-through and HTOF Calibration runs. 

The calibrated energy deposition (cde) is defined as:

$$
\mathrm{cde = (de - offset) \times gain}
$$

where:

* de : raw energy deposition
* offset : pedestal/offset correction parameter (Normally 0)
* gain : pad-wise gain correction factor
* cde : calibrated energy deposition