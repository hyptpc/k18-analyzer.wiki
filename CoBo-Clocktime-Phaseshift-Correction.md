## Overview
The HypTPC uses a discrete TPC sampling clock to record timing information for charge signals. However, the phase of this sampling clock is not perfectly stable and can vary between TPC initializations.

These phase variations introduce systematic distortions in the recorded timing, which propagate into the reconstructed spatial coordinates. As a result, periodic shifts appear in the reconstructed position, particularly visible in the y residual.

This effect manifests as a step-like structure in the residual versus clock time distribution. If left uncorrected, it introduces systematic bias and degrades the calibration accuracy.

### ⚠️ Note on Calibration Data Selection

For the calibration of the clock phase parameters, **beam-through data** are strongly recommended.

Since the calibration relies on the correlation between the TPC y position and the external tracking result (e.g., BLC2), it is important to use data where the tracks are not affected by reaction processes. In beam-through conditions, the y distribution is naturally concentrated around the center, providing a clean and stable reference for determining the clock-related offsets.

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

To evaluate the clock-related distortion, the corrected time is compared with the residual in the y direction. The y residual is defined as the difference between the reconstructed TPC hit position and the reference track position obtained from BLC2 local tracking.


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

where $p_0$ is the offset used to align the center of the peak distribution to zero, and $p_1$ corresponds to the HypTPC drift velocity, $v_{\mathrm{drift}} = 0.055\ \mathrm{mm/ns}$. These parameters are defined in the _**TPCPRM**_ configuration under the TPC y section.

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

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_before.png" width="80%"/>
</div>
To remove this distortion, the clock phase shift is modeled as a smooth function of the clock time and subtracted from the raw clock value.

The corrected clock time is defined as:

$$
T_{\mathrm{clock}}^{\mathrm{corrected}} = T_{\mathrm{clock}} + p_0 \cdot \mathrm{Freq}\left(\frac{T_{\mathrm{clock}} - p_1}{p_2}\right)
$$
- $p_0$: amplitude of the clock phase shift
- $p_1$: phase offset
- $p_2$: time scale of the transition

The function $\mathrm{Freq}(x)$ is defined as the cumulative distribution function (CDF) of the standard normal distribution:

$$
\mathrm{Freq}(x) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{x} e^{-t^2/2} dt
$$

This provides a smooth transition that effectively models the step-like timing distortion observed in the data.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cobo_after.png" width="80%"/>
</div>

The clock-time correction parameters are defined in the _**TPCPRM**_ under the Coboparameter section.

```
########################################
# Coboparameter                        #
# no parameter corresponds to be 50.   #
########################################
#Cobo   dummy   ATY     p0      p1     p2
0       0       3       -61.30434985    11.62762980     0.01000000
1       0       3       -78.33907167    19.87646428     0.01000000
2       0       3       -80.14838223    19.87360570     0.01000000
3       0       3       -77.11139682    30.02849794     0.01000000
4       0       3       -79.34908618    9.37314440      0.01000000
5       0       3       -79.74882866    19.12490456     0.01000000
6       0       3       -79.85994530    18.37749322     0.01000000
7       0       3       -80.45233945    19.12555191     0.01000000
```
