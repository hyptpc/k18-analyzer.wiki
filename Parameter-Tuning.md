## MinCDeTPC

The MinCDeTPC parameter defines the minimum calibrated energy deposition ($cde$) required for a hit to participate in the clustering. Hits with $cde$ values below this threshold are discarded before the clustering.

The purpose of this cut is to suppress noise hits that do not originate from physical particles while preserving the tracking performance of genuine particle trajectories. Therefore, the optimal MinCDeTPC value should maximize the rejection of noise hits without introducing a significant degradation in the tracking quality.

The tuning study was performed using the HS-on HTOF calibration run (run 2599). Several tracking quality observables, including the tracking $\chi^2$, residual distributions, and the number of hits associated with each reconstructed track, were investigated as a function of the MinCDeTPC value.

As the MinCDeTPC threshold increases, low-energy noise hits are gradually removed, reducing the total number of reconstructed hits and improving the computational performance of the tracking algorithm. However, an excessively large threshold may remove genuine particle hits and degrade the tracking quality.

Therefore, the final MinCDeTPC value was chosen in the region where the number of hits per track reaches a stable plateau while the tracking quality indicators, such as the tracking $\chi^2$ and residual distributions, remain essentially unchanged.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/mincde.png" width="100%"/>
</div>