Previous is [[HDPRM]].

HDPHC parameters are used for slewing correction using DeltaE and Time. In K1.8 we call Pulse Height Correction.
The first six columns are keys. The correction function changes depending on the `Type`.
`Type=0` is used when no correction is made, and `Type=1` is usually used when correction is made.
In that case, `nParam` is fixed to 3 and the correction function is as follows.

$$CTime = Time - p0/\sqrt{\mathrm{abs}(DeltaE - p1)} + p2$$

```sh
#CId    PlId    SegId   UorD    Type    nParam  p0      p1      p2
1       0       0       0       1       3       4.78096004721321        -0.28327748297254396    4.36047172551987
1       0       1       0       1       3       5.078273178014267       -0.12750662567490745    4.932970299368273
```

$$$$

The figure on the right below is an example of fitting to determine the correction function.
Here, TProfile is created in the range of $\pm 4$ ns and fitted with it. See the macro `hodoscope-t0-phc.py` for how to do this.
Do not Fit TH2 directly.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Cor.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Cor_HDPHC.png" width="45%"/>

$$$$

See the CBTOF histogram to check the correlation is corrected.
A “C” at the beginning of CTime and CBTOF means that the slewing correction has been completed.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Cor.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_CCor.png" width="45%"/>

$$$$

Slewing correction using DeltaE is completed by doing this for both BHT and T0.
Finally, check CBTOF.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_CBtof0_deT0.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_CBtof0_deBtof0.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_CBtof0.png" width="45%"/>

$$$$

Similarly, the flight time between T0 and CVC is called Forward Time Of Flight, FTOF.
Parameters are also created for CVC to confirm FTOF.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_CFtof0.png" width="45%"/>
