## Basic Information
src : TPCHit

event : TPCHelixTracking

## Hit Reconstruction
```
TPCAnalyzer::ReCalcTPCHits()
├── TPCHit::Calculate()
└── 
```
The raw hit data in `TPCHit` are calibrated (see [[Hit Calibration]] for details).
After calibration, only hits with `cdeTpc` (corrected deposited energy) above the threshold `MinCDeTPC` are kept.
## Search Helix Tracks
```
TPCAnalyzer::TrackSearchTPCHelix()
```

