## Overview

After the initial helix reconstruction, each TPC track is classified before vertex reconstruction and physics analysis.

The purpose of the sorting is to

- identify the incoming K1.8 beam track,
- distinguish ordinary beam-like tracks,
- reject accidental beam-through tracks,
- prepare reliable tracks for vertex reconstruction.

Three flags are currently used.

| Flag | Meaning |
|------|---------|
| **is_k18** | RK VP matched K1.8 beam track |
| **is_beam** | Beam-like track identified using TPC information |
| **is_accidental** | Beam-through or accidental coincidence track from another event |

The overall flow is

```text
Helix reconstruction
        │
        ▼
Fragment / Charge restoration
        │
        ▼
RK matching
        │
        ▼
K18 tagging
        │
        ▼
Beam tagging
        │
        ▼
Accidental tagging
        │
        ▼
Vertex reconstruction
```


# K18 Track Identification

The K1.8 beam track is identified by matching each reconstructed TPC helix with all reconstructed RK VP trajectories.

For every RK trajectory,

- matched hit fraction,
- average residual,
- maximum residual,
- upstream/downstream matched hits

are evaluated.

## Normal K18 Matching

A track is classified as **is_k18** when

- matched hit fraction ≥ **0.7**
- upstream matched hits ≥ **2**
- mean residual < **10 mm**
- maximum residual < **15 mm**

This corresponds to a normal beam entering the detector from upstream.

---

## Downstream-dominant Recovery

Sometimes the upstream part of the beam track is lost.

Such tracks are still accepted when

- upstream matched hits ≤ **1**
- downstream matched hits ≥ **5**
- downstream residual < **20 mm**

This recovers fragmented beam tracks.


## Post-tagging

After

- fragment merging,
- charge restoration,
- vertex restoration,

RK matching is repeated.

If multiple TPC tracks correspond to the same RK VP trajectory,

the candidate with the smallest average 3D residual is finally assigned

```cpp
is_k18 = true;
```

Every K18 track is automatically tagged as

```cpp
is_beam = true;
is_accidental = false;
```


# Beam Track Identification

Tracks not matched to RK are still tested for beam-like behavior using only TPC information.

The criterion is

```cpp
charge < 0 &&
abs(dz) < BeamLikeMaxAbsDzTPC
```

The default value is

```text
BeamLikeMaxAbsDzTPC = 0.05
```

This reflects the fact that beam particles travel almost parallel to the beam axis.

Therefore,

```text
dz ≈ 0
```

is expected.

Note that K18 tracks are always tagged as beam tracks regardless of this condition.


# Accidental Track Identification

Only tracks that are **not K18** are examined.

There are two independent accidental tagging paths.

---

## 1. Helix-based Beam-through Identification

The helix itself is examined.

Typical conditions are

- not a multi-loop track,
- not BeamThroughTPC,
- sufficiently long z span,
- momentum consistent with beam momentum,
- upstream hit ≥ 1,
- downstream hit > 5,
- |dz| smaller than the threshold.

When all conditions are satisfied,

```cpp
is_accidental = true;
is_beam = true;
```

are assigned.

The current default beam parameters are

```text
BeamMom = 0.735 GeV/c
offset  = 0.2 GeV/c
z-span  = 250 mm
```


## 2. Vertex Coincidence

Tracks belonging to an accidental coincidence vertex are also tagged.

```text
Accidental vertex
        │
        ▼
Cluster members
        │
        ▼
is_accidental = true
```

Therefore, accidental tagging is determined not only by the helix itself but also by reconstructed coincidence topology.


# Flag Priority

The three flags are not independent.

The priority is

```text
is_k18
    │
    ├──► is_beam = true
    └──► is_accidental = false
```

For ordinary tracks,

```text
Beam-like check
        │
        ▼
is_beam
        │
        ▼
Accidental check
```

Consequently,

- every K18 track is also a beam track,
- K18 tracks are excluded from accidental classification,
- accidental tracks may also be beam tracks.


# Default Parameters

## K18 Matching

| Parameter | Default |
|-----------|--------:|
| K18MatchXZWindow | 20 mm |
| K18MatchYWindow | 15 mm |
| K18AssociationMeanResidualMax | 10 mm |
| K18AssociationResidualMax | 15 mm |
| K18NormalMinUpstreamHits | 2 |
| K18DownstreamMinHits | 5 |
| K18DownstreamMaxUpstreamHits | 1 |
| K18DownstreamResidualMax | 20 mm |
| K18MinMatchedFraction | 0.7 |

---

## Beam Tag

| Parameter | Default |
|-----------|--------:|
| BeamLikeMaxAbsDzTPC | 0.05 |

---

## Accidental Extension

| Parameter | Default |
|-----------|--------:|
| AccidentalExtensionMaxAbsDz | 0.05 |
| AccidentalExtensionMeanResidualMax | 10 mm |
| AccidentalExtensionResidualMax | 15 mm |
| AccidentalExtensionMaxFragmentHits | 4 |
| AccidentalExtensionMinMomNegative | 0.5 GeV/c |
| AccidentalExtensionMinMomPositive | 1.0 GeV/c |


# Summary

```text
Helix reconstruction
        │
        ▼
Fragment / Charge restoration
        │
        ▼
RK matching
        │
        ├───────────────┐
        ▼               │
     is_k18             │
        │               │
        ▼               │
     is_beam            │
        │               │
        └───────┐       │
                ▼       │
        Beam-like check │
                │       │
                ▼       │
            is_beam     │
                │
                ▼
        Accidental check
      (helix + vertex)
                │
                ▼
         is_accidental
```