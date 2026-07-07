## De
```
TPCParamMan::CDeltaE()
```
The calibrated energy deposition (cde) is defined as:

$$\mathrm{cde = (de - offset) \times gain}$$

where:

* de : raw energy deposition
* offset : pedestal/offset correction parameter (set to 0 from the E72 experiment onward)
* gain : pad-wise gain correction factor
* cde : calibrated energy deposition

Detailed descriptions of the gain extraction procedure and calibration parameter updates can be found in the [[Gain Calibration]] page.
## Time


## Clock
The corrected clock time is defined as:

$$
T_{\mathrm{clock}}^{\mathrm{corrected}} = T_{\mathrm{clock}} + p_0 \cdot \mathrm{Freq}\left(\frac{T_{\mathrm{clock}} - p_1}{p_2}\right)
$$
- $p_0$: amplitude of the clock phase shift
- $p_1$: phase offset
- $p_2$: time scale of the transition
Detailed desciptions can be found in the [[Cobo Clocktime Phaseshift Correction]] page.

## Dirft Length