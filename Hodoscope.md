In Hodoscope, the analysis proceeds in the stages of `HodoRawHit`, `HodHit`, and `HodoCluster`,
and these histograms are all recorded for each BeamFlag.

## HodoRawHit

### ADC, TDC, and TOT

`HodoRawHit` has ADC and TDC information for hodoscope.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_ADC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_TDC.png" width="45%"/>

For BHT, Time Over Threshold (TOT) is recorded using the comparator output instead of ADC.
The unit of Raw TOT is also channel.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_RAW_TOT.png" width="45%"/>

### HitPattern, Multiplicity

In HodoRawHit, when TDC is in the range, it means a hit.
*HitPattern* is a distribution of hit segments and *Multiplicity* is the hit multiplicity in a event.
For both *HitPat* and *Multi*, *OR* and *AND* of up/down are prepared. However, coincidence timing is not checked.  
Basically, these are almost the same distribution.
They can be different if there are hot or dead channels.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_HitPat_OR_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_HitPat_AND_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Multi_OR_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Multi_AND_Pi.png" width="45%"/>

## HodoHit

### DeltaE, Time

`HodoHit` has *DeltaE* and *Time* information converted from ADC and TDC using HDPRM parameters.
A hit, i.e., a TDC, is required, and in the case of both-sided readout detector,
the upper and lower coincidence is considered in the segment.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_DeltaE.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Time.png" width="45%"/>

Also for BHT, TDC is converted to Time. TOT is converted from channel to nanosecond, which is further converted to MIP as *DeltaE*.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_Time.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_DeltaE.png" width="45%"/>

In addition, it calculates *MeanTime* and *DeltaE* of the average of up and down.
While arithmetic mean is used for *Time*, geometric mean for *DeltaE*.
This is to cancel out the effect of light attenuation depending on the distance of light transmission.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0M_DeltaE.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0M_Time.png" width="45%"/>

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHTM_DeltaE.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHTM_Time.png" width="45%"/>


### HitPattern, Multiplicity

Also in HodoHit, there are *HitPat* and *Multi*.
The coincidence of up/down is taken into account.
In UserHodoscope, no cut is applied for *Time* and *DeltaE*.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Hit_HitPat_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Hit_Multi_Pi.png" width="45%"/>

## Parameter tuning

First step is [[HDPRM]].