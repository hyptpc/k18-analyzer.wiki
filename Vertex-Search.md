## Overview

The vertex search is performed for all possible pairs of reconstructed TPC tracks. For each track pair, the algorithm determines the two points on the helices where the distance between the trajectories is minimized. The midpoint of these two closest points is then taken as the reconstructed vertex position.

## Track Pair Selection

All possible combinations of reconstructed tracks are tested. For each track pair, the point of closest approach between the two helix trajectories is calculated and used to determine a vertex candidate.


## Closest Approach Search

Each helix track is reconstructed over a finite range along the trajectory. Since the true interaction point may be located slightly outside the fitted region, the search range is extended by an additional margin defined by `VertexScanRange`.

The closest distance between the two helices is calculated within this extended region. The algorithm determines the points on the two tracks that minimize the separation between the trajectories and calculates the corresponding minimum distance.

The reconstructed vertex position is defined as the midpoint of the two closest points.

## Vertex Selection

The distance of closest approach between the two tracks is used as the primary vertex-quality criterion.

Only vertex candidates satisfying

```text
Closest Distance < VertexDistCut = 30 mm
```

are retained.

This requirement suppresses accidental combinations of unrelated tracks and selects track pairs that are geometrically consistent with originating from a common point.


## Fiducial Volume Requirement

To reject unphysical vertices reconstructed outside the detector acceptance, the reconstructed vertex position is required to be inside the TPC fiducial volume.

The current implementation requires

```text
|x_vertex| < 250 mm
|y_vertex| < 250 mm
|z_vertex| < 250 mm
```

Vertices outside this region are discarded.


## Stored Information

For each accepted vertex candidate, the following quantities are stored:

### Vertex Information

- Vertex position
- Closest distance between the two tracks
- Opening angle between the tracks

### Associated Track Information

For each track associated with the vertex:

- Charge
- PID information
- Number of hits used in the track fit
- Track fit quality
- Track status flags (beam track, K18 track, accidental track, etc.)
- Position at the closest-approach point
- Momentum vector evaluated at the closest-approach point

The momentum vectors evaluated at the vertex are later used for invariant-mass reconstruction and decay topology analyses.