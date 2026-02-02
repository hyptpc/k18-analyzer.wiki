# **Baseline correction (TPC waveform)**

Baseline fitting is needed to clearly separate noise and signal peaks in TPC waveforms.

**Baseline definition**

The baseline is defined as a signal-free waveform. It represents the typical noise pattern of the event.

**Selecting candidate waveforms**

First, all pad waveforms in an event are scanned. Only waveforms with RMS larger than **MinBaseRMS(=10 from E72)** are selected.
Waveforms with RMS smaller than about 10 ADC are usually dead channels. They do not represent real noise behavior and are excluded.


**Choosing the baseline waveform**

Among the selected waveforms :
* Compute maxADC - meanADC for each waveform
* Select the waveform with the smallest value

This waveform has minimal signal contamination. It is taken as the baseline waveform for the event.
A histogram is built from this waveform. This histogram becomes the baseline template.

**Applying the baseline to all pads**

The baseline histogram is used to fit all pad waveforms in the same event.
Only fitting parameters are adjusted for each pad.

Fitting function

The fitting function is:

$$f(x) = p_0 + p_1 \cdot h(x + p_2)$$

where:
* p0 : ADC offset
* p1 : scale factor
* p2 : timebucket shift
* h(x) : baseline histogram template

This allows the same baseline shape to be aligned and scaled for each pad.