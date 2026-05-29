## Overview

Some pads of the HypTPC show characteristic waveform distortions originating from the GEM support-frame structure.
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/GEM_frame.jpg" width="20%"/>
</div>
As shown in the figure above, mechanical support frames are installed inside the GEM structure to prevent GEM foil sagging.
Pads overlapping to these frame regions exhibit enhanced oscillation and large gate-related baseline fluctuations.
These pads are referred to as noise pads and are treated separately.

Because the waveform shape itself differs from normal pads, including such pads in the representative baseline estimation degrades the fitting quality for the entire event.
The resulting poor baseline correction can later produce fake peaks during hit finding and tracking.

The figure below shows a comparison between a normal pad waveform and a frame-related noise pad waveform.

<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/normal_waveform.png" width="40%"/>
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/noise_waveform.png" width="40%"/>
</div>

* Left: typical signal waveform with stable baseline behavior.
* Right: waveform from a noise pad located near the GEM support-frame region, showing large oscillation and unstable baseline fluctuations.
* Blue: raw waveform
* Red: fitted baseline
* Green: baseline-subtracted waveform

The unstable baseline structure in the noise pad makes the baseline fitting less reliable and can generate artificial peaks after subtraction.
Therefore, dedicated noise-pad identification and masking procedures are applied in the analyzer.

## Noise Pad Selection
### 1. Selection from Hit Pattern

Noise pads are first identified from the hit distributions observed in unbiased run (E72 : run03396).

Typical conditions:

* HS On
* Clock trigger
* Threshold = 0 for all pads

Pads with unusually large hit occupancy compared to neighboring pads are marked as candidates.
