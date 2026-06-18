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

### Hough Parameterization

For a hit position $(z,x)$, a straight line is represented in the normal form as

$$
\rho = z\cos\theta + x\sin\theta .
$$

For each hit, $\theta$ is scanned over the predefined range, and the corresponding $\rho$ value is calculated using the equation above.

The calculated $(\rho,\theta)$ pairs are accumulated in the Hough space. Repeating this procedure for all hits produces an accumulator map in which track candidates appear as local maxima.

The same procedure is applied to the $y-z$ plane by replacing $x$ with $y$.


## Helix-track Hough Transform
### Coordinate System
**HypTPC local coordinate system** described in the [Position Definition](Position-Definition) page