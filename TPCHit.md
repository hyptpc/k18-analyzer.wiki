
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

### Hit Reconstruction
```
TPCAnalyzer::DecodeTPCHits
├── TPCHit::DoFit()
└── TPCHit::Calculate()
    ├── TPCParamMan::GetCDe()
    ├── TPCParamMan::GetCTime()
    ├── TPCParamMan::GetCClock()
    ├── TPCParamMan::GetDriftLength() 
    └── TPCPositionCorrector::Correct()
```
If the number of pads (`npadTpc`) exceeds the user-defined threshold `MaxMultiHitTPC`, the event processing is terminated at this stage. 
Peak candidates are searched using the method described in [[Baseline Correction#Peak Searching]].

For each identified peak, hit properties are updated and stored. The pad information of each hit is recorded using `rowTpc`, `layerTpc`, and `padTpc`.

Basic waveform properties are also stored: the mean ADC value over the full time bucket range (0–170) is stored in `pedTpc`, and the RMS is stored in `rmsTpc`. In addition, the RMS of the raw waveform before baseline fitting is stored in `rawrmsTpc`.

Immediately after peak search and fitting (before applying corrections), the extracted peak parameters are stored as:

- `deTpc`: peak amplitude (deposited energy)

- `tTpc`: peak timing (time bucket)

- `sigmaTpc`: fitted peak width

- `chisqrTpc`: fit quality

After applying detector corrections using `TPCPRM`, the corrected quantities are stored as (see [[Hit Calibration]] for details):

- `cdeTpc`: corrected deposited energy

- `ctTpc`: corrected timing (including [[CoBo Clocktime Phaseshift Correction]])

- `dlTpc`: drift length calculated from the corrected timing

Using these corrected values, the final hit position is determined.
The total number of reconstructed hits is stored in `nhitTpc`.

> **Note**  
> The parameters in `TPCPRM` at this stage are preliminary. Final calibration is performed later at the DST level using the raw data, and the calibrated parameters are then re-applied during the analysis. Therefore, the values used here serve only as an initial estimate for hit reconstruction.

### Macro

```sh
$ ./runmanager/run.py runlist/foobar.yml # First, create a root file.
$ ./macro/tpchit-rawhist.py runlist/foobar.yml
```

## tpchit/v3 progress
- E72Physics_735_4 : done
- E72Physics_735_5 : done
- E72Physics_735_6 : done
- E72Physics_735_7 : ongoing
- E72Physics_735_8 : done
- E72Physics_755_1 : ongoing
- E72Physics_715_1 : done
- E72Physics_715_2 : done
- E72Physics_715_3 : done
- E72Physics_715_4 : done
- E72Physics_715_5 : ongoing
- E72Physics_685_1 : done
- HTOF_Calib_HSOff : done
- HTOF_Calib_HSOn : done
- BeamThrough : done

