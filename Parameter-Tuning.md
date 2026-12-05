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

## Hough binning

The binning of the two Hough spaces used in the helix track search is fixed in `src/HoughTransform.cc`:

| Hough space | Axis | Range | Bins | Bin width |
|---|---|---|---|---|
| XZ circle | $r_d$ (distance of the circle from the target) | ±110 mm | 11 | 20 mm |
| | $\theta$ (direction of the circle center) | $-\pi$ – $\pi$ | 720 | 0.5° |
| | $p$ | 20–1550 MeV/c | 900 | 1.7 MeV/c |
| Y– $\theta$ line | $\theta$ | 0–180° | 1080 | 1/6° |
| | $r$ | ±5000 mm | 2000 | 5 mm |

The binning was checked one axis at a time with the same samples as above (2500 events each; MaxHoughWindow = MaxHoughWindowY = 10 mm). The tested points are:

| Hough space | Axis | Nominal | Tested | Effect | CPU, run 2447 [s/event] (nominal 1.20) |
|---|---|---|---|---|---|
| XZ circle | $r_d$ bin width | 20 mm (11 bins, ±110 mm) | 5 mm (45 bins), 10 mm (23 bins), 40 mm (5 bins) | none | 2.28, 1.57, 0.96 |
| | $r_d$ range | ±110 mm | ±210 mm (21 bins of 20 mm) | none | 1.39 |
| | $\theta$ bin width | 0.5° (720 bins) | 0.25° (1440), 1° (360), 2° (180) | 1–2°: split tracks in run 2447 (+1–2 % tracks/event) | 1.17, 1.13, 1.16 |
| | $p$ bin width | 1.7 MeV/c (900 bins) | 3.4 (450), 6.8 (225), 13.5 MeV/c (113) | none | 0.99, 0.94, 0.86 |
| Y– $\theta$ line | $\theta$ bin width | 1/6° (1080 bins) | 1/3° (540), 1/12° (2160) | none | 1.16, 1.18 |
| | $r$ bin width | 5 mm (2000 bins) | 10 mm (1000), 2.5 mm (4000) | 10 mm: wider Y seed distance (95 %: 3.0 → 3.9 mm), same efficiency | 1.18, 1.15 |

For all variants, the tracking efficiency, exact-track efficiency, $\Lambda$ efficiency, clone rate, fake rate and hit efficiency agree with the nominal binning within about ±0.4 %, which is the statistical precision. The Hough-seed distance of the hits (68 %: 1.4–1.9 mm in XZ) does not change even with 40 mm $r_d$ bins. The hits lie 80–250 mm from the target, so a coarse $r_d$ is compensated by $\theta$ and $p$, and the error appears only in the extrapolation to the target.

Coarser XZ $\theta$ bins (1–2°) increase the number of tracks per event in run 2447 by 1–2 % while the number of hits per track decreases, a sign of split tracks. Coarser Y–$r$ bins (10 mm) widen the Y seed distance (95 %: 3.0 → 3.9 mm) without changing the efficiency.

The binning mainly sets the CPU time (last column). The nominal binning is on the plateau and is kept. Reducing the $p$ bins (e.g. 225) would save about 20 % CPU time with the same performance.

## Cluster parameters

Hits in the same layer are merged into a cluster in `TPCAnalyzer::MakeUpTPCClusters`. The cluster is kept if it passes the cuts below.

- MaxYDifClusterTPC: maximum $|\Delta y|$ between hits merged into one cluster. The applied gate is max(MaxYDifClusterTPC, pad length × track slope), so the gate opens for inclined tracks.
- MinClusterDeTPC: minimum cluster $dE$.
- MinClusterSizeTPC: minimum number of hits in a cluster.
- Cluster $y$: the cluster must lie in the drift volume, $-300 \le y \le 300$ mm. This cut is fixed in the source (`tpc::DRIFT_Y_MIN`, `tpc::DRIFT_Y_MAX` in `TPCPadHelper.hh`). It replaces the former USER parameters MinClusterYPosTPC and MaxClusterYPosTPC.

The study used run 2682 (12000 events) with the final calibration parameters. One parameter was changed at a time from MaxYDifClusterTPC = 10 mm and MinClusterDeTPC = 50. The quality was evaluated with the K18-matched beam tracks.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cluster_ypos.png" width="70%"/>
</div>

| Setting | Clusters / event | Beam-like tracks / event | K18 match | Residual $y$ / $x$ (68 %) [mm] | $dE/dx$ resolution |
|---|---|---|---|---|---|
| Nominal (10 mm, 50, no $y$ cut) | 90.4 | 3.84 | 38.7 % | 0.719 / 0.633 | 17.4 % |
| MaxYDifClusterTPC 3 / 5 / 7 / 15 mm | 92.1 / 91.3 / 90.9 / 89.9 | 3.83–3.85 | 38.7–39.0 % | 0.720–0.726 / 0.633–0.642 | 17.3–17.8 % |
| MinClusterDeTPC 70 / 90 / 120 | 83.9 / 81.4 / 78.7 | 3.77–3.81 | 39.1–39.2 % | 0.708–0.715 / 0.624–0.631 | 18.2 / 18.2 / 17.6 % |
| $-300 \le y \le 300$ mm | 82.1 | 3.40 | 38.7 % | 0.719 / 0.633 | 17.5 % |

- Cluster $y$: no clusters lie below $-300$ mm. Above $+300$ mm (up to the end of the time window, about 420 mm) there are 9 % of the clusters. They are out-of-time hits: 68 % belong to beam-like pile-up tracks, 26 % to no track, and 6 % to other tracks. The K18-matched beam tracks and the tracks that form a vertex with them in the target have no hits above 300 mm. The cut removes 11 % of the beam-like tracks and leaves the K18 match, residuals and $dE/dx$ unchanged.
- MaxYDifClusterTPC: all quantities are flat over 3–15 mm. 3 mm splits clusters and gives the largest residuals; 15 mm gives the worst $dE/dx$ resolution.
- MinClusterDeTPC: a higher threshold removes small clusters and improves the residual slightly (0.719 → 0.708 mm), but it biases the $dE/dx$ upward and degrades the resolution (17.4 → 18.2 %). With MinCDeTPC = 50, MinClusterDeTPC = 50 applies no additional cut.
- MinClusterSizeTPC: 1 applies no cut.

The values are

```
MaxYDifClusterTPC=10, MinClusterDeTPC=50, MinClusterSizeTPC=1, -300 <= y <= 300 mm (fixed).
```
