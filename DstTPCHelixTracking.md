## Basic Information
src : TPCHit

event : TPCHelixTracking

## Hit, Cluster Reconstruction
```
TPCAnalyzer::ReCalcTPCHits()
├── TPCHit::Calculate()
└── TPCAnalyzer::MakeUpTPCClusters()
```
The raw hit data in `TPCHit` are calibrated (see [[Hit Calibration]] for details).
After calibration, only hits with `cdeTpc` (corrected deposited energy) above the threshold `MinCDeTPC` are kept.


## Search Helix Tracks
```
TPCAnalyzer::TrackSearchTPCHelix()
└── TPCTrackSearch::LocalTrackSearchHelix()
     ├── TPCTrackSearch::HighMomHelixTrackSearch()
     ├── TPCTrackSearch::HelixTrackSearch()
     ├── TPCTrackSearch::CalcTracks()
     └── TPCTrackSearch::VertexSearch()
```

### HighMomHelixTrackSearch

This procedure is intended for high-momentum charged particles, which are only weakly deflected by the magnetic field and therefore appear approximately as straight tracks in the HypTPC. In particular, non-interacting beam particles are typically reconstructed in this category.

Only clusters containing more than `MinLayerTPC` layers are considered.

The initial straight-track search is performed using the procedure described in the [[Track Search (Hough Transform)#Straight-track]] page.

### HelixTrackSearch
### CalcTracks
### RestoreFragmentedTracks
### ReassignFragmentedTracks
### FindAccidentalCoincidenceTracks
