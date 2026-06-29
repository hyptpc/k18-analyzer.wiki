The trigger flag indicates which trigger condition each event was recorded with.
This information is important for checking the number of beam particles, trigger rates,
and event normalization in the physics-run analysis.

| Trigger | Prescale | Condition | Description |
|---|---:|---|---|
| TRIG-A | 1/1 | `BHT × BH2 × BAC × KVC × BH2 × HTOF-NIM-Mp2` | Main physics trigger with Mp2 HTOF condition |
| TRIG-B | 1/1 | `BHT × BH2 × BAC × KVC × BH2 × HTOF-Fwd` | Main physics trigger with forward HTOF condition |
| TRIG-C | 1/800 | `BHT × BH2 × KVC × HTOF-NIM-Mp2` | Prescaled trigger without BAC condition |
| TRIG-D | 1/600 | `BHT × BH2 × BAC × BH2` | Prescaled beam trigger for normalization/checks |

| Run Range | Mom [MeV/c]|KVC Position [mm] | HTOF Mp2 Trigger | HTOF Fwd Trigger | BH2 Segments |
|------------|---------|------------------|-----------------|------------------|--------------|
| run2263–2276 |735| 250 (incorrect position) | Exclude seg 6 | seg 10–30 | seg 3–9 |
| run2278–2347 |735| 216 | Exclude seg 6 | seg 10–30 | seg 3–9 |
| run2349–2468 |735| 216 | Exclude seg 1, 6 | seg 10–30 | seg 3–9 |
