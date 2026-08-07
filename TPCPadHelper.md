## IsClusterable

**Purpose**
* Determines whether two hits can be connected in the **row direction**.
* Called only for hits in the same TPC layer.
* Evaluates the row condition only.

**Basic threshold**

```
MAX_ROW_DIF_TPC = 2
```

When the path between the two hits contains no abnormal pad:

| Shortest row distance | `IsClusterable()` |
| --- | --- |
| `0`, `1`, `2` | `true` (clusterable) |
| `3` or larger | `false` (not clusterable) |

The abnormal-pad allowance described below is the only exception: each abnormal
pad on the selected path raises this limit by one row.

### Condition by layer type

| Layer | Row-distance calculation | Example |
| --- | --- | --- |
| Sector (`layer >= 10`) | `abs(rowA - rowB)` | rows `4`, `6` → distance `2` |
| Ring (`layer < 10`) | `min(directDistance, wrapDistance)` | row `0` and the final row → distance `1` |

**Ring-layer calculation**

```
directDistance = abs(rowA - rowB)
wrapDistance   = numberOfPads - directDistance
distance       = min(directDistance, wrapDistance)
```

- The ring row index wraps at row `0`.
- Use the shorter of the direct path and the boundary-crossing path.
- A cluster crossing the row-0 boundary therefore remains connected.

### Abnormal-pad allowance

**Counted pads**

- Count entries in `padAbnormalWaveform_E72` on the selected shortest path.
- For a ring layer, count pads on the direct path or the wrap-around path,
  whichever was selected above.

**Acceptance condition**

```
distance <= MAX_ROW_DIF_TPC + numberOfAbnormalPadsOnPath
```

| Row distance | Abnormal pads on path | Result |
| --- | --- | --- |
| `2` | `0` | accepted |
| `3` | `0` | rejected |
| `3` | `1` | accepted |

- Effect: a known abnormal channel does not artificially split a continuous
  physical cluster.
