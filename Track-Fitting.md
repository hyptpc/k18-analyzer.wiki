## Overview

After a helix-track candidate is found by the [[Track Search (Hough Transform)]], the candidate still contains only approximate track parameters. The Hough parameters are therefore used as initial values for a sequence of numerical fits.

The fitting procedure first stabilizes the transverse circle and longitudinal slope, then performs a full three-dimensional helix fit. The fitted track is subsequently checked for incompatible hits, finalized, and converted into physical quantities such as charge, momentum, path length, and particle-identification information.

The input helix parameters are

$$
(C_x,\ C_y,\ Z_0,\ R,\ D_z),
$$

and the trajectory is represented in the internal helix coordinate system as

$$
\begin{aligned}
x_{TPC} &= C_x + R\cos\theta,\\
y_{TPC} &= C_y + R\sin\theta,\\
z_{TPC} &= Z_0 + D_zR\theta.
\end{aligned}
$$

The longitudinal motion is described as

$$
z_{TPC} = Z_0 + D_z s
$$

where

```math

s = R\theta

```

is the arc length along the fitted circle.
```
                         +y_local
                    Zglobal − ZTARGET
                              ↑
                              │
                    θ = π/2   │
                              │
        θ = π  ───────────────●──────────────  θ = 0
        +Xglobal       circle center (Cx,Cy)       −Xglobal
                              │
                              │
                    θ = −π/2  │
                              ↓
                         −y_local
```

## Function Flow

The standard unconstrained fitting procedure starts from `DoFit(MinHits)`.

```text
TPCLocalTrackHelix::DoFit(MinHits)
│
├── IsGoodForTracking()
│   ├── check number of degrees of freedom
│   ├── reject tracks exceeding ReservedNumOfHits
│   └── require hits from more than one pad
│
├── DoHelixTrackFit()
│   │
│   ├── DeleteNullHit()
│   ├── initialize fitting work arrays and gPar
│   │
│   ├── DoPreFit(gPar)
│   │   ├── DoCircleFit(gPar)
│   │   │   └── CircleFit()
│   │   ├── optional HoughTransformCircleXZ()
│   │   ├── SetParam(gPar)
│   │   ├── CalcHelixTheta()
│   │   ├── optional HoughTransformLineYTheta()
│   │   ├── DoStraightLineFit(gPar)
│   │   │   └── StraightLineFit()
│   │   ├── SetParam(gPar)
│   │   └── CalcChi2()
│   │
│   ├── DoHelixFit(gPar, vetoBadClusters=false)
│   │   ├── IsBackward()
│   │   ├── HelixFit()
│   │   ├── SetParam(gPar)
│   │   ├── CalcHelixTheta()
│   │   └── refine theta of each hit with EvalTheta()
│   │
│   ├── FinalizeTrack(delete_hit)
│   │   ├── ResidualCheck() for every hit
│   │   ├── identify the hit with the largest residual
│   │   ├── SortHitOrder()
│   │   ├── calculate path length
│   │   ├── calculate a temporary momentum vector
│   │   ├── DetermineCharge()
│   │   └── IsMultiLoop()
│   │
│   ├── if a bad hit is found
│   │   ├── EraseHit(delete_hit)
│   │   └── recursively call DoHelixTrackFit()
│   │
│   └── if the track is accepted
│       └── DoHelixFit(gPar, vetoBadClusters=true)
│           └── repeat the final fit with bad clusters excluded
│
├── SeparateTracksAtTarget()
│   └── if the track is split, call DoFit(MinHits) again
│
├── IsBackward()
│   └── allow a reduced minimum-hit requirement for backward beam tracks
│
└── return fitting status
```

After fitting, `Calculate()` stores the fitted geometry in each hit and calculates the final momentum and PID quantities.

```text
TPCLocalTrackHelix::Calculate()
│
├── save fitted helix parameters in every associated hit
├── save the fitted theta of every hit
├── calculate the fitted position of every hit
├── save the hit resolution when the track was successfully fitted
├── CalcHelixMom(par, theta=0)
└── Kinematics::HypTPCdEdxPID()
```

For beam tracks, an alternative overload accepts external Runge–Kutta parameters and enables a momentum constraint.

```text
DoFit(RKpar, MinHits)
└── DoHelixTrackFit(RKpar)
    ├── evaluate the Runge–Kutta seed chi-square
    ├── run DoPreFit() only when the seed chi-square is large
    ├── select the better initial parameter set
    ├── perform the full helix fit
    └── finalize the track with the same iterative bad-hit removal
```

---

## Reconstruction Flow

```text
Hough-transform helix candidate
(Cx, Cy, Z0, R, Dz)
            │
            ▼
Initial track-quality check
            │
            ▼
Pre-fit
  ├── transverse circle fit
  ├── theta assignment
  └── longitudinal straight-line fit
            │
            ▼
Full three-dimensional helix fit
            │
            ▼
Per-hit theta refinement
            │
            ▼
Residual and track-quality evaluation
            │
      ┌─────┴─────┐
      │           │
 bad hit       accepted
      │           │
      ▼           ▼
remove one   final resolution-aware fit
hit and refit       │
      └─────┬───────┘
            ▼
Track finalization
  ├── hit ordering
  ├── path length
  ├── charge
  └── multi-loop classification
            │
            ▼
Calculate()
  ├── final momentum
  ├── fitted hit positions
  └── dE/dx PID
```

The procedure removes at most one hit per fitting iteration. It then restarts the complete pre-fit and helix-fit sequence using the reduced hit set. This is repeated until all surviving hits satisfy the residual requirements or the iteration count exceeds `MaxIteration`.

---

## Initial Parameters from the Hough Search

The preceding helix Hough search provides the five initial parameters

| Parameter | Meaning |
|---|---|
| `kHelixCx` | circle-center coordinate in the internal transverse plane |
| `kHelixCy` | circle-center coordinate in the internal transverse plane |
| `kHelixZ0` | longitudinal intercept at \(\theta=0\) |
| `kHelixR` | radius of curvature |
| `kHelixDz` | longitudinal displacement per unit transverse arc length |

These values are copied from the track object into the global fitting array `gPar` at the beginning of `DoHelixTrackFit()`.

The Hough result is sufficiently accurate for finding a candidate, but it is not used directly as the final track because its precision is limited by accumulator binning and hit-association windows. The pre-fit improves this seed before the nonlinear five-parameter minimization.

---

## Track-Quality Check before Fitting

`IsGoodForTracking()` rejects candidates that cannot provide a meaningful fit.

The current requirements are

- the number of degrees of freedom must be positive,
- the number of associated hits must not exceed `ReservedNumOfHits = 320`, and
- the candidate must contain hits from more than one pad.

The last condition suppresses candidates produced by repeated noise hits on a single readout pad.

---

## Pre-fit

`DoPreFit()` prepares stable initial parameters for the full three-dimensional fit. It separates the problem into transverse and longitudinal components.

### Transverse Circle Fit

`DoCircleFit()` transforms every hit into the internal helix coordinate system and fits a circle in the transverse plane.

The fitted trajectory satisfies

\[
(x-C_x)^2+(y-C_y)^2=R^2.
\]

The low-level `CircleFit()` routine uses an algebraic circle fit in a centroid frame and returns refined values of

\[
C_x,\qquad C_y,\qquad R.
\]

The fit also evaluates the sum of squared radial residuals,

\[
\sum_i\left(\sqrt{(x_i-C_x)^2+(y_i-C_y)^2}-R\right)^2.
\]

When the direct circle fit fails and a momentum constraint is active, `DoCircleFitwMomConstraint()` is used instead. This keeps the beam-momentum information while refining the circle parameters.

If the resulting circle parameters fall outside the allowed fitting range, `HoughTransformCircleXZ()` is called again as a fallback. This mainly protects the reconstruction of very high-momentum tracks, for which a small observed curvature can make the algebraic fit unstable.

### Helix-Angle Assignment

After the transverse parameters are updated, `SetParam()` copies them into the track object and `CalcHelixTheta()` assigns a helix angle to every hit.

For a hit at internal coordinates \((x_i,y_i,z_i)\), the basic angle is

\[
\theta_i=\operatorname{atan2}(y_i-C_y,\ x_i-C_x).
\]

The angular origin is therefore not the TPC center and not the target center. It is the fitted circle center \((C_x,C_y)\). The direction \(\theta=0\) is the positive internal \(x\) direction from that circle center.

Because `atan2` returns values only in \((-\pi,\pi]\), the code unwraps discontinuities when neighboring hits cross the \(-\pi/\pi\) boundary. It also compares the longitudinal residuals obtained from the base angle and from a globally shifted angle \(\theta\pm2\pi\). A full-turn shift is applied only when it provides a significantly better description of the longitudinal hit positions.

For a multi-loop candidate, the number of turns is estimated directly from the helix pitch,

\[
P=2\pi RD_z,
\]

and the hit angle is extended by an integer multiple of \(2\pi\).

The smallest and largest assigned angles are stored as `m_min_t` and `m_max_t`. These values define the measured angular range of the track and are later used for hit ordering, path-length calculation, extrapolation, and local closest-point searches.

### Longitudinal Straight-Line Fit

Once the transverse circle is known, the helix can be unfolded by introducing the transverse arc-length coordinate

\[
s=R\theta.
\]

The longitudinal component then becomes linear:

\[
z=Z_0+D_zs=Z_0+D_zR\theta.
\]

`DoStraightLineFit()` calls `StraightLineFit()`, which minimizes the longitudinal residuals while keeping \(C_x\), \(C_y\), and \(R\) fixed. The two fitted parameters are

\[
Z_0 \quad\text{and}\quad D_z.
\]

The minimization uses the vertical hit resolution for weighting. For a low-transverse-momentum multi-loop track, this straight-line pre-fit is skipped because the simple angle ordering may not be reliable enough at this stage.

If the Hough values of `Z0` or `Dz` lie outside the allowed fit range, `HoughTransformLineYTheta()` is optionally called before the straight-line fit to recover a more reasonable longitudinal seed.

At the end of `DoPreFit()`, the complete parameter set is copied back to the track object and its reduced chi-square is evaluated with `CalcChi2()`.

---

## Full Three-Dimensional Helix Fit

`DoHelixFit()` performs the main five-parameter minimization.

The fitted parameters are

\[
(C_x,\ C_y,\ Z_0,\ R,\ D_z).
\]

Unlike the pre-fit, which treats the circle and longitudinal line separately, the full fit minimizes the three-dimensional residuals of all hits simultaneously. Each hit contributes a horizontal and a vertical pull using the position-dependent detector resolution.

Before calling the low-level `HelixFit()` routine, `DoHelixFit()` calls `IsBackward()`. The return value is not used to reverse the track or change the hit order. Instead, the function classifies a specific target-origin upstream topology. When this topology is also beam-like, it may set the internal beam flag. That flag changes the parameter limits and fit-acceptance conditions used by `HelixFit()`.

When the minimization succeeds, the fitted parameters are copied into the track object and `CalcHelixTheta()` is called again. Each hit angle is then refined with `EvalTheta()` by searching for the closest point on the fitted helix within a local angular window around the previous angle.

This final local search is important because the angle obtained directly from `atan2` describes only the transverse projection. The three-dimensional closest point may have a slightly different angle when the longitudinal residual is included.

---

## Backward-Track Classification

`IsBackward()` identifies tracks compatible with particles that originate near the target and extend upstream.

The current classification requires all of the following:

1. The fitted circle must pass through the target region in the transverse plane.
2. Both fitted track ends must remain upstream of the target position.
3. The helix must geometrically reach the reference plane at detector \(Z=-250\ \mathrm{mm}\).
4. The circle branch continuous with the measured hit arc is selected.
5. The absolute extrapolated detector \(X\) position at that plane must be smaller than `BackwardMaxAbsX = 75 mm`.

For nearly straight tracks with

\[
|D_z|<0.05,
\]

if both endpoints also lie inside the beam-like hit region, the function calls `SetIsBeam()`.

Thus, `IsBackward()` is a topology and beam-classification function. It does not reverse `theta`, exchange track endpoints, or directly determine the particle charge.

In `DoFit()`, a backward track tagged as a beam track is allowed to use `MinHitsBackwardBeam = 3` instead of the standard minimum-hit requirement.

---

## Residual Evaluation and Iterative Hit Removal

After the full fit, `FinalizeTrack()` evaluates every associated hit with `ResidualCheck()`.

The residual is separated into

- a transverse residual in the circle plane, and
- a vertical residual along the detector drift direction.

The transverse selection depends on detector region. Different absolute windows are used for hits under the target, inner layers, outer layers, and multi-loop tracks.

The resolution-normalized requirements are

\[
\frac{|r_{\mathrm{horizontal}}|}{\sigma_{\mathrm{horizontal}}}
< \texttt{ResidualWindowPullXZ},
\]

and

\[
\frac{|r_{\mathrm{vertical}}|}{\sigma_{\mathrm{vertical}}}
< \texttt{ResidualWindowPullY}.
\]

Both pull limits are currently set to 6.

`FinalizeTrack()` counts the hits that fail these requirements and records the index of the hit with the largest total residual. If at least one hit fails, or if the track chi-square exceeds `MaxChisqr = 400`, `DoHelixTrackFit()` removes only that worst hit and starts the complete fitting procedure again.

```text
fit
 │
 ▼
check every hit
 │
 ├── all hits accepted ──► finish
 │
 └── one or more rejected
          │
          ▼
   remove largest-residual hit
          │
          ▼
   repeat pre-fit and helix fit
```

The recursive iteration is limited by `MaxIteration = 100`.

Once no explicit bad hit remains, the full helix fit is repeated with `vetoBadClusters=true`. During this final pass, clusters marked as unsuitable by the detector-resolution model are excluded from the chi-square rather than being physically removed from the track container.

---

## Hit Ordering and Track Path Length

`SortHitOrder()` sorts the hit indices by increasing fitted helix angle. The original hit container is not reordered; instead, the sorted index sequence is stored in `m_hit_order`.

The measured angular span is

\[
\Delta\theta=m_{\max\theta}-m_{\min\theta}.
\]

For the helix

\[
\vec r(\theta)=
\left(
C_x+R\cos\theta,\
C_y+R\sin\theta,\
Z_0+D_zR\theta
\right),
\]

the differential path length is

\[
d\ell=|R|\sqrt{1+D_z^2}\,d\theta.
\]

The code therefore calculates

\[
L=\Delta\theta\sqrt{R^2+(RD_z)^2},
\]

and the transverse path length as

\[
L_T=\Delta\theta R.
\]

These quantities describe only the angular interval covered by the fitted hits; they are not extrapolated to the full theoretical helix.

---

## Charge Determination

`DetermineCharge()` uses the direction in which the fitted helix angle changes from the inner TPC layers to the outer layers.

The function finds

- the theta value of the hit on the minimum layer, and
- the theta value of the hit on the maximum layer.

For the E72 magnetic-field convention, where the field points along the detector \(+Z\) direction, the charge is assigned as

\[
\theta_{\mathrm{inner}}<\theta_{\mathrm{outer}}
\quad\Rightarrow\quad q=-1,
\]

and otherwise

\[
q=+1.
\]

The point on the fitted helix corresponding to the outermost-layer theta is stored as the track edge point.

For K1.8 tracking, the charge is explicitly forced to `-1` by the `m_isK18` condition.

This charge determination assumes that increasing TPC layer corresponds to the outward radial direction and that the magnetic-field convention remains unchanged. Any modification to the detector coordinate convention, layer ordering, or field direction must therefore be reflected in this function.

---

## Momentum Calculation

The transverse momentum is obtained from the fitted radius and magnetic field through

\[
p_T=0.299792458\,B\,R,
\]

with the unit conversion handled by `HelixRToPt()`. The returned transverse momentum is expressed in \(\mathrm{GeV}/c\).

At a given helix angle, the tangent direction in the internal helix coordinate system is proportional to

\[
\frac{d\vec r}{d\theta}
=
\left(
-R\sin\theta,\
R\cos\theta,\
RD_z
\right).
\]

Accordingly, `CalcHelixMom()` first constructs

\[
\begin{aligned}
p_{x,\mathrm{local}} &= -p_T\sin\theta,\\
p_{y,\mathrm{local}} &= p_T\cos\theta,\\
p_{z,\mathrm{local}} &= p_TD_z.
\end{aligned}
\]

It then converts this vector back to detector coordinates using

\[
(x,y,z)_{\mathrm{local}}=(-X,\ Z-Z_{\mathrm{target}},\ Y).
\]

The detector-frame momentum components become

\[
\begin{aligned}
p_X &= -p_{x,\mathrm{local}},\\
p_Y &= p_{z,\mathrm{local}},\\
p_Z &= p_{y,\mathrm{local}}.
\end{aligned}
\]

Finally, the vector is multiplied by `-1` when the reconstructed charge is negative. This makes the stored momentum direction consistent with the assigned particle charge and magnetic-field orientation.

`FinalizeTrack()` evaluates a temporary momentum before `DetermineCharge()` is called. The definitive track momentum is calculated later in `Calculate()`, after the charge has been assigned, using

```text
m_mom0 = CalcHelixMom(par, 0.0)
```

Therefore, downstream analysis should use the momentum stored after `Calculate()` rather than relying on the intermediate value created during finalization.

The total momentum magnitude follows directly from the helix slope:

\[
|\vec p|=p_T\sqrt{1+D_z^2}.
\]

---

## Multi-loop Classification

`IsMultiLoop()` classifies tracks whose measured arc extends over a large fraction of a turn and whose pitch can be resolved experimentally.

A track is tagged as multi-loop when

- the pitch \(|2\pi RD_z|\) is larger than a multiple of the vertical resolution,
- the radius is smaller than `250 mm`, and
- the measured angular span exceeds \(\pi\).

The multi-loop flag changes how `CalcHelixTheta()` determines the number of turns and affects several residual and hit-association conditions.

---

## Track Separation near the Target

After a successful `DoHelixTrackFit()`, the standard `DoFit()` calls `SeparateTracksAtTarget()`.

This step checks whether a single fitted candidate contains a beam-like upstream segment and a scattered-particle segment separated by a sufficiently large gap near the target. When the track is split, the fitting flag is reset and `DoFit()` is called again so that the modified hit set is refitted from the beginning.

This separation step is outside the numerical helix minimization itself, but it is part of the complete `DoFit()` workflow and must be considered when modifying target-region tracking behavior.

---

## Final Calculation

`Calculate()` is called after the track has been accepted by the fitting procedure.

For each associated hit, it stores

- the fitted helix parameters,
- the fitted hit theta,
- the calculated point on the helix, and
- the position resolution when the fit was successful.

It then calculates the final momentum vector at \(\theta=0\) and performs particle identification using the truncated-mean energy loss:

\[
\mathrm{PID}
=
\mathrm{HypTPCdEdxPID}
\left(
\left\langle\frac{dE}{dx}\right\rangle_{80\%},
q|\vec p|
\right).
\]

The current truncated-mean fraction is `TruncatedMeanRatio = 0.8`, meaning that the lowest 80% of the per-hit \(dE/dx\) values are retained.

---

## Important Parameters

| Parameter | Current value | Role |
|---|---:|---|
| `ReservedNumOfHits` | 320 | maximum number of associated hits |
| `MaxIteration` | 100 | maximum recursive fit and hit-removal iterations |
| `MaxChisqr` | 400 | maximum accepted reduced chi-square in finalization |
| `ResidualWindowPullXZ` | 6 | transverse residual pull limit |
| `ResidualWindowPullY` | 6 | vertical residual pull limit |
| `ResidualWindowUnderTgtXZ` | 5 mm | transverse residual window under the target |
| `ResidualWindowInXZ` | 10 mm | transverse residual window for inner layers |
| `ResidualWindowOutXZ` | 10 mm | transverse residual window for outer layers |
| `BackwardMaxAbsX` | 75 mm | maximum extrapolated \(|X|\) for backward-track classification |
| `BeamLikeMaxAbsDz` | 0.05 | maximum \(|D_z|\) for a straight beam-like track |
| `MinHitsBackwardBeam` | 3 | minimum number of hits for a backward beam track |
| `TruncatedMeanRatio` | 0.8 | retained fraction for truncated-mean \(dE/dx\) |

---

## Modification Guide

The following table indicates the primary functions to inspect when modifying a specific reconstruction behavior.

| Modification target | Main function(s) |
|---|---|
| Initial Hough parameter handling | `DoHelixTrackFit()` |
| Transverse circle seed | `DoPreFit()`, `DoCircleFit()`, `CircleFit()` |
| Longitudinal seed | `DoPreFit()`, `DoStraightLineFit()`, `StraightLineFit()` |
| Definition and unwrapping of theta | `CalcHelixTheta()` |
| Full 3D chi-square minimization | `DoHelixFit()`, `HelixFit()`, `fcn_helix()` |
| Hit-resolution model | `CalcResolution()` and resolution parameter functions |
| Bad-hit rejection | `ResidualCheck()`, `FinalizeTrack()` |
| Recursive removal of the worst hit | `DoHelixTrackFit()` |
| Final hit order | `SortHitOrder()` |
| Charge convention | `DetermineCharge()` |
| Backward or beam-like topology | `IsBackward()` |
| Multi-loop classification | `IsMultiLoop()` |
| Path-length definition | `FinalizeTrack()` |
| Momentum magnitude or direction | `HelixRToPt()`, `CalcHelixMom()` |
| Final per-hit values and PID | `Calculate()` |
| Beam-momentum-constrained fitting | `DoFit(RKpar, MinHits)`, `DoHelixTrackFit(RKpar)` |
| Target-region track splitting | `SeparateTracksAtTarget()` |

---

## Summary

The `TPCLocalTrackHelix` reconstruction is an iterative procedure rather than a single fit.

1. The Hough-transform parameters provide the initial helix candidate.
2. A transverse circle fit stabilizes \(C_x\), \(C_y\), and \(R\).
3. Hit angles are calculated around the fitted circle center and unwrapped across turns.
4. A straight-line fit in \((R\theta,z)\) stabilizes \(Z_0\) and \(D_z\).
5. A full five-parameter three-dimensional fit minimizes the resolution-weighted hit residuals.
6. The largest-residual hit is removed when necessary, and the entire fit is repeated.
7. The surviving hits are ordered by theta, and the track path, charge, and loop topology are determined.
8. A final resolution-aware fit is performed with unsuitable clusters excluded.
9. `Calculate()` stores the fitted hit information and calculates the final momentum and PID.

This structure allows changes to be localized: seed reconstruction is handled in `DoPreFit()`, geometric minimization in `DoHelixFit()`, track-quality decisions in `FinalizeTrack()`, direction and charge conventions in `IsBackward()` and `DetermineCharge()`, and final physics quantities in `Calculate()`.
