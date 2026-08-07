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

Hits are grouped only within the same TPC layer. A candidate hit is compared
with hits already assigned to a candidate cluster.

### 1. Row condition: `IsClusterable()`

- [[TPCPadHelper#IsClusterable]] determines whether two hits are close enough
  in the pad-row coordinate.
- It includes the row-distance threshold, abnormal-pad allowance, and
  ring-layer wrap-around.

### 2. Y condition

- Require:

  ```
  abs(yA - yB) < maxDY
  ```

- `maxDY` is at least `MaxYDifClusterTPC`.
- For the seed hit, it can be increased to the projected vertical pad length:

  ```
  padLength * y / hypot(x, z - Z_TARGET)
  ```

  ```text
                    Y
                    ^
                    |
       pad edge B   o
                    |  projected vertical pad length
       pad edge A   o
                     \
                      \\  line from target
                       \\
  target o-------------\\\--------------> r = hypot(x, z - Z_TARGET)
                    <--- pad length --->
  ```

  A more inclined line from the target gives a larger projected vertical pad
  length.

- Example: if `MaxYDifClusterTPC = 10` and the projected vertical pad length
  is `15`, use `maxDY = 15`; hits with `abs(yA - yB) < 15` pass the Y
  condition.

### Cluster decision

Two hits are assigned to the same cluster only when **both** conditions pass:

```
IsClusterable(layer, rowA, rowB) && abs(yA - yB) < maxDY
```

- Both `true` → merge into the same cluster.
- Either `false` → do not merge.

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
