## Overview
The TPC raw-hit condition is checked before performing physics analysis to evaluate the overall data quality throughout the beam time.

Occasionally, detector readout problems caused by ASAD connection issues, initialization failures, or other electronics-related instabilities result in abnormal waveform patterns, such as flat ADC distributions or distorted baseline structures. Since these effects can influence detector performance and reconstruction quality, it is important to identify and document them before proceeding with further analysis.

This procedure provides a run-by-run assessment of the raw TPC data and serves as the first step of data validation. The results are used as a reference for detector performance monitoring, reconstruction studies, efficiency evaluations, and the interpretation of analysis results.

The figure below shows a typical ADC distribution as a function of time bucket for all TPC raw hits. Deviations from the expected waveform structure can be used to identify abnormal detector behavior and potential readout issues.

<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/baseline_run02278_pad1517.png" width="40%"/>
</div>