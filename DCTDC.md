General information is [[DCTracking]].

DCTDC parameters are used to convert TDC to DriftTime in nanoseconds.
The first three columns are keys.

## TDC to DriftTime

In drift chambers, the TDC does not have a sharp peak as in the hodoscope
because the drift time varies depending on the hit position of the particles passing through.

Simply thinking, if the electric field is uniform and the drift velocity of electrons is roughly constant,
the TDC distribution becomes a flat box shape corresponding to the size of the drift cell.
In reality, however, the TDC shape is distorted depending on the detector, gas, and gain.

At the hit time near the wire corresponding to **drift length 0**,
TDC rises clearly, and **this rise time is called T0** of DC.
On the other hand, as the drift length increases,
the drift time becomes ambiguous due to diffusion and electric field distortion,
so the maximum drift time is difficult to determine.

Here, the clearly visible TDC rise time, *T0* is taken as the typical time reference and is treat it as *p0*.
*p1* is fixed, as in HDPRM, since it is the coefficient that converts TDC channel to nanoseconds.

```sh
#Cid    Plid    WireId  p0      p1
101     0       0       1436.6370783684195      -0.8333333333
101     0       1       1436.6370783684195      -0.8333333333
```

The conversion from TDC to *DriftTime* is shown in the following equation.
$$DriftTime = (TDC - p0) \cdot p1 $$
This normalizes the rise time to 0 in nanoseconds.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_DriftTime.png" width="45%"/>

$$$$

One of the fitting functions often used to find the edges of the *T0* is a step function.
Of course, the rise time is distorted by the time resolution, not the exact step.
So it can be assumed to be a sigmoidal function formed by integrating a Gaussian function.
This is known as the error function, and by ROOT we can easily use `TMath::Erf()`, `TMath::Erfc()`, and `TMath::Freq()`.

$$
erf(x) = \frac{2}{\sqrt\pi}\int^{x}_{0}e^{-t^2}dt
$$

The middle of the rise time can be *T0*, but since we do not want to accept too much negative drift time,
it would be better to shift it a little from there, like $2\sigma$.  

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CTDCFit.png" width="45%"/>

## Macros

```sh
$ ./runmanager/run.py runlist/foobar.yml # First, create a root file.
$ ./macro/dctracking-tdc.py runlist/foobar.yml -u
```

$$$$

Next is [[DCDRFT]].