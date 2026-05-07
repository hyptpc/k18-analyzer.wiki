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
     ├── TPCTrackSearch::HelixTrackSearch()
     ├── TPCTrackSearch::CalcTracks()
     └── TPCTrackSearch::VertexSearch()
```

### HighMomHelixTrackSearch
Only clusters with more than `MinLayerTPC` layers are used. 
### HelixTrackSearch
### CalcTracks
### RestoreFragmentedTracks
### ReassignFragmentedTracks
### FindAccidentalCoincidenceTracks
