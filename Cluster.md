# TPC Cluster Reconstruction

Clusters are reconstructed by `TPCAnalyzer::ReCalcTPCHits()` and `TPCAnalyzer::MakeUpTPCClusters()` before the helix-track search. Clustering is enabled in the current implementation
(`UseTpcCluster = 1`).

```
TPCAnalyzer::ReCalcTPCHits()
├── calibrate and select TPCHit objects
└── TPCAnalyzer::MakeUpTPCClusters()     # independently for each layer
    ├── group compatible hits
    ├── TPCCluster::Calculate()
    └── apply cluster-quality cuts
```

## Input-hit selection

The input is the calibrated TPC-hit collection. A hit enters the per-layer
clustering step only when all of the following are true:

- `TPCHit::Calculate()` succeeds;
- its corrected deposited energy, `CDe`, is at least `MinCDeTPC`;
- it is marked good; and
- its pad is not listed as a noise pad.

## Cluster condition

Hits are grouped only within the same TPC layer. The algorithm starts from an
unassigned good hit (the *seed*) and makes a candidate cluster. Each remaining
unassigned hit is compared with every member already in that candidate. It is
added as soon as it is compatible with one member, so a sequence of adjacent
hits can grow into one cluster.

For a pair of hits A and B, compatibility requires both a row condition and a
drift-coordinate condition:

```
IsClusterable(layer, rowA, rowB) && abs(yA - yB) < maxDY
```

The first term tests whether the hits are close in pad-row (azimuthal)
coordinate; the second prevents hits separated in the drift (`Y`) direction
from being merged merely because their rows are adjacent.

`maxDY` starts from `MaxYDifClusterTPC`. For the seed hit it is enlarged, if
needed, to the projected vertical length of one pad toward the target,
`padLength * y / hypot(x, z - Z_TARGET)`. In other words, the effective limit
is the larger of this geometrical estimate and `MaxYDifClusterTPC`. This
prevents a signal crossing a pad at an inclined angle from being split by a
small difference in reconstructed `Y`.

### Row condition

`TPCPadHelper::IsClusterable()` uses `MAX_ROW_DIF_TPC = 2` as the basic row
separation. Thus, in an uninterrupted active region, hits with a row distance
of `0`, `1`, or `2` pass the row condition. Pads with abnormal waveforms on the
path between the two hits are counted as dead pads and increase the allowed
separation by one per pad. For example, when one abnormal pad lies between two
hits, a row distance of `3` is still allowed.

- **Sector layers (10 and above):** the ordinary linear distance,
  `abs(rowA - rowB)`, is used; the row index has no wrap-around.
- **Ring layers (0--9):** the direct distance and the distance crossing the
  row-0 boundary are both calculated; the shorter path is used. For example,
  rows `0` and `N-1` have a wrap-around distance of `1`, not `N-1`.

Consequently, hits on the two sides of a ring-layer boundary can form one
cluster, and a known dead pad does not by itself split a cluster.

## Cluster quantities and acceptance

`TPCCluster::Calculate()` forms the cluster from the accepted hit members.
The cluster energy is the sum of their corrected energies,

```
clusterDe = sum(CDe_i)
```

and the 3D position is the `CDe`-weighted centroid. The `X`--`Z` components
are averaged relative to the target center `(0, Z_TARGET)`, so the azimuth is
handled continuously across the ring-layer boundary; `Y` is averaged with the
same weights. The resulting azimuth is converted to the resolved mean row
`m_mean_row` and stored in the synthetic mean hit used by tracking.

A calculated cluster is retained only if it satisfies all configured cuts:

| Quantity | Requirement | Parameter |
| --- | --- | --- |
| Total corrected energy | `clusterDe >=` threshold | `MinClusterDeTPC` |
| Number of member hits | `clusterSize >=` threshold | `MinClusterSizeTPC` |
| Mean drift coordinate | within inclusive range | `MinClusterYPosTPC` to `MaxClusterYPosTPC` |

## Center hit and DST quantities

For each cluster, the code also tries to identify a physical member hit nearest
to the energy-weighted **nominal-pad** mean row. The circular row distance is
used for ring layers. A member is selected only when its distance is strictly
smaller than `MaxCenterRowDiffTPC` (default: `10` rows). If no member passes
this condition, `GetCenterHit()` returns the synthetic mean hit instead.

`DstTPCK18HelixTracking` writes the following cluster-linked values for every
helix-track hit:

- `track_cluster_de`, `track_cluster_size`, and `track_cluster_mrow`;
- the representative-hit energy, row, and position:
  `track_cluster_de_center`, `track_cluster_row_center`, and
  `track_cluster_{x,y,z}_center`.

The representative values therefore refer either to the selected member hit or,
when no nearby member exists, to the calculated mean hit.
