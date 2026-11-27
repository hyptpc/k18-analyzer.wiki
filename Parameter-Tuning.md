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

# Hough Window