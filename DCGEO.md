Planes are numbered from upstream (smaller indices) to downstream (larger indices).

## XYZ
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_localz.png" width="50%"/>
</div>

The local coordinate system of the detector is defined as shown below.
| Detector | x|y|z(=0) |
|----------|-------------------------------|------------------------------------|--------------|
| BLC1     | beamline reference|beamline reference|BLC1 center|
| BLC2     | FF   |FF   | FF           |

## TA
The tilted angle parameter **TA** is defined as the rotation angle of the drift chamber wire around the z-axis in the x–y plane.

The angle θ is measured from the positive y-axis to the wire direction in the x–y plane.

<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_ta.png" width="30%"/>
</div>

Convention:

- positive (+) : counterclockwise rotation  
- negative (−) : clockwise rotation  

The rotation is defined following the standard right-handed coordinate system, viewed along the +z direction.

## Definition of wire position
The wire position is calculated using the following relation:

$$
x = (\mathrm{wire - W0}) \times \frac{dX}{dW} + \mathrm{Offset}
$$

where:
- **wire** : wire index  
- **W0** : central wire index  
- **dX/dW** : wire pitch (±t)  
- **Offset** : local position offset

The parameters in this expression are defined as follows:

## dX/dW
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_dwdx.png" width="50%"/>
</div>

The parameter **dX/dW** defines the sense wire pitch and its direction along the x-axis.

As shown in the figure, adjacent wires are equally spaced with a pitch of *t* mm.  
Accordingly, **dX/dW = +t** or **dw/dx = −t**, depending on the wire ordering direction.

- **dX/dW = +t** : the wire number increases with increasing x  
- **dX/dW = −t** : the wire number decreases with increasing x  

In the figure, the red indices (0 → 7) correspond to **dX/dW = +t**,  
while the blue indices (7 → 0) correspond to **dX/dW = −t**.

The x-axis is defined in the positive direction as indicated.

> **Note:**  
> When determining the sign of **dw/dx**, the detector orientation should be considered in its **unrotated (TA = 0)** configuration.  
> If the drift chamber is tilted (e.g., TA = +45°), it should be conceptually rotated back (−45°) to align with the reference coordinate system before checking the wire ordering direction.

## W0
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_w0.png" width="50%"/>
</div>
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_pp.png" width="50%"/>
</div>

In a drift chamber, wires in adjacent layers are not aligned at the same x positions. Instead, they are arranged in a **staggered (offset) configuration**, where each layer is shifted relative to the others, typically by half a wire pitch. The parameter **W0** defines the central wire index of each plane and serves as a reference point for this staggered geometry.  

This staggered configuration can be identified from the hit pattern between paired planes. As shown in the figure, when a hit is observed at wire 15 in plane 0, the corresponding hits in plane 1 appear around wires 15 and 16. This indicates that plane 1 is shifted relative to plane 0 by approximately half a wire pitch.
Accordingly, the central wire positions are defined as:
- plane 0 : **W0 = 15.5**
- plane 1 : **W0 = 16.0**

This choice reflects that plane 0 is located slightly in the +x direction with respect to plane 1. 

The diagonal structure observed in the pair-plane hit correlation reflects this geometric relationship and provides a practical way to verify the relative alignment between wire planes.

## Resolution (Res)
The detector resolution is used as a weight in the track fitting procedure.

In general, each measurement has an uncertainty $\sigma$, and the optimal weighting in a least-squares fit is given by:

$$
w = \frac{1}{\sigma^2}.
$$

This means that layers with better resolution (smaller $\sigma$) contribute more strongly to the fit,  
while layers with worse resolution (larger $\sigma$) have a smaller impact.
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_res.png" width="50%"/>
</div>

In practice, an initial resolution value (e.g., $\sigma = 0.2\ \mathrm{mm}$) is assumed for all layers.  
After performing the track fit, the resolution can be evaluated from the residual(difference between the fitted track position and the measured hit position) distribution.

## Offset (Ofs)
The parameter **Ofs** represents a small positional correction applied to the wire coordinate.

In practice, small misalignments can exist due to detector positioning, construction tolerances, or calibration uncertainties.  
These effects result in a systematic shift in the residual distribution.

To correct for this, the offset is determined using the mean value of the residual distribution.  
If the residual distribution is centered at a non-zero value, it indicates that the assumed wire position is shifted from its true position.

Therefore, the offset is adjusted such that the residual mean becomes zero:

$$
\mathrm{Ofs} \rightarrow \mathrm{Ofs} - \langle \mathrm{residual} \rangle
$$

This correction is typically applied iteratively:
1. perform track fitting  
2. obtain residual distributions for each layer  
3. extract the mean value of the residual  
4. update the offset using the mean shift  
5. repeat until the residual distribution is centered at zero  

This procedure ensures that the wire positions are properly aligned with respect to the track model and minimizes systematic biases in the reconstruction.