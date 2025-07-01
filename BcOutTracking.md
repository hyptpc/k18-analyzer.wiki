The analysis of a Drift Chamber typically consists of three main stages:

1. Hit Cluster Identification
In this step, raw signals from the detector are grouped to form hit clusters.
2. Track Search from Hit Clusters
Once hit clusters are identified, algorithms are applied to connect them into possible tracks. 
3. Track Selection and Deduplication
In the final stage, reconstructed tracks are evaluated and filtered. This includes removing duplicated or spurious tracks, applying quality cuts, and selecting the most likely physical trajectories.

## Hit Cluster Identification
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/blc_hitcluster.png" width="45%"/>
</div>

Each hit is firstly reconstructed by combining the position of the fired wire with its drift length. (Wire position explanation)

However, since we only know the distance and not the side (left or right), a single hit has an inherent left-right ambiguity. To reduce this, we form hit clusters using adjacent planes with the same wire orientation, such as U-U' or V-V'. In our BLC setup, the layers follow a UU′VV′UU′VV′ configuration. Based on this, adjacent planes with matching wire orientation are grouped into pairs—(1,2), (3,4), (5,6), and (7,8)—as specified in the **DCPairPlaneInfo** structure in _**DCParameters.hh**_.

By comparing the wire positions in each pair, we can estimate the likely trajectory direction.
This logic is implemented in the **MakePariPlaneHitCluster** in _**DCTrackSearch.cc**_.


## Track Search


## Track Sorting
