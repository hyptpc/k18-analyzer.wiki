General information is [[Hodoscope]].

HDPRM parameters are used to convert ADC and TDC to DeltaE and Time, respectively.
DeltaE is in units of MIP and Time is in nanoseconds.
The first five columns are keys, and the "AorT" field represents 0 for ADC and 1 for TDC.

## ADC to DeltaE

First, from the ADC, the characteristic quantities in the ADC are the pedestal and MIP-equivalent gain.
These are the parameters p0 (pedestal channel) and p1 (MIP channel), and are prepared for each counter, segment and UD in HDPRM.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
2       0       0       0       0       166.0716710776065       230.6473311641853
2       0       1       0       0       151.3547213355994       202.45557653774193
```

The conversion from ADC to DeltaE is shown in the following equation.
$$DeltaE = (ADC - p0) / (p1 - p0)$$
This normalizes the pedestal to 0 and the MIP to 1.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/hdprm-t0-adc.png" width="44%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/hdprm-t0-deltae.png" width="45.7%"/>

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
1       0       0       1       0       1232344.4109631162      -0.000939002
1       0       1       1       0       1234029.0286881467      -0.000939002
```
