## MinCDeTPC

The MinCDeTPC parameter defines the minimum calibrated energy deposition ($cde$) required for a hit to participate in the cluster formation procedure. Hits with $cde$ values below this threshold are discarded before the clustering stage.

The purpose of this cut is to suppress non-physical hits originating from noisy pads and baseline fluctuations while preserving the tracking performance of genuine particle trajectories. Therefore, the optimal MinCDeTPC value should maximize the rejection of noise hits without introducing a significant degradation in the tracking quality.

The tuning study was performed using the HS-on HTOF calibration run (run 2599). As shown in the figure above, the tracking quality was evaluated using the track $\chi^2$, residual distributions in the $X$, $Y$, and $Z$ directions, and the number of hits associated with each reconstructed track.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/mincde.png" width="100%"/>
</div>

The track $\chi^2$ distribution improves as the MinCDeTPC threshold increases and becomes essentially stable above approximately MinCDeTPC = 40. The residual distributions in all three coordinates remain nearly unchanged over the entire investigated range, indicating that the tracking accuracy is largely unaffected by the choice of MinCDeTPC.

The most noticeable effect of increasing MinCDeTPC is the suppression of tracks containing fewer than approximately 15 hits. Such tracks are predominantly associated with non-physical hits originating from noisy pads and baseline fluctuations rather than genuine particle trajectories. The population of these low-hit tracks decreases rapidly with increasing MinCDeTPC and reaches a stable plateau above approximately MinCDeTPC = 50.

Since larger MinCDeTPC values provide little additional suppression beyond this point while potentially removing genuine particle hits, an unnecessarily aggressive threshold was avoided. Therefore, the lowest value within the stable region,

```
MinCDeTPC=50,
```

was chosen for the analysis.

## Hough Window

MaxHoughWindow and MaxHoughWindowY define the hit gates around the Hough seed. MaxHoughWindow gates the distance $|r-R|$ of a hit from the circle seed in the XZ plane, and MaxHoughWindowY gates the distance from the seed line in the Y– $\theta$ plane. Hits outside the gates are not used for the seed, but they can still be added to the track by AddClusters after the prefit.

The study used smeared Geant4 simulation ($K^{-}p$ elastic, $\Lambda\pi\pi$, $\Lambda\eta$) and run 2447. Both parameters were scanned on the full grid {3, 5, 7, 10, 15, 20, 30, 50} mm.

In the simulation, each Geant4 TPC hit position is smeared with Gaussian resolutions parameterized from the E42 data (hyptpc `ResType 1`). The analyzer reads the smeared positions (`xtpc`, `ytpc`, `ztpc`), not the pad centers.

- $\sigma_y = 1.0$ mm (constant)
- $\sigma_T = 1.2\sqrt{p_0^2 + p_2^2\,L_D/p_3 + p_4^2\tan^2\alpha/(12\,p_5)}$, applied along the pad row. Here $L_D = y + 300$ mm is the drift length and $\alpha$ is the track angle to the pad.
  - Inner layers (0–9): $p_0 = 0.750$, $p_2 = 0.0953$, $p_3 = 100$, $p_4 = 9$, $p_5 = 1.69$.
  - Outer layers (10–31): $p_0 = 0.387$, $p_2 = 0.0953$, $p_3 = 100$, $p_4 = 12.5$, $p_5 = 3.65$.

This gives $\sigma_T \approx 0.92$ mm (inner) and 0.50 mm (outer) at $\alpha = 0$, and 1.66 mm and 1.40 mm at $\alpha = 30^\circ$. The drift-length dependence is small (±0.02–0.04 mm over the full drift).

Compared with run 2447 (non-beam track residuals), the simulated residual core (68 %) is 15–30 % narrower, and the 95 % width is 2–2.5 times smaller, because the simulation has no charge sharing, noise or non-Gaussian tails. The simulation is therefore optimistic about the hit quality, and run 2447 was always checked together with it.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/hough_window.png" width="100%"/>
</div>

The upper panels show the fraction of hits beyond a given distance from the seed, with both windows opened to 50 mm. The core is about 1–2 mm, followed by a long flat tail that reflects the seed quality, not the hit resolution. A 10 mm window contains 95 % (XZ) and 99 % (Y) of the hits of target-origin $K^{-}p$ tracks. For the $\Lambda$ daughters, about 20 % (XZ) and 4 % (Y) of the hits lie beyond 10 mm, and most of them are recovered after the prefit.

- MaxHoughWindow: The tracking efficiency (purity ≥ 0.6) and the exact-track efficiency (purity and hit efficiency ≥ 0.9) are flat over 3–50 mm. A larger window only increases the fake rate ($\Lambda\pi\pi$: 0.40 % at 3 mm → 0.62 % at 50 mm), and in run 2447 it adds split tracks (more tracks per event with fewer hits per track).
- MaxHoughWindowY: This parameter matters (lower panels). Above 20 mm the clone rate rises from about 0.2 % to 0.6–1.0 % and the exact-track efficiency drops by 1–2 %. Below 5 mm the exact-track efficiency of $K^{-}p$ decreases slightly.

Both parameters sit on the plateau at 10 mm, so the current values are kept:

```
MaxHoughWindow=10, MaxHoughWindowY=10.
```
