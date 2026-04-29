
## Decode raw hits of CoBo clock data
```
RawData::DecodeHits("COBO")
```

This step stores the basic information required for the CoBo clock-time correction.

For each CoBo, only the first clock hit is selected from the decoded hits. Here, the first hit is defined as the hit with the minimum timing value among the clock hits in the same CoBo.

The selected hit is then processed following the procedure described in [[CoBo Clocktime Phaseshift Correction#CoBo Clock Time]].

The resulting clock time is stored in `clkTpc`, and the corresponding CoBo ID is stored in `cobo_id`.

These values are later used to build the residual-y versus CoBo clock-time distribution and to determine the clock phase correction parameters for each CoBo.

## Decode TPC Data
### Raw Waveform Quality Check
```
TPCEventAnalyzer::TPCRawHit()
```

This step stores the basic properties of the raw waveform before applying baseline fitting.

It is used to examine the overall characteristics of the waveform, such as the mean value, maximum or minimum ADC values, and the position of the maximum ADC. These quantities provide a quick overview of the signal and noise conditions in the data.

By inspecting these variables, one can check whether features such as gate noise timing are consistent across events, and identify abnormal runs by evaluating quantities like the RMS of the waveform. 
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_raw_fadc.png" width="80%"/>
</div>

### Baseline Correction
```
TPCRawData::DecodeTPCHits()
└── TPCRawData::CorrectBaselineTPC()
```

The TPC hits are decoded from the raw waveform.

In this step, it is first determined whether baseline correction should be applied. If disabled, the original waveform without baseline correction is directly deep-copied for further processing. If enabled, the waveform is corrected accordingly to remove pedestal offsets. The detailed procedure for the baseline correction is described in [[Baseline Correction]]. The pad used for the baseline estimation is stored in `blayerTpc` and `browTpc`, and the RMS of the baseline is stored in `brmsTpc`.

### Corrected Waveform Quality Check
```
TPCEventAnalyzer::TPCCorHit()
```
This step performs waveform quality checks after baseline fitting, similar to the checks applied to the raw waveform.

Since the waveform has already been baseline-corrected, the fitting quality can be evaluated by inspecting the baseline fitting parameters ([[Baseline Correction#Fitting function]]) and the resulting waveform properties. If the baseline fitting fails or becomes unstable, quantities such as the maximum ADC, mean ADC, and RMS can change significantly.

In this step, only pads for which the baseline correction has been successfully applied are considered, excluding those used for the baseline estimation itself. The number of such pads is stored in `npadTpc`.

Therefore, these variables are checked to confirm that the baseline correction was applied properly and to identify events or runs with abnormal fitting behavior.
<div align="center">
     <img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/tpc_cor_hist.png" width="80%"/>
</div>

### Decode TPC Hits
```
TPCAnalyzer::DecodeTPCHits
├── TPCHit::DoFit()
└── TPCHit::Calculate()
```
If the number of pads (`npadTpc`) exceeds the user-defined threshold `MaxMultiHitTPC`, the event processing is terminated at this stage. 

***

nhTpc : 


layerTpc

rowTpc

padTpc

pedTpc

rmsTpc

rawrmsTpc

deTpc

sigmaTpc

tTpc

chisqrTpc

cdeTpc

ctTpc

dlTpc


***
