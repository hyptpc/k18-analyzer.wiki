# Overview

The Hough transform is used for track finding in the HypTPC.

Instead of fitting all hits directly, the algorithm first searches for track candidates in a transformed parameter space. A track appears as a peak in the Hough accumulator.


# Straight-track
```
TPCTrackSearch::HighMomHelixTrackSearch()
├── HoughTransform::HoughTransFormLineXZ()
├── HoughTransform::HoughTransFormLineYZ()
└── HoughTransform::HoughTransformLineYX()
```
## Reconstruction Flow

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

## Coordinate System

$$
(x_\mathrm{TPC\ linear},y_\mathrm{TPC\ linear},z_\mathrm{TPC\ linear})=(x_\mathrm{FF},y_\mathrm{FF},z_\mathrm{FF}-293.071)
$$

## X-Z Hough Transform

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

| Axis | Bins | Range | Bin Width |
|--------|--------|--------|--------|
| $\theta$ | 360 | $0^\circ$ – $180^\circ$ | $0.5^\circ$ |
| $\rho$ | 720 | $-720$ – $720$ mm | $2$ mm |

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

The parameter `MaxHoughWindowY` controls the hit-association window used before performing the second Hough transform. This requirement suppresses accidental contributions from neighboring tracks and detector noise and reduces the number of hits considered in the subsequent Y-Z or Y-X Hough transform.

## Selection of the Second Projection

The choice of the second projection is determined by the slope obtained from the X-Z Hough transform.

- $|p_2| < 1$ : Y-Z projection
- $|p_2| \ge 1$ : Y-X projection

This selection avoids numerical instability when the track becomes nearly vertical in the $y-z$ plane.

## Y-Z Hough Transform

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

# Helix-track
```
TPCTrackSearch::HelixTrackSearch()
├── HoughTransform::HoughTransFormCircleXZ()
├── HoughTransform::HoughTransFormLineYTheta()
├── TPCTrackSearch::MakeHelixTrack()
└── TPCTrackSearch::FitTrack()
```
The helix-track searching is used for charged particles whose trajectories are significantly bent by the magnetic field.

The reconstruction consists of two Hough-transform steps. First, `HoughTransformCircleXZ()` searches for the circular trajectory in the transverse plane. Then, `HoughTransformLineYTheta()` determines the longitudinal motion of the helix using the reconstructed circle parameters.

## Reconstruction Flow

```text
TPC Hits
   │
   ▼
HoughTransformCircleXZ()
   │
   ▼
Determine circle parameters
R, Cx, Cy
   │
   ▼
HoughTransformLineYTheta()
   │
   ▼
Determine longitudinal parameters
Z0, Dz
   │
   ▼
MakeHelixTrack()
   │
   ▼
HoughDistCheck
   │
   ▼
Duplicate Check
   │
   ▼
FitTrack()
```

## Coordinate System

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/helix_axis_def.png" width="75%"/>
</div>

The helix search uses the HypTPC local coordinate system described in the [[Position Definition]] page.

The circular motion in the transverse $x_\mathrm{TPC}$ - $y_\mathrm{TPC}$ plane is parameterized by the circle center $(C_x,C_y)$ and radius $R$. The trajectory is then transformed into the arc-length coordinate $s = R(\phi-\phi_0)$, allowing the helix to be represented as a straight line in the $(s,z_\mathrm{TPC})$ plane.

The upper-left panel shows the transverse circular trajectory, the lower-left panel shows the corresponding $(s,z_\mathrm{TPC})$ projection, and the right panel illustrates the resulting three-dimensional helix trajectory in the HypTPC local coordinate system.

## Circle Hough Transform in $x_\mathrm{TPC}$ - $y_\mathrm{TPC}$ Plane

Charged particles moving in a magnetic field follow a circular trajectory in the transverse plane. The helix search therefore begins by identifying circular track candidates in the $x_\mathrm{TPC}$ - $Y_\mathrm{TPC}$ plane.

The trajectory is described by

$$
(x_\mathrm{TPC}-C_x)^2+(y_\mathrm{TPC}-C_y)^2=R^2,
$$

where

- $C_x$ : circle-center position along the $x_\mathrm{TPC}$ axis
- $C_y$ : circle-center position along the $y_\mathrm{TPC}$ axis
- $R$ : radius of curvature

The radius is related to the particle momentum through the Lorentz force:

$$
R=\frac{p}{0.299792458\ B},
$$

where

- $R$ is expressed in mm,
- $p$ is the particle momentum in MeV/c,
- $B$ is the magnetic field strength in T.

Therefore, the circle Hough transform simultaneously searches for the track curvature and the corresponding momentum.

### Circle Hough Parameterization

The circle Hough space is defined by

$$
(r_d,\theta,p),
$$

where

- $r_d$ : radial offset parameter
- $\theta$ : circle-center angle
- $p$ : momentum hypothesis

The circle center is parameterized as

$$
C_x=(R+r_d)\cos\theta,
$$

$$
C_y=(R+r_d)\sin\theta.
$$

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/hough_circlexz_example.png" width="70%"/>
</div>

The left panel shows hit positions in the $x_\mathrm{TPC}$ - $y_\mathrm{TPC}$ plane together with the circular trajectory. The right panel shows the corresponding Hough curves in the $(\theta,r_d)$ space for a fixed momentum hypothesis. Curves generated from different hits intersect at a common point corresponding to the true circle parameters. In the actual implementation, the search is performed in the three-dimensional Hough space $(r_d,\theta,p)$ with the following binning:

| Axis | Bins | Range | Bin Width |
|------|------|--------|-----------|
| $r_d$ | 110 | $-110$ – $110$ mm | 2 mm |
| $\theta$ | 720 | $-\pi$ – $\pi$ | $0.5^\circ$ |
| $p$ | 900 | $20$ – $1550$ MeV/c | 1.7 MeV/c |


### Circle Equation Check

For each hit and each $(r_d,p)$ hypothesis, the possible circle-center angle $\theta$ is calculated from the circle equation.

Using

$$
C_x=(R+r_d)\cos\theta,
$$

$$
C_y=(R+r_d)\sin\theta,
$$

the circle condition

$$
(x_\mathrm{TPC}-C_x)^2+(y_\mathrm{TPC}-C_y)^2=R^2
$$

can be rewritten as

$$
a\sin\theta+b\cos\theta+c=0,
$$

where

$$
a=2(R+r_d)y_\mathrm{TPC},
$$

$$
b=2(R+r_d)x_\mathrm{TPC},
$$

$$
c=-(r_d^2+2Rr_d+y_\mathrm{TPC}^2+z_\mathrm{TPC}^2).
$$

By defining

$$
r_0=\sqrt{a^2+b^2},
$$

and

$$
\alpha=\mathrm{tan^{-1}}(b/a),
$$

the equation becomes

$$
\sin(\theta+\alpha)=-\frac{c}{r_0}.
$$

Therefore, two possible solutions are obtained:

$$
\theta_1=\sin^{-1}\left(-\frac{c}{r_0}\right)-\alpha,
$$

$$
\theta_2=\pi-\sin^{-1}\left(-\frac{c}{r_0}\right)-\alpha.
$$

Both solutions are normalized to the range $[-\pi,\pi]$.

For each solution, the circle center is reconstructed and the hit-to-center distance is recalculated:

$$
r_\mathrm{rec}=\sqrt{(x_\mathrm{TPC}-C_x)^2+(y_\mathrm{TPC}-C_y)^2}.
$$

Only solutions satisfying

$$
|R-r_\mathrm{rec}|<0.01~\mathrm{mm}
$$

are accepted and filled into the Hough accumulator.

This check ensures that only geometrically valid circle solutions.

After all hits are processed, the bin with the largest number of entries is selected as the circle candidate. The corresponding circle parameters are converted into

```cpp
HelixPar[kHelixR]
HelixPar[kHelixCx]
HelixPar[kHelixCy]
```

which are used in the subsequent longitudinal reconstruction.

## Helix Linearization in the $(s,z_\mathrm{TPC})$ Plane

For each hit, the azimuthal angle around the reconstructed circle center is calculated as

$$
\phi =\mathrm{tan}^{-1}\frac{y_\mathrm{TPC}-C_y}{x_\mathrm{TPC}-C_x}.
$$

The arc-length coordinate along the circle is then defined as

$$
s = R\phi .
$$

The helix trajectory is projected onto the

$$
(s,z_\mathrm{TPC})
$$

plane, where the motion becomes linear:

$$
z_\mathrm{TPC}=Z_0+D_z s.
$$

where

- $Z_0$ : intercept along the $z_\mathrm{TPC}$ axis
- $D_z$ : longitudinal slope of the helix.

### Hit Selection

Before performing the Hough transform, hits are required to be consistent with the circle candidate found in the previous step.

The radial distance from the reconstructed circle center is calculated as

$$
r_\mathrm{cal}=\sqrt{(x_\mathrm{TPC}-C_x)^2+(y_\mathrm{TPC}-C_y)^2}.
$$

Only hits satisfying

$$
|r_\mathrm{cal}-R|<\mathrm{MaxHoughWindow}
$$

are used in the longitudinal reconstruction.

The parameter `MaxHoughWindow` therefore defines the maximum allowed deviation from the reconstructed helix radius.

### Hough Parameterization

The linear relation

$$
z_\mathrm{TPC}=Z_0+D_z s
$$

is transformed into the normal form

$$
\rho=s\cos\theta+z_\mathrm{TPC}\sin\theta .
$$

For each selected hit, $\theta$ is scanned over the predefined range and the corresponding $\rho$ value is calculated.

The resulting $(\rho,\theta)$ pairs are filled into the Hough accumulator with the following binning:

| Axis | Bins | Range | Bin Width |
|------|------|--------|-----------|
| $\theta$ | 1080 | $0^\circ$ – $180^\circ$ | $0.167^\circ$ |
| $\rho$ | 2000 | -5000 – 5000 | 5 mm |

and the bin with the largest number of entries is selected as the track candidate.

### Recovery of Helix Parameters

The Hough maximum provides

$$
(\theta,\rho).
$$

The original line parameters are recovered as

$$
Z_0=\frac{\rho}{\sin\theta},
$$

$$
D_z=-\frac{\cos\theta}{\sin\theta}.
$$

These parameters are stored as

```cpp
HelixPar[kHelixZ0]
HelixPar[kHelixDz]
```

and combined with the circle parameters

```cpp
HelixPar[kHelixR]
HelixPar[kHelixCx]
HelixPar[kHelixCy]
```

obtained from the previous step.


## Track Construction

After the circle and longitudinal Hough transforms are completed, the reconstructed helix parameters are used to build a track candidate.

The reconstructed helix parameters obtained from the circle and longitudinal Hough transforms are used to assign TPC hits to the track candidate.

During this step, the same criteria used in the Hough search are applied once again to confirm the hit assignment. In the $(x_\mathrm{TPC},y_\mathrm{TPC})$ plane, the consistency between each hit and the reconstructed circle is checked using `MaxHoughWindow`.

For the longitudinal projection, the hit position is transformed into the $(s,z_\mathrm{TPC})$ coordinate system using the reconstructed helix parameters. The distance between the hit and the reconstructed straight-line trajectory,

$$
z_\mathrm{TPC}=Z_0+D_zs,
$$

is then evaluated. Only hits within `MaxHoughWindowY` from the line are assigned to the track. To account for the periodic nature of the helix, neighboring turns corresponding to $\pm2\pi$ rotations are also checked during this procedure.

Candidates containing large gaps between neighboring cluster groups are separated when the gap exceeds

```cpp
MaxGapBtwClusters = 100.0 // [mm]
```

This procedure helps to split disconnected cluster groups that may have been merged into a single track candidate during the Hough search.

Possible merged tracks near the target region are also examined and separated before further processing.

Finally, tracks with an excessive number of assigned hits are rejected:

```cpp
ReservedNumOfHits = 32 * 10 = 320
```

This requirement corresponds to approximately ten hits per TPC layer and is intended to suppress candidates formed by noise accumulation or incorrectly reconstructed trajectories.

Only candidates that pass all quality checks are retained for the subsequent helix fitting procedure.

## Duplicate Check

After a valid helix candidate is found, the Hough bins are compared with previously reconstructed candidates.

If the same Hough-space maximum has already been used, the candidate is rejected as a duplicate track.

## Final Track Fitting

The helix candidate obtained from the Hough transforms is refined through an iterative fitting and hit-extension procedure.

Starting from the initial Hough candidate, the track parameters are fitted and nearby unassigned clusters are searched for. Newly associated clusters are added to the track, and the fit is repeated. This process continues until no additional clusters can be assigned or the maximum number of fitting iterations is reached.

During the extension procedure, clusters are added only when they satisfy the track-quality requirements defined by the current helix parameters. The fitting and extension cycle therefore gradually improves the track parameters while increasing the number of associated hits.

The main parameters controlling this procedure are

| Parameter | Description |
|------------|------------|
| `MaxFitSteps` | Maximum number of fit-and-extension iterations |
| `MaxGapBtwClusters` | Maximum allowed gap between neighboring clusters before the track is split |
| `MinNumOfHits` | Minimum number of hits required for a valid track |
| `ReservedNumOfHits` | Maximum allowed number of associated hits (320 by default) |

If a large gap is found between neighboring clusters, the track is split into separate segments using `MaxGapBtwClusters`.

After each fitting step, additional quality checks are performed. Tracks with too few hits are rejected. Tracks containing an excessive number of associated hits are also rejected, since such candidates are typically produced by noise hits or incorrect hit assignments.

The fitting procedure terminates when

- no additional clusters can be attached,
- the maximum number of fitting iterations is reached, or
- the track fails the quality requirements.

Only tracks that satisfy all quality criteria are stored as final track candidates.
