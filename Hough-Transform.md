## Overview

The Hough transform is used for track finding in the HypTPC.

Instead of fitting all hits directly, the algorithm first searches for track candidates in a transformed parameter space. A track appears as a peak in the Hough accumulator.


## Straight-track Hough Transform
```
HoughTransform::HoughTransFormLineXZ()
HoughTransform::HoughTransFormLineYZ()
```
### Coordinate System
$$
(x_\mathrm{TPC\ linear},y_\mathrm{TPC\ linear},z_\mathrm{TPC\ linear})=(x_\mathrm{FF},y_\mathrm{FF},z_\mathrm{FF}-293.071)
$$


### Line Representation

A straight track is represented by

#### X-Z Projection

$$
x = p_0 + p_2 z
$$

where

- $p_0$ : x intercept
- $p_2$ : slope in the \(x-z\) plane

#### Y-Z Projection

$$
y = p_1 + p_3 z
$$

where

- $p_1$ : y intercept
- $p_3$ : slope in the \(y-z\) plane

The complete three-dimensional track seed is obtained by combining the two projected tracks.

### Normal Form Representation

Although a straight line can be written as

$$
x = p_0 + p_2 z ,
$$

this representation is not suitable for the Hough transform because the slope becomes undefined for vertical tracks.

Instead, the Hough transform uses the normal form

$$
\rho = z\cos\theta + x\sin\theta .
$$

where

- $\rho$ is the perpendicular distance from the origin to the line,
- $\theta$ is the angle of the normal vector with respect to the $z$ axis.

Using $(\rho,\theta)$ allows all straight lines to be represented uniformly, including nearly vertical tracks.

### Hough Parameterization

For a hit position $(z,x)$, the Hough parameters are related by

$$
\rho = z\cos\theta + x\sin\theta .
$$

For each hit, $\theta$ is scanned over the predefined range and the corresponding $\rho$ value is calculated. The resulting $(\rho,\theta)$ pairs are filled into a two-dimensional Hough accumulator implemented as a histogram.

The current implementation uses the following binning:

| Axis | Range | Bins | Bin Width |
|--------|--------|--------|--------|
| $\theta$ | $0^\circ$ – $180^\circ$ | 360 | $0.5^\circ$ |
| $\rho$ | $-720$ – $720$ mm | 720 | $2$ mm |

After all hits are processed, bins with large entries correspond to potential straight-line track candidates.


## Helix-track Hough Transform
### Coordinate System
**HypTPC local coordinate system** described in the [Position Definition](Position-Definition) page