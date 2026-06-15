Baseline fitting is needed to clearly separate noise and signal peaks in TPC waveforms.

### Baseline definition
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_evt1.png" width="90%"/>
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_evt2.png" width="90%"/>
</div>
The baseline is defined as a signal-free waveform and represents the typical noise pattern of the event. This noise pattern changes on an event-by-event basis. In the gate-open and gate-close regions, where no physical drift signal is expected, coherent electronic noise structures are clearly observed. The figure above shows example baseline waveforms from four AGET chips belonging to the same AsAd unit for two different events.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_unit.png" width="90%"/>
</div>

The waveform shape is often similar among channels connected to the same AsAd unit due to shared electronics resources and common-mode noise contributions as shown in the picture below. Since each AsAd contains four AGET chips, a more detailed AGET-wise treatment could also be considered.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_aget.png" width="90%"/>
</div>

At present, the analyzer does not apply dedicated AsAd-wise or AGET-wise baseline corrections. Instead, only an event-by-event baseline correction is performed using the baseline region of each waveform before hit finding and dE extraction.


## Selecting candidate waveforms

To construct a representative waveform for baseline correction, all pad waveforms in an event are first scanned and filtered according to several selection criteria.

First, all pad waveforms in an event are scanned. Only waveforms with RMS larger than `MinBaseRMS`(=10 from E72) are selected.
Waveforms with RMS smaller than about 10 ADC are usually dead channels. They do not represent real noise behavior and are excluded.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/minbaserms_10.png" width="30%"/>
</div>

The TPC frame region is excluded from the baseline estimation because its noise characteristics differ from those of the active pads. As seen in the figure, the frame region exhibits distorted noise structures compared to the uniform baseline.
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/GEM_frame.jpg" width="20%"/>
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/noise_pad.png" width="30%"/>
</div>
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_fadc_frame.png" width="50%"/>
</div>

## Choosing the baseline waveform

Among the selected waveforms :
* Compute maxADC - meanADC for each waveform
* Select the waveform with the smallest value

This waveform has **minimal signal contamination**. It is taken as the baseline waveform for the event.
A histogram is built from this waveform. This histogram becomes the baseline template. The plot below shows the collection of waveforms selected as baseline candidates using the procedure described above.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_baseline.png" width="50%"/>
</div>


## Fitting function

The fitting function is:

$$f(x) = p_0 + p_1 \cdot h(x + p_2)$$

where:
* p0 : ADC offset
* p1 : scale factor
* p2 : timebucket shift
* h(x) : baseline histogram template

The baseline fitting region is the gate close part of the waveform.
This region shows the noise shape most clearly, which improves the fitting quality and stability.
It corresponds to time bucket 150–170.(`TimeBucketTPC`)

The baseline histogram is used to fit all pad waveforms in the same event. Only fitting parameters are adjusted for each pad.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_fitting.png" width="30%"/>
</div>
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_fit_param.png" width="50%"/>
</div>
Typically the fitting parameters show the following distributions: p0 follows a Gaussian distribution centered around 500, p1 follows a Gaussian distribution centered around 1, and p2 shows a discrete distribution, mainly taking values around −1, 0, and 1.

## Peak Searching
Before performing the peak search, a quality cut is applied based on the RMS of the waveform after baseline correction.

If the RMS calculated over the full time bucket range is smaller than the user-defined threshold `MinRmsTPC`, the waveform is discarded. Such waveforms are typically considered to originate from dead or inactive channels.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_cor_rms.png" width="50%"/>
</div>

### Peak candidate search

Peak candidates are found using TSpectrum over the full time bucket range (0–170) with the following settings:
* sigma = 3
The smoothing width used in the peak search algorithm.
* threshold = 0.4
The minimum relative peak height required to identify a peak.
Only peaks with amplitudes larger than 40% of the maximum signal amplitude in the waveform are selected.

These criteria suppress noise-induced fluctuations and retain significant signal peaks.

### Peak fitting with Gumbel functions

The peak candidates obtained from TSpectrum are fitted using Gumbel functions. Each peak candidate is modeled by a single Gumbel distribution.

To improve efficiency and focus on the relevant signal region, the fitting is performed within a restricted time bucket range.

User-defined limits (`TimeBucketTPC`'s min and max values) are applied to reject waveforms where peaks appear outside the valid time window. In addition, the fitting range is dynamically adjusted based on the positions of the detected peaks. The fitting starts from a point near the onset of the first peak and ends slightly beyond the last peak, avoiding regions of the waveform that do not contribute to the signal (such as pre-signal baseline or irrelevant tail regions).

Each peak candidate is modeled by a single Gumbel distribution, and the total fitting function is the sum of all Gumbel components plus a constant pedestal.

The Gumbel function used for each peak is:

$$G(x) = A \cdot \exp\left( -\frac{x-\mu}{\beta} \right)
\cdot \exp\left[ -\exp\left( -\frac{x-\mu}{\beta} \right) \right]$$

where:
* A is the amplitude
* $\mu$ is the peak position (time bucket)
* $\beta$ is the width (scale parameter)

The total fitting function is written as:

$$f(x) = \sum_i G_i(x) + C$$

where C is a constant pedestal term.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/gumbel_fit.png" width="50%"/>
</div>

### Hit Selection
After the peak fitting, a quality cut is applied to ensure the reliability of the extracted hits.

If the fitted peak amplitude is smaller than the user-defined threshold `MinDeTPC`, or if the fitted sigma is smaller than 2.5, the corresponding hit is discarded. These conditions suppress low-amplitude or excessively narrow peaks, which are likely to originate from noise rather than physical signals. In the sigma distribution, the values are observed to be truncated at around 10. This is because the sigma corresponds to the parameter obtained from the Gumbel fitting, where an upper limit of 10 is imposed on the sigma parameter.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_de.png" width="40%"/>
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_sigma.png" width="40%"/>
</div>