# TPC Cluster Reconstruction

In `DstTPCK18HelixTracking`, clusters are reconstructed by
`TPCAnalyzer::ReCalcTPCHits()` and `TPCAnalyzer::MakeUpTPCClusters()` before
the helix-track search. Clustering is enabled in the current implementation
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

Hits are grouped only within the same TPC layer. Starting from an unassigned
good hit, another unassigned hit is added when it is compatible with at least
one hit already in the candidate cluster. Compatibility requires both a row
condition and a drift-coordinate condition:

```
IsClusterable(layer, rowA, rowB) && abs(yA - yB) < maxDY
```

`maxDY` starts from `MaxYDifClusterTPC`. For the seed hit it is enlarged, if
needed, to the projected vertical length of one pad toward the target,
`padLength * y / hypot(x, z - Z_TARGET)`. This avoids splitting a signal that
crosses a pad at an inclined angle.

### Row condition

`TPCPadHelper::IsClusterable()` uses `MAX_ROW_DIF_TPC = 2` as the basic row
separation. Pads with abnormal waveforms on the path between the two hits are
counted as dead pads and increase the allowed separation by one per pad.

- **Sector layers (10 and above):** the ordinary linear row distance is used.
- **Ring layers (0--9):** both the direct path and the path crossing the
  row-0 boundary are considered; the shorter path is used.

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
