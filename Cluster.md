```
TPCAnalyzer::MakeUpTPCClusters()
└── TPCPadHelper::IsClusterable()
```
## Cluster Condition

To form clusters, hits are connected based on their distance in the row direction within the same layer.

For sector layers, the row distance is evaluated directly because the row index does not wrap around. If two hits are close enough in row, they are regarded as belonging to the same cluster.

For ring layers, the circular geometry is taken into account. In this case, two possible distances are considered: the direct row distance and the wrap-around distance across the boundary. The shorter distance is used to determine whether the hits can be connected.

Dead pads are also considered when evaluating the row distance. If inactive pads exist between two hits, the allowed distance is increased accordingly so that a cluster is not artificially split by dead channels.

Therefore, two hits are connected when their effective row distance is smaller than the allowed row difference, after considering the layer geometry and dead pads.


## Cluster Position
```
TPCCluster::Calculate()
```
### 1. Energy-weighted centroid calculation**

* All hits in the cluster are combined using their deposited energy (dE) as weights
* The cluster position is determined in 3D space:
    * XZ plane → angular (φ) position
    * Y direction → drift direction

This gives a continuous cluster position (`m_cluster_position`)

### 2. Mapping to detector coordinates**

* The angular position (φ) is converted to a pad row index
* Since the detector has a circular geometry,
    wrap-around (boundary crossing) is properly handled

This defines the cluster position in detector coordinates (`m_mean_row`)

### 3. Representative hit selection**

* Among all hits in the cluster, the one closest to the cluster center is selected
* The comparison is done in row space (with circular correction)

This gives a real hit reference (`m_center_hitid`)