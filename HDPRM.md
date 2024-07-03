General information is [[Hodoscope]].

HDPRM parameters are used to convert ADC and TDC to DeltaE and Time, respectively.
DeltaE is in units of MIP and Time is in nanoseconds.
The first five columns are keys, and the "AorT" field represents 0 for ADC and 1 for TDC.

These, ADC and TDC parameters can be adjusted independently and simultaneously.

## ADC to DeltaE

First, from the ADC, the characteristic quantities in the ADC are the pedestal and MIP-equivalent gain.
These are the parameters p0 (pedestal channel) and p1 (MIP channel), and are prepared for each counter, segment and UD in HDPRM.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
2       0       0       0       0       166.0716710776065       230.6473311641853
2       0       1       0       0       151.3547213355994       202.45557653774193
```

The conversion from ADC to *DeltaE* is shown in the following equation.
$$DeltaE = (ADC - p0) / (p1 - p0)$$
This normalizes the pedestal to 0 and the MIP to 1.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_ADC_HDPRM.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_DeltaE.png" width="45%"/>

## TOT to DeltaE

Only for BHT, *TOT* is used for *DeltaE* instead of ADC.
*TOT* in HodoHit is converted to nanoseconds, and is used to calculate *DeltaE*.
Since there is no pedestal in *TOT*, the p0 should be always set 0.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
1       0       0       0       0       0       9.132001757116548
1       0       1       0       0       0       8.894700797326974
```

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_TOT_HDPRM.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_DeltaE.png" width="45%"/>

## TDC to Time

Secondly, for TDC, the timing of certain particles you want to select is a characteristic quantity.
The scale factor of channels to nanosecond is fixed by the readout circuit.
So there is only one parameter p0 to be adjusted in the analysis.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
1       0       0       1       0       1232344.4109631162      -0.000939002
1       0       1       1       0       1234029.0286881467      -0.000939002
```

The conversion from TDC to *Time* is shown in the following equation.
$$Time = (TDC - p0) \cdot p1$$
This normalizes the peak timing to 0 and the unit to nanoseconds.
Since we use a common-stop TDC, the sign is reversed with p1.  
For HRTDC, p1 is fixed to -0.000939002.
For MHTDC, p1 is fixed to -0.83333333.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_TDC_HDPRM.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Time.png" width="45%"/>

### T0 Offset (Cable Offset)

Subtracting BHT and T0 times and calculating BTOF, the distribution of time difference is not so narrow.
This is due to different offsets for different combinations of BHT and T0 segments. (In K1.8 it is called cable offset.)
It has a plus or minus offset depending on the T0 segment.
For each T0 segment, the offset is given so that the BTOF is zero.
This is a special parameter, `AorT=1` and `UorD=2`, given only for T0,
where p0 is the offset in nanosecond and p1 is fixed at 1.
After this adjustment, again, run Hodoscope.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
2       0       0       1       2       -0.7770496641793613     1.000000
2       0       1       1       2       -0.2424985830878047     1.000000
```

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_seg1_TimeOffset_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_seg2_TimeOffset_Pi.png" width="45%"/>

## Macros

Macros are provided to do the processes above. It is executed as follows with the run list yaml used for analysis as an argument.

```sh
$ python3 macro/hodo-bht-tdc.py runlist/foobar.yml (-u)
```

The histogram figure is placed in the directory of `fig` field in the runlist. The output parameter file is placed in `macro/tmp`. The option `--update, -u` updates the file in param.

In the end, the following is a list of things to do.

```sh
$ ./runmanager/run.py runlist/foobar.yml # First, create a root file.
$ ./macro/hodo-bht-tdc.py runlist/foobar.yml -u
$ ./macro/hodo-bht-tot.py runlist/foobar.yml -u
$ ./macro/hodo-t0-adc.py runlist/foobar.yml -u
$ ./macro/hodo-t0-tdc.py runlist/foobar.yml -u
$ ./runmanager/run.py runlist/foobar.yml # Recreate root file for DeltaE and Time.
$ ./macro/hodo-t0-offset.py runlist/foobar.yml -u
```

Next is [[HDPHC]].