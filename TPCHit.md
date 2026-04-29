
## Decode raw hits of CoBo clock data

This step stores the basic information required for the CoBo clock-time correction.

For each CoBo, only the first clock hit is selected from the decoded hits. Here, the first hit is defined as the hit with the minimum timing value among the clock hits in the same CoBo.

The selected hit is then processed following the procedure described in [[CoBo Clocktime Phaseshift Correction#CoBo Clock Time]].

The resulting clock time is stored in `clkTpc`, and the corresponding CoBo ID is stored in `cobo_id`.

These values are later used to build the residual-y versus CoBo clock-time distribution and to determine the clock phase correction parameters for each CoBo.

## Decode TPC Hits

### Baseline Correction

The TPC hits are decoded from the raw waveform.

In this step, it is first determined whether baseline correction should be applied. If disabled, the original waveform without baseline correction is directly deep-copied for further processing. If enabled, the waveform is corrected accordingly to remove pedestal offsets. The detailed procedure for the baseline correction is described in [[Baseline Correction]].

### Store Raw Hit Info


***

npadTpc : 

nhTpc : 

browTpc

blayerTpc

brmsTpc

tirg_pat

trig_flag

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

clkTpc

cobo_id

***
