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

## For Wire position determination
The wire position is calculated using the following relation:

\[
x = (wire - W0) \times \frac{dw}{dx} + \mathrm{offset}
\]

where:
- **wire** : wire index  
- **W0** : central wire index  
- **dw/dx** : wire pitch (±t)  
- **offset** : global position offset

## dw/dx
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_dwdx.png" width="50%"/>
</div>

The parameter **dw/dx** defines the sense wire pitch and its direction along the x-axis.

As shown in the figure, adjacent wires are equally spaced with a pitch of *t* mm.  
Accordingly, **dw/dx = +t** or **dw/dx = −t**, depending on the wire ordering direction.

- **dw/dx = +t** : the wire number increases with increasing x  
- **dw/dx = −t** : the wire number decreases with increasing x  

In the figure, the red indices (0 → 7) correspond to **dw/dx = +t**,  
while the blue indices (7 → 0) correspond to **dw/dx = −t**.

The x-axis is defined in the positive direction as indicated.

> **Note:**  
> When determining the sign of **dw/dx**, the detector orientation should be considered in its **unrotated (TA = 0)** configuration.  
> If the drift chamber is tilted (e.g., TA = +45°), it should be conceptually rotated back (−45°) to align with the reference coordinate system before checking the wire ordering direction.

## w0
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_w0.png" width="50%"/>
</div>
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/dcgeo_pp.png" width="50%"/>
</div>

## Res

## Ofs