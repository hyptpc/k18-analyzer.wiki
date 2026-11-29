## Overview
The TPC raw-hit condition is checked before performing physics analysis to evaluate the overall data quality throughout the beam time.

Occasionally, detector readout problems caused by AsAd connection issues, initialization failures result in abnormal waveform patterns, such as flat ADC distributions as shown in the firgure below. Since these effects can influence detector performance and reconstruction quality, it is important to identify and document them before proceeding with further analysis.

This procedure provides a run-by-run assessment of the raw TPC data and serves as the first step of data validation. The results are used as a reference for detector performance monitoring, reconstruction studies, efficiency evaluations.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_run02278_pad1517.png" width="40%"/>
</div>

| Run | Problem | Checked run | Momentum |
|---|---|---:|---|
| 2263 - 2388 | AsAd 3,11 | 2264 | 735 |
| 2408 - 2441 | AsAd 3,11 | 2408 | 735 |
| 2447 - 2468 | - | 2449 | 735 |
| 2485 - 2634 | - | 2487 | 735, calib,715 |
| 2647 - 2655 | - | 2651 | 715 |
| 2680 - 2806 | - | 2686 | 715,755 |
| 2815 - 2828 | - | 2818 | 790 |
| 2833 - 2837 | AsAd 3,19 | 2836 | 790 |
| 2841 - 2875 | AsAd 3 | 2842 | 790,933 |
| 2883 - 2935 | AsAd 19 | 2893 | 685,814 |
| 2939 - 2952 | AsAd 11,19 | 2940 | 842,cosmic |
| 2977 - 3044 | AsAd 11 | 2979 | 645,665,870 |
| 3723 - 3736 | AsAd 19 | 3732 | 964 |
| 3739 - 3746 | AsAd 19 | 3745 | 964,1144 |
| 3753 - 3781 | - | 3777 | 735 |
| 3829 - 3876 | - | 3835 | 902,933,814 |

## Single-time-bucket spikes
Occasionally the waveform of a pad has a spike in one time bucket only (100 - 2600 ADC above the baseline, both neighbouring buckets at the baseline), independent of real signals.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/waveform_spike.png" width="80%"/>
</div>

Spikes higher than 100 ADC (time bucket 20 - 150), 200k events per run:

| Run | Events with a spike / 1000 events | AsAd |
|---|---:|---|
| 2447 | 6.9 | 30, 6, 18, 26, 14 (third AsAd of each CoBo) |
| 4328 | 0.56 | mostly 30 (last AsAd) |

The spikes do not become TPC hits: none of them has a hit in TPCHit at the spike time (4328: 0 / 125; 2447: 7 / 1471, all from noisy pads in AsAd 6, not from a clean spike).
