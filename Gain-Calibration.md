# Overview

Due to pad-by-pad gain variations in the TPC, the raw energy deposition (de) differs even for identical physical signals.
To equalize the detector response, a gain calibration is applied to each pad using calibration parameters obtained from beam-through and HTOF Calibration runs. 

The calibrated energy deposition (cde) is defined as:

$$\mathrm{cde = (de - offset) \times gain}$$

where:

* de : raw energy deposition
* offset : pedestal/offset correction parameter (set to 0 from the E72 experiment onward)
* gain : pad-wise gain correction factor
* cde : calibrated energy deposition



The gain parameters are adjusted such that the response of minimum-ionizing particles converges to

$$
\langle \mathrm{cde} \rangle = 200~\mathrm{a.u.}
$$

for all pads after the calibration.

# Calibration Procedure

## Beam-through Run Analysis
The calibration procedure starts from the beam-through runs because relatively clean pion beam tracks can be identified even with preliminary or not-yet-optimized parameter settings. This allows stable extraction of initial good-hit information and preliminary pad gain distributions before performing the full gain calibration procedure.

In this study, a 1 GeV/c pion beam, HS-On, beam-trigger run was used (E72: run02489).

The USER parameters used for the initial selection are listed below.

|parameter | value|
|-|-|
|MinDeTPC| 20|
|MinCDeTPC| 20|
|MinLayerTPC| 5 |

Since this calibration step is intended for gain calibration rather than strict physics-event selection, the de-related cuts were intentionally kept as low as possible. Applying overly strong de cuts can introduce an artificial threshold effect in the gain distribution and distort the MPV estimation.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_2d_layer.png" width="70%"/>
</div>
The MinLayerTPC parameter was set to 5, corresponding to the minimum number of layers traversed by tracks originating from the target and traveling toward the upstream side. This value was chosen so that the calibration covers the entire pad region while retaining all physically possible tracks from the target.

The following quantities were checked.

### Cluster size
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_gain_cluster.png" width="70%"/>
</div>
Only hits with a cluster size of 1 were used for the pad-by-pad gain calibration to minimize the influence of charge sharing from neighboring pads. The validity of this selection was verified using 1 GeV/c pion beam data. Since 1 GeV/c pions are approximately MIP particles, most hits are expected to form single-pad clusters. As shown in the figure above, the cluster-size distribution is indeed dominated by clusters of size 1, confirming that the cluster-size-1 requirement retains the majority of MIP hits while providing a clean sample for the gain calibration.

### Track-to-pad angle ($\alpha$)

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_alpha_definition.png" width="50%"/>
</div>

The track-to-pad angle, $\alpha$, is defined as the difference between the azimuthal angle of the reconstructed track, $\phi_{\mathrm{track}}$, and the pad normal angle, $\phi_{\mathrm{pad}}$:

$$
\alpha = \phi_{\mathrm{track}} - \phi_{\mathrm{pad}}.
$$

As illustrated in the figure above, $\alpha$ represents the angle between the reconstructed track direction and the pad normal in the transverse (XZ) plane.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/inner_layer_alpha.png" width="45%"/>
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/outer_layer_alpha.png" width="45%"/>
</div>

The path length of a track within a pad depends on the track-to-pad angle, $\alpha$. As $|\alpha|$ increases, the path length inside the pad becomes shorter, leading to a smaller collected charge. Since the pad-by-pad gain calibration is based on the measured charge, this geometrical effect should be minimized.

The expected path length as a function of $\alpha$ is shown in the figures below. The left figure corresponds to the inner pad layers (Layer 0-9), while the right figure corresponds to the outer pad layers (Layer 10-29). The path length is nearly constant around $\alpha = 0$, but starts to decrease noticeably at approximately $|\alpha| \approx 0.1$ rad for the inner layers and $|\alpha| \approx 0.2$ rad for the outer layers.

Therefore, the following track-to-pad angle requirements were applied for the gain calibration to keep the path length nearly constant:
- **Inner layers (Layer 0-9):** $|\alpha| < 0.1$ rad
- **Outer layers (Layer 10-29):** $|\alpha| < 0.2$ rad

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/inner_alpha_hit.png" width="45%"/>
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/outer_alpha_hit.png" width="45%"/>
</div>

The track-to-pad angle distributions obtained from the beam-through data are shown above. The left figure corresponds to the inner layers, and the right figure corresponds to the outer layers. The distribution for the inner layers is broader because each pad covers a larger azimuthal angle than in the outer layers. The selected track-to-pad angle requirements retain most of the beam-through tracks while minimizing the geometrical dependence of the pad response.

### Hit Y cut

An additional selection on the hit position along the drift direction ($y$) was applied to reduce geometrical effects in the pad response. Hits located far from the central beam-through region can exhibit a different effective path length inside the pad and a broader charge distribution.

The hit position distribution obtained from the beam-through data is shown below. The beam-through events are concentrated around the center of the TPC, and only hits satisfying

$$
-50~\mathrm{mm} < y < 50~\mathrm{mm}
$$

were used for the gain calibration. This requirement suppresses geometrical effects while preserving the majority of the beam-through sample.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/gain_beam_hit.png" width="70%"/>
</div>

The pad occupancy distribution of the selected beam-through hits is shown above. The distribution exhibits the expected beam profile, with hits concentrated around the beam center and spreading outward through the TPC volume, indicating that the event selection properly identifies beam-through tracks. Several narrow line-like structures can also be observed in the occupancy map. These features originate from noisy pads rather than physical beam trajectories. They were intentionally retained at this stage since the purpose of the gain calibration is to determine gain constants for all pads in the detector, including potentially problematic channels.

### Pad-by-pad gain extraction

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/de_pad5755.png" width="45%"/>
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/beam_init_gain.png" width="45%"/>
</div>


After applying the beam-through event selection, the energy deposition (de) distribution was obtained for each pad individually. Since the energy loss of MIP particles in a thin gas volume follows a Landau-like distribution, the de spectrum of each pad was fitted with a Landau function.

The most probable value (MPV) obtained from the Landau fit was used as the relative gain constant for each pad. An example of the de distribution and its corresponding Landau fit is shown in the left figure above.

The resulting gain constants for all pads are shown in the right figure. While the majority of pads exhibit a relatively uniform response, several pads show significantly different gain values, reflecting intrinsic gain variations as well as the presence of noisy or problematic channels.

## HTOF Calibration Run Analysis

As demonstrated by the beam-through occupancy map, the beam-through calibration run cannot provide sufficient coverage for all pads in the TPC volume. To improve the pad coverage, a 1 GeV/c $\pi^{-}$ beam dataset with the requirement of HTOF multiplicity 3 was used.

This sample contains a significant contribution from target scattering events. In particular, the elastic scattering process

$$
\pi^- p \rightarrow \pi^- p
$$

has a relatively large cross section of approximately 25 mb at 1 GeV/c, providing a substantial number of scattered tracks originating from the target region. In addition, multi-particle production channels such as

$$
\pi^- p \rightarrow p\pi\pi\pi
$$

further contribute to the charged-particle multiplicity and increase the angular coverage of the sample. As a result, tracks are produced over a broad angular range, allowing the calibration sample to cover a significantly larger fraction of the TPC pads than the beam-through dataset. 

<div align="center">
<img src="fig/bethe-p10.png" width="70%">
</div>

Unlike the beam-through sample, the HTOF calibration run contains a substantial contribution from scattered particles produced in the target region. As a result, the sample includes protons, kaons, low-momentum pions, and secondary particles in addition to the beam pions.

Therefore, in addition to the geometrical selections applied to the beam-through sample, an additional particle-identification requirement was introduced to preferentially select minimum-ionizing pions. The figure above shows the expected energy loss in the P10 gas as a function of momentum for various particle species. Around 1 GeV/\(c\), pions behave as minimum-ionizing particles and exhibit a nearly constant energy loss.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/gain_pid_cut.png" width="70%"/>
</div>

Based on this behavior, a loose pion selection window was applied in the momentum versus \(dE/dx\) distribution, as illustrated in the figure above. The purpose of this cut is not to achieve precise particle identification, but rather to suppress contamination from heavily ionizing particles while retaining the majority of MIP-like pion tracks for the gain calibration.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/pad_count.png" width="70%"/>
</div>

The pad occupancy distribution after applying all event selections is shown above. Compared with the beam-through sample, the HTOF calibration run provides substantially improved coverage of the TPC volume, resulting in sufficient statistics for most pads used in the gain calibration.

For each pad, the de distribution of the selected hits was fitted with a Landau function, and the most probable value (MPV) of the fit was used as the pad gain constant. Since some pads have limited statistics or exhibit distorted distributions due to noisy channels, several quality requirements were imposed on the fit results.

First, pads with fewer than 80 entries were excluded from the gain extraction. In addition, fit results with unphysical MPV values ($\mathrm{MPV}<50$ or $\mathrm{MPV}>350$) were rejected. To improve the stability of the fit for low-statistics pads, the fitting procedure was repeated with progressively larger rebinning factors ($\times1$, $\times2$, and $\times4$) until an acceptable fit result was obtained.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/htof_calb_gain.png" width="70%"/>
</div>

The resulting MPV values were then used as the initial estimate of the pad-by-pad gain distribution, shown in the figure above.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/gain_before_fill.png" width="45%"/>
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/gain_after_fill.png" width="45%"/>
</div>

Some pads did not yield valid gain values because of insufficient statistics or unsuccessful Landau fits. These pads appear as missing channels in the initial gain map shown in the left figure.

To obtain a complete gain map for all pads, the gain values of these missing channels were replaced by the average gain of the two neighboring pads in the same layer. The resulting gain map after the interpolation procedure is shown in the right figure.

## Gain parameter update

The calibrated energy deposition is defined as

$$
\mathrm{cde} = (\mathrm{de} - \mathrm{offset}) \times \mathrm{gain},
$$

where the offset parameter was fixed to zero for the E72 analysis. Consequently, only the pad gain coefficients were updated during the gain calibration procedure.

For each pad $i$, the gain parameter was updated according to

$$
G_i^{\mathrm{new}} = G_i^{\mathrm{old}}\times \frac{\mathrm{MPV}_{\mathrm{ref}}}{\mathrm{MPV}_{i}},
$$

where MPV_i is the Landau most probable value obtained for pad $i$, and $\mathrm{MPV}_{\mathrm{ref}} = 200$ a.u. was chosen as the reference response level.

After establishing the selection criteria and interpolation procedure, the beam-through and HTOF calibration samples were merged and used together for the iterative gain extraction. In each iteration, the gain parameters were updated using the newly extracted MPV values and written back to the gain parameter file. The entire calibration chain, including hit selection, Landau fitting, missing-channel interpolation, and gain updating, was then repeated using the updated parameters.

This iterative procedure was continued until the gain map converged and no significant changes were observed between successive iterations.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/gain_iteration.png" width="45%"/>
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/cde_v260629.png" width="45%"/>
</div>

The final gain map obtained after the iterative calibration procedure is shown in the left figure. The corresponding MPV values obtained after applying the updated gain parameters are shown in the right figure.

The resulting gain parameters were then stored in the `TPCPRM` and used to calculate the calibrated energy deposition ($cde$) during the reconstruction process.

```
# Layer Row     ATY     p0      p1                                                                                                                                          
#                                                                                                                                                                           
########################################                                                                                                                                    
# TPC ADC : cde = (de-p0)*p1           #                                                                                                                                    
########################################                                                                                                                                    
   0    0    0     0.00000000     1.35199057                                                                                                                                
   0    1    0     0.00000000     1.35199057                                                                                                                                
   0    2    0     0.00000000     1.35199057                                                                                                                                
   0    3    0     0.00000000     1.35199057                                                                                                                                
   0    4    0     0.00000000     1.35199057                                                                                                                                
   0    5    0     0.00000000     1.35199057                                                                                                                                
   0    6    0     0.00000000     1.35199057                                                                                                                                
   0    7    0     0.00000000     1.35199057                                                                                                                                
   0    8    0     0.00000000     1.35199057
```