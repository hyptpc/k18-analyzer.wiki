## Overview

The vertex search is performed for all possible pairs of reconstructed TPC tracks. For each track pair, the algorithm determines the two points on the helices where the distance between the trajectories is minimized. The midpoint of these two closest points is then taken as the reconstructed vertex position.

## Track Pair Selection

All possible combinations of reconstructed tracks are tested. For each track pair, the point of closest approach between the two helix trajectories is calculated and used to determine a vertex candidate.


## Closest Approach Search

Each helix track is reconstructed over a finite range along the trajectory. Since the true interaction point may be located slightly outside the fitted region, the search range is extended by an additional margin defined by `VertexScanRange`.

The closest distance between the two helices is calculated within this extended region. The algorithm determines the points on the two tracks that minimize the separation between the trajectories and calculates the corresponding minimum distance.

The reconstructed vertex position is defined as the midpoint of the two closest points.

## Vertex Candidate Validation

The closest-approach point between two helix tracks is first calculated. A vertex candidate is considered valid only when the reconstructed position lies inside the TPC volume:

```
|x_vertex| < 250 mm
|y_vertex| < 250 mm
|z_vertex| < 250 mm
```

Afterward, only candidates satisfying
```
Closest Distance < VertexDistCut = 30 mm
```
are stored in the vertex container.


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