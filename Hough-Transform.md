## Overview

The Hough transform is used for track finding in the HypTPC.

Instead of fitting all hits directly, the algorithm first searches for track candidates in a transformed parameter space. A track appears as a peak in the Hough accumulator.


## Straight-track Hough Transform
```
TPCTrackSearch::HighMomHelixTrackSearch()
├── HoughTransform::HoughTransFormLineXZ()
├── HoughTransform::HoughTransFormLineYZ()
└── HoughTransform::HoughTransformLineYX()
```
### Reconstruction Flow

```text
TPC Hits
   │
   ▼
HoughTransformLineXZ()
   │
   ▼
Determine p₀, p₂
   │
   ▼
Hit Association
(d < MaxHoughWindowY)
   │
   ├───────────────┐
   │               │
   ▼               ▼
|p₂| < 1      |p₂| ≥ 1
   │               │
   ▼               ▼
HoughLineYZ()  HoughLineYX()
   │               │
   └───────┬───────┘
           ▼
     p₁, p₃
           │
           ▼
  TPCLocalTrack
```

The straight-track search consists of two consecutive Hough transforms. First, the track candidate is identified in the $x-z$ projection. The resulting track parameters are then used to select compatible hits before performing a second Hough transform in either the $y-z$ or $y-x$ projection. The final straight-track seed is represented by the parameters $(p_0,p_1,p_2,p_3)$.

### Coordinate System

$$
(x_\mathrm{TPC\ linear},y_\mathrm{TPC\ linear},z_\mathrm{TPC\ linear})
=
(x_\mathrm{FF},y_\mathrm{FF},z_\mathrm{FF}-293.071)
$$

### X-Z Hough Transform

A straight track in the $x-z$ projection is represented as

$$
x = p_0 + p_2 z .
$$

where

- $p_0$ : x intercept
- $p_2$ : slope in the $x-z$ plane

Although a straight line can be written in the slope-intercept form, this representation is not suitable for the Hough transform because the slope becomes undefined for vertical tracks.

Instead, the Hough transform uses the normal form

$$
\rho = z\cos\theta + x\sin\theta .
$$

where

- $\rho$ is the perpendicular distance from the origin to the line,
- $\theta$ is the angle of the normal vector with respect to the $z$ axis.

Using $(\rho,\theta)$ allows all straight lines to be represented uniformly, including nearly vertical tracks.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/hough_xz_example.png" width="70%"/>
</div>

For each hit position $(z,x)$, $\theta$ is scanned over the predefined range and the corresponding $\rho$ value is calculated. The resulting $(\rho,\theta)$ pairs are filled into the Hough accumulator. A single hit produces a sinusoidal curve in Hough space. Hits belonging to the same physical track generate curves intersecting at a common point, which appears as a local maximum in the accumulator.

The current implementation uses the following binning:

| Axis | Range | Bins | Bin Width |
|--------|--------|--------|--------|
| $\theta$ | $0^\circ$ – $180^\circ$ | 360 | $0.5^\circ$ |
| $\rho$ | $-720$ – $720$ mm | 720 | $2$ mm |

The bin with the largest number of votes is selected as the X-Z track candidate and converted back to

$$
x = p_0 + p_2 z .
$$

### Hit Association

After the X-Z candidate is found, only hits located close to the candidate track are used in the second Hough transform.

The distance between a hit $(z_i,x_i)$ and the candidate line is evaluated as

$$
d_i =
\left|
p_2 z_i - x_i + p_0
\right| .
$$

Hits satisfying

$$
d_i < \mathrm{MaxHoughWindowY}
$$

are selected.

The parameter $\mathrm{MaxHoughWindowY}$ controls the hit-association window used before performing the second Hough transform. This requirement suppresses accidental contributions from neighboring tracks and detector noise and reduces the number of hits considered in the subsequent Y-Z or Y-X Hough transform.

### Selection of the Second Projection

The choice of the second projection is determined by the slope obtained from the X-Z Hough transform.

- $|p_2| < 1$ : Y-Z projection
- $|p_2| \ge 1$ : Y-X projection

This selection avoids numerical instability when the track becomes nearly vertical in the $y-z$ plane.

### Y-Z Hough Transform

For tracks satisfying

$$
|p_2| < 1 ,
$$

the second Hough transform is performed in the $y-z$ projection.

The track is represented as

$$
y = p_1 + p_3 z .
$$

The Hough transformation is performed using

$$
\rho = z\cos\theta + y\sin\theta .
$$

The accumulator uses the same binning as the X-Z transform. The Hough peak is converted back to the parameters $(p_1,p_3)$.

## Y-X Hough Transform

For tracks satisfying

$$
|p_2| \ge 1 ,
$$

the second Hough transform is performed in the $y-x$ projection.

The track is represented as

$$
y = p_1 + p_3 x .
$$

The Hough transformation is performed using

$$
\rho = x\cos\theta + y\sin\theta .
$$

The accumulator uses the same binning as the X-Z transform.

After the Hough peak is found, the parameters are recovered as

$$
p_1 = \frac{\rho}{\sin\theta},
$$

$$
p_3 = -\frac{\cos\theta}{\sin\theta}.
$$

## Final Track Parameters

The Hough parameters $(\rho,\theta)$ are used only for track candidate identification. After the candidate is found, the selected hits are refitted in the original coordinate space.

The final straight-track seed is represented by

$$
x = p_0 + p_2 z ,
$$

$$
y = p_1 + p_3 z
\qquad
(|p_2|<1),
$$

$$
y = p_1 + p_3 x
\qquad
(|p_2|\ge1).
$$

These parameters are stored in `TPCLocalTrack` and are used in the subsequent tracking procedure.

## Helix-track Hough Transform
### Coordinate System
**HypTPC local coordinate system** described in the [Position Definition](Position-Definition) page