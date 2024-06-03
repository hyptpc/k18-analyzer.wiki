## HDPRM

HDPRM parameters are used to convert ADC and TDC to DeltaE and Time, respectively.
DeltaE is in units of MIP and Time is in nanoseconds.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
1       0       0       1       0       1232344.4109631162      -0.000939002
1       0       1       1       0       1234029.0286881467      -0.000939002
```

First, from the ADC, the characteristic quantities in the ADC are the pedestal and MIP-equivalent gain.

These are the parameters p0 (pedestal channel) and p1 (MIP channel), and are prepared for each counter, segment and UD in HDPRM.
