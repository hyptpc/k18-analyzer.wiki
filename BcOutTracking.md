The analysis of a Drift Chamber typically consists of three main stages:

1. Hit Cluster Identification : In this step, raw signals from the detector are grouped to form hit clusters.
2. Track Search from Hit Clusters : Once hit clusters are identified, algorithms are applied to connect them into possible tracks. 
3. Track Sorting : In the final stage, reconstructed tracks are evaluated and filtered. This includes removing duplicated or spurious tracks, applying quality cuts, and selecting the most likely physical trajectories.

## Hit Cluster Identification
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/blc_hitcluster.png" width="45%"/>
</div>

Each hit is firstly reconstructed by combining the position of the fired wire with its drift length ([[DCDRFT]]). 

Since we only know the distance and not the side (left or right), a single hit has an inherent left-right ambiguity. To reduce this, we form hit clusters using adjacent planes with the same wire orientation, such as U-U' or V-V'. In our BLC setup, the layers follow a UU′VV′UU′VV′ configuration. Based on this, adjacent planes with matching wire orientation are grouped into pairs—(1,2), (3,4), (5,6), and (7,8)—as specified in the **DCPairPlaneInfo** structure in _**DCParameters.hh**_.

By comparing the wire positions in each pair, we can estimate the likely trajectory direction.
This logic is implemented in the **MakePairPlaneHitCluster** in _**DCTrackSearch.cc**_.

#### Drift Chamber Offset
The position of a wire is defined as:

$$
\mathrm{Wire\ Position} = \frac{dX}{dW}\times (\mathrm{Wire\ Number}-\mathrm{W0})+\mathrm{Offset}
$$

where dX/dW is the sense wire pitch and W0 is the central wire index (0-origin). 

Let's assume that there is an offset in the x and y direction, represented by $\Delta x =(X,Y)$. The Offset value in the above equation is determined based on this displacement.
If the tilted angle of a sense wire plane is TA, the snese wire direction unit vector is:


$$
\widehat{u}=(\cos{\mathrm{(TA)}},\sin{\mathrm{(TA)}})
$$

Accordingly the drift direction (perpendicular to the wire direction) is:

$$
\widehat{s}=(-\sin{\mathrm{(TA)}},\cos{\mathrm{(TA)}}).
$$

The projection of the (X,Y) offset vector onto the drift direction gives the correction value to be applied to the Offset parameter. Assuming TA = 45° and (X,Y)=(25.75 mm, -3.00 mm), we get:

$$
\Delta s = \Delta x \cdot \widehat{s} = 25.75\ \mathrm{mm}\cdot \left( -\frac{1}{\sqrt{2}} \right)-3.00\ \mathrm{mm} \cdot\left(\frac{1}{\sqrt{2}} \right)\approx -20.33\ \mathrm{mm}
$$

This value effectively shifting the wire coordinate system to match the actual physical detector position. This formula is implemented in the function **WirePos** in _**DCGeomRecord.cc**_.

## Track Search
Before performing track fitting, we cannot determine whether each hit cluster was caused by a real track or simply by accidental noise on the wires. To handle this, we generate all possible combination of hit clusters. Each combination representing a different subset of clusters to be included in the track candidate. 

For example, if we have four hit clusters (HC1, HC2, HC3, HC4), we consider combinations like:
- (1,1,1,1) : using all hit cluster
- (0,1,1,1) : excluding HC1
- (1,0,0,1) : excluding HC2 and HC3
- ... and so on for all valid patterns

For each combination, a track is reconstructed and evaluated. If it passes the basic quality checks (enough hits, small chi square), it is added to TrackContainer. This process is described in **LocalTrackSearch** located in _**DCTrackSearch.cc**_.

## Track Sorting and Final Selection
Once all candidate tracks are constructed, the **FinalizeTrack** function in _**DCTrackSearch.cc**_ is responsible for sorting and selecting the final tracks.

First, all tracks in TrackCont are sorted in descending order of the number of hits. If two tracks have the same number of hits, the one with the smaller chi-square value is prioritized.

After sorting, duplicate tracks are removed. A track is considered a duplicate if it shares the same wire indices for each layer as an already selected track.

From the remaining tracks, the one with the highest number of hits and the smallest chi-square is selected as the final track. For this track, the position (x, y) and direction components $u = dx/dz, v = dy/dz$ are calculated.

