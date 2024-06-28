In DCTracking, the analysis proceeds in the stages of `DCRawHit`, `DCHit`, and `DCTracking`,
and these histograms are all recorded for each BeamFlag.

## DCRawHit

### TDC, and TOT

`DCRawHit` has *TDC* and *TOT* information for DCs.
The shape of the TDC distribution may be distorted because it is often noisy.

Example of *TDC* and *TOT*.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1b_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1b_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2a_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2a_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2b_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2b_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC2_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC2_TOT.png" width="45%"/>

$$$$

In the example above, BPC1 is noisy; the *TOT* distribution shows that there are many small *TOT* hits (noise).
To remove this, *TDC* and *TOT* cuts are provided in the analysis.
For simplicity, the *TOT* is treated as a channel in the DC analysis,
and the ranges of the *TDC* and *TOT* are set by channel in UserParam.

The information after the *TOT* cut is named *CTDC* and *CTOT*, respectively.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1b_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1b_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2a_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2a_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2b_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2b_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC2_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC2_CTOT.png" width="45%"/>


### HitPattern, Multiplicity

In DCRawHit, when there is a TDC, it means a hit.
*HitPattern* is a distribution of hit segments and *Multiplicity* is the hit multiplicity in a event.
For both *HitPat* and *Multi*, *CHitPat* and *CMulti* are prepared, which means that the *TDC* and *TOT* cuts are applied.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_HitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Multi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CHitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CMulti.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_HitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Multi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_CHitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_CMulti.png" width="45%"/>

## DCHit

### DriftTime, DriftLength

`DCHit` has *DriftTime* and *DriftLength* information converted from TDC using DCTDC and DCDRFT parameters.
Moire due to binning may be visible.  
*DriftTime* should be just the reverse of *TDC*, and *DriftLength* is expected to have a flat distribution.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_DriftTime.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_DriftLength.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Hit_DriftTime.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Hit_DriftLength.png" width="45%"/>

### HitPattern, Multiplicity

Also in DCHit, there are *HitPat* and *Multi*.
They are almost the same as DCRawHit.
However, there is no “C” histograms, and hit selection is performed by *DriftTime* and *TOT* of UserParam.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_HitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_Multi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Hit_HitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Hit_Multi.png" width="45%"/>

## Parameter tuning

First step is [[DCTDC]].