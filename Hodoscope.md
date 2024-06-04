In Hodoscope, the analysis proceeds in the stages of `HodoRawHit`, `HodHit`, and `HodoCluster`,
and these histograms are all recorded for each BeamFlag.

## HodoRawHit

`HodoRawHit` has ADC and TDC information for hodoscope.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_ADC_seg2U_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_TDC_seg2U_Pi.png" width="45%"/>

For BHT, Time Over Threshold (TOT) is recorded using the comparator output instead of ADC.
The unit of Raw TOT is also channel.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/BHT_TDC_seg30U_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/BHT_TOT_seg30U_Pi.png" width="45%"/>

## HodoHit

`HodoHit` has *DeltaE* and *Time* information converted from ADC and TDC using HDPRM parameters.
A hit, i.e., a TDC, is required, and in the case of both-sided readout detector,
the upper and lower coincidence is considered in the segment.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Hit_DeltaE_seg2U_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Hit_Time_seg2U_Pi.png" width="45%"/>

Also for BHT, TDC is converted to Time. TOT is converted from channel to nanosecond, which is further converted to MIP as *DeltaE*.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/BHT_Hit_Time_seg30U_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/BHT_Hit_TOT_seg30U_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/BHT_Hit_DeltaE_seg30U_Pi.png" width="45%"/>

In addition, it calculates *MeanTime* and *DeltaE* of the average of up and down.
While arithmetic mean is used for *Time*, geometric mean for *DeltaE*.
This is to cancel out the effect of light attenuation depending on the distance of light transmission.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Hit_DeltaE_seg2_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Hit_MeanTime_seg2_Pi.png" width="45%"/>

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/BHT_Hit_MeanTime_seg30_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/BHT_Hit_DeltaE_seg30_Pi.png" width="45%"/>
