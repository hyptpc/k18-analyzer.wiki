### Baseline correction

Baseline fitting is needed to clearly separate noise and signal peaks in TPC waveforms.

**Baseline definition**

The baseline is defined as a signal-free waveform. It represents the typical noise pattern of the event.

**Selecting candidate waveforms**

First, all pad waveforms in an event are scanned. Only waveforms with RMS larger than _**MinBaseRMS(=10 from E72)**_ are selected.
Waveforms with RMS smaller than about 10 ADC are usually dead channels. They do not represent real noise behavior and are excluded.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/minbaserms_10.png" width="30%"/>
</div>

Also the TPC frame region is explicitly excluded. The noise shape in the TPC frame region is different from the normal baseline.
If included, it degrades the baseline fitting quality.
<div align="center">
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/GEM_frame.jpg" width="20%"/>
  <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/noise_pad.png" width="30%"/>
</div>

**Choosing the baseline waveform**

Among the selected waveforms :
* Compute maxADC - meanADC for each waveform
* Select the waveform with the smallest value

This waveform has minimal signal contamination. It is taken as the baseline waveform for the event.
A histogram is built from this waveform. This histogram becomes the baseline template.

**Fitting function**

The fitting function is:

$$f(x) = p_0 + p_1 \cdot h(x + p_2)$$

where:
* p0 : ADC offset
* p1 : scale factor
* p2 : timebucket shift
* h(x) : baseline histogram template

The baseline fitting region is the gate close part of the waveform.
This region shows the noise shape most clearly, which improves the fitting quality and stability.
It corresponds to time bucket 150–170.(_**TimeBucketTPC**_)

The baseline histogram is used to fit all pad waveforms in the same event. Only fitting parameters are adjusted for each pad.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_fitting.png" width="30%"/>
</div>
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_fit_param.png" width="50%"/>
</div>
Typically the fitting parameters show the following distributions: p0 follows a Gaussian distribution centered around 500, p1 follows a Gaussian distribution centered around 1, and p2 shows a discrete distribution, mainly taking values around −1, 0, and 1.

### Peak Searching
