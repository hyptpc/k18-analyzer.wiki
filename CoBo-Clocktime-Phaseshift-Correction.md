## Overview
The HypTPC uses a discrete TPC sampling clock to record timing information for charge signals. However, the phase of this sampling clock is not perfectly stable and can vary between TPC initializations.

These phase variations introduce systematic distortions in the recorded timing, which propagate into the reconstructed spatial coordinates. As a result, periodic shifts appear in the reconstructed position, particularly visible in the y residual.

This effect manifests as a step-like structure in the residual versus clock time distribution: above a certain clock time the signal is recorded one sampling period (80 ns) later, which shifts y by 80 ns x 0.055 mm/ns = 4.4 mm. If left uncorrected, it introduces systematic bias and degrades the calibration accuracy.

### ⚠️ Note on Calibration Data Selection

The calibration uses the beam track measured by BcOut (BLC2) as the reference for the TPC y position, so the TPC hits along the beam are needed. Beam-through runs give the cleanest sample; in E72 the beam tracks of the physics runs (DstTPCHitBcOutTracking, about 200k events per run) are used, one fit per TPC initialization.

## CoBo-wise Parameter Setting ##

The clock phase parameters are determined:
- only at the time of TPC initialization
- independently for each CoBo module

Since the timing is shared within a CoBo, a single set of parameters is applied to all channels belonging to that CoBo.

To extract the timing reference for each CoBo, we use the MHTDC from the first AsAd unit of each CoBo:
| CoBo ID | AsAd Units        | Selected AsAd |
|--------|------------------|---------------|
| CoBo 0 | 0, 1, 2, 3        | 0             |
| CoBo 1 | 4, 5, 6, 7        | 4             |
| CoBo 2 | 8, 9, 10, 11      | 8             |
| CoBo 3 | 12, 13, 14, 15    | 12            |
| CoBo 4 | 16, 17, 18, 19    | 16            |
| CoBo 5 | 20, 21, 22, 23    | 20            |
| CoBo 6 | 24, 25, 26, 27    | 24            |
| CoBo 7 | 28, 29, 30       | 28            |


## Process ##
### CoBo Clock Time
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_rawsignal.png" width="80%"/>
</div>
As observed on the oscilloscope, the CoBo clock signal appears as a periodic LVDS waveform at the AsAd level. The signal is recorded by the MultiHit TDC, and only the earliest TDC hit is selected for the timing analysis. When this signal is recorded as TDC, the sampled timing values are distributed uniformly over one clock period, resulting in a flat distribution.
This flat distribution reflects the random phase between the sampling clock and the trigger across events.


<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_rawtdc.png" width="50%"/>
</div>

Next, the TDC values are converted into time using the _**HDPRM**_ parameters, where the center of the flat distribution is aligned to zero.

```
#COBO
#detector ID     CoBo ID                   center offset   HUL TDC → time conversion parameter
11           0       0       1       0       1.575e+06       -9.765625e-04
11           0       1       1       0       1.575e+06       -9.765625e-04
11           0       2       1       0       1.575e+06       -9.765625e-04
11           0       3       1       0       1.575e+06       -9.765625e-04
11           0       4       1       0       1.575e+06       -9.765625e-04
11           0       5       1       0       1.575e+06       -9.765625e-04
11           0       6       1       0       1.575e+06       -9.765625e-04
11           0       7       1       0       1.575e+06       -9.765625e-04
```
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_clk_time.png" width="50%"/>
</div>
The TPC sampling clock operates at 12.5 MHz, corresponding to a time bin width of 80 ns. Therefore, the converted time values are effectively discretized within this time scale.


### TPC Y

To evaluate the clock-related distortion, the corrected time is compared with the residual in the y direction. The y residual is defined as the difference between the reconstructed TPC hit position and the reference track position obtained from BcOut (BLC2) local tracking.


To obtain the y position in the TPC, the timing of the signal peak is first identified from the waveform, and the corresponding time bucket is defined as tTpc. 
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_tTpc.png" width="40%"/>
</div>
This time bucket is then converted into the corrected time (ct) using the relation:

$$
\mathrm{ct} = (\mathrm{tTpc} - p_0) × p_1
$$

where these parameters are defined in the _**TPCPRM**_ configuration under the TPC TDC section.

Each time bucket corresponds to 80 ns, determined by the 12.5 MHz TPC sampling clock, and therefore $p_1$ is set to 80. The offset parameter $p_0$ defines the approximate center of the time distribution and is set to 84.00 based on the E42 configuration. Since a more precise calibration is applied at a later stage, this value is used as an initial offset.


```
########################################
# TPC TDC : ct = (t-p0)*p1             #
########################################
0       0       1       84.00   80
0       1       1       84.00   80
0       2       1       84.00   80
0       3       1       84.00   80
0       4       1       84.00   80
0       5       1       84.00   80
...
```

Next the y position is then calculated using the following relation:

$$
y = (\mathrm{ct} - p_0) \times p_1
$$

where $p_0$ is the offset used to align the center of the peak distribution to zero, and $p_1$ corresponds to the HypTPC drift velocity, $v_{\mathrm{drift}} = 0.055\ \mathrm{mm/ns}$. These parameters are defined in the _**TPCPRM**_ configuration under the TPC y section. The value below is the starting point; in the final parameters $p_0$ is set per pad by the y calibration.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_ct_p0.png" width="50%"/>
</div>

```
########################################
# TPC Y : y = (ct-p0)*p1               #
########################################
0       0       2       -1236.363636    0.055000
0       1       2       -1236.363636    0.055000
0       2       2       -1236.363636    0.055000
0       3       2       -1236.363636    0.055000
0       4       2       -1236.363636    0.055000
0       5       2       -1236.363636    0.055000
0       6       2       -1236.363636    0.055000
...
```

Using this estimated y position, the residual is defined with respect to the y position obtained from BLC2 tracking. This procedure provides a first-order estimation of the residual, which is sufficient for evaluating clock-related distortions before applying a more precise calibration.

### Correction

The residual y versus the raw CoBo clock time shows one step per CoBo (page 2 of the fit PDF; black points = peak of the residual in each clock slice, red = step fit):

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_raw_fit.png" width="100%"/>
</div>

The analyzer adds the clock time and the step correction to the corrected time of every hit:

$$
\mathrm{ct} \rightarrow \mathrm{ct} + T_{\mathrm{clock}} + p_0 \cdot \mathrm{Freq}\left(\frac{T_{\mathrm{clock}} - p_1}{p_2}\right)
$$

- $p_0 = -80$ ns (fixed): one TPC sampling period (12.5 MHz). Hits with a clock time above $p_1$ were recorded one time bucket late, so 80 ns is subtracted. This is the 4.4 mm step of the residual.
- $p_1$: clock time of the step [ns]. **This is the only fitted parameter**, one value per CoBo and per TPC initialization.
- $p_2 = 0.01$ ns (fixed): the step is sharp.

$\mathrm{Freq}(x)$ is the cumulative distribution function of the standard normal distribution:

$$
\mathrm{Freq}(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-t^2/2} dt
$$

$p_1$ is obtained with [`cobo-clock.cc`](https://github.com/haeing/e72-calibration/blob/main/cobo-phase/cobo-clock.cc): the peak of the residual y in each clock slice of `TPCHit_ResY_vs_ClockTime_CoBo<c>_RawClock` is fitted with $a \cdot \mathrm{Freq}((T_{\mathrm{clock}} - p_1)/p_2) + b$ (the fitted step $a$ is about 4.4 mm, consistent with the fixed $p_0$). After the correction the residual is flat over the clock time (page 3, `TPCHit_ResY_vs_ClockTime_CoBo<c>`):

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_after_fit.png" width="100%"/>
</div>

The parameters are in the _**TPCPRM**_ Coboparameter section (example: 2025 Nov initialization I5, runs 2447-2468):

```
########################################
# Coboparameter                        #
# no parameter corresponds to be 50.   #
########################################
#Cobo   dummy   ATY     p0      p1     p2
0       0       3       -80     19.62084395     0.01000000
1       0       3       -80     18.82458509     0.01000000
2       0       3       -80     18.62193640     0.01000000
3       0       3       -80     -30.62884829    0.01000000
4       0       3       -80     -11.81180552    0.01000000
5       0       3       -80     18.02216065     0.01000000
6       0       3       -80     17.42333373     0.01000000
7       0       3       -80     18.62246189     0.01000000
```

$p_1$ can be anywhere in the 80 ns clock window (a negative value means the step is in the lower half). After this correction the y offset of each CoBo is set by the y calibration (TPC y section).

### Notes
- **CoBo 0 two-state mixing**: the CoBo 0 step is at about 11 ns or about 21 ns event by event (2026 Nov: 13.7 / 23.5 ns), with a share that changes with the time of day. One $p_1$ per run cannot correct both; the larger state is used and the rest remains as a step of about 1-2 mm in layers 0-3.
- $p_1$ of every initialization: [[Physics Run Calibration]]. Fit PDFs of all runs (page 1 values, page 2 raw clock + fit, page 3 after the correction), DSTs and macros: [e72-calibration/cobo-phase](https://github.com/haeing/e72-calibration/tree/main/cobo-phase) (`cobo-clock.cc`, `cobo-clock-draw.cc`).
