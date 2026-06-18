## Overview

The Hough transform is used for track finding in the HypTPC.

Instead of fitting all hits directly, the algorithm first searches for track candidates in a transformed parameter space. A track appears as a peak in the Hough accumulator.

## Coordinate System

The Hough transform uses the **HypTPC local coordinate system** described in the [Position Definition](Position-Definition) page. All hit positions and track parameters presented in this page are expressed in that coordinate system.

## Straight-line Hough Transform
```
HoughTransform::HoughTransFormLineXZ()
HoughTransform::HoughTransFormLineYZ()
TPCAnalyzer::ReCalcTPCHits()
```