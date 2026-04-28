## Overview
The HypTPC uses a discrete TPC sampling clock to record timing information for charge signals. However, the phase of this sampling clock is not perfectly stable and can vary between TPC initializations.

These phase variations introduce systematic distortions in the recorded timing, which propagate into the reconstructed spatial coordinates. As a result, periodic shifts appear in the reconstructed position, particularly visible in the y residual.

This effect manifests as a step-like structure in the residual versus clock time distribution. If left uncorrected, it introduces systematic bias and degrades the calibration accuracy.

## Correction Method ##

First get CoBo TDC data, normally it distributed as flat.

Oscilloscope picture
Raw TDC dist

To remove this distortion, the clock phase shift is modeled as a smooth function of the clock time and subtracted from the raw clock value.

The corrected clock time is defined as:

$$
T_{\mathrm{clock}}^{\mathrm{corrected}} = T_{\mathrm{clock}} - p_0 \cdot \mathrm{Freq}\left(\frac{T_{\mathrm{clock}} - p_1}{p_2}\right)
$$
