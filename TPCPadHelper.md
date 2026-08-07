## IsClusterable

**Purpose**

Determines whether hits in the same TPC layer are grouped into one cluster.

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

- **Sector layer (`layer >= 10`):** use `abs(rowA - rowB)`.
- **Ring layer (`layer < 10`):** rows form a circle, so calculate the shortest
  row distance while considering the wrap-around between row `0` and the final
  row. Thus, those two rows are adjacent (distance `1`).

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
