The `analyzer.conf` is used to configure various parameters for analysis.

```yml
# param/conf/analyzer_e73_2024.conf 
UNPACK:         param/UNPACK/unpacker.xml
DIGIT:          param/DIGIT/digit_data_e73_20240505.xml
CMAP:           param/CMAP/channel_map_e73_20240505.xml
#
DCGEO:          param/DCGEO/DCGeomParam_e73_2024_0
DCTDC:          param/DCTDC/DCTdcParam_0
DCDRFT:         param/DCDRFT/DCDriftParam_0
#
HDPRM:          param/HDPRM/HodoParam_1_040_049
HDPHC:          param/HDPHC/HodoPHC_0
#
USER:          param/USER/UserParam_0
```


## Each parameter
### UNPACK
Parameters related to unpacker decoding.

| key | description |
| --- | - |
| skip | number of events to skip |
| max_loop | number of events to decode (-1 means unlimited) |
| cout | standard output destination |
| cerr | standard err destination |
| tout | tag summary output destination |
| esc | escape sequence switch |
| print_cycle | cycle to print number of events |

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<unpacker xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
          xsi:noNamespaceSchemaLocation="schema/unpacker.xsd">

  <control>
    <skip>        0         </skip>
    <max_loop>    -1        </max_loop>
    <cout>        std::cout </cout>
    <cerr>        std::cerr </cerr>
    <tout>        std::cout </tout>
    <esc>         on        </esc>
    <print_cycle> 10000       </print_cycle>

    <error_check>
      <format check="false"/>
      <slip check="false"/>
      <disagreement
         local="false"
         event="false"
         spill="false"/>
      <show
         all="true"
         always="false"
         char_true="!" char_false="."/>
    </error_check>

  </control>

</unpacker>
```

### DIGIT

### CMAP

### DCGEO
[[DCGEO]]
### DCTDC
[[DCTDC]]
### DCDRFT
[[DCDRFT]]
### HDPRM

### HDPHC

### TPCPRM
[[Hit Calibration]]

### USER

**TPCHit**
|parameter | value(min)| value(max) | description|
|-|-|-|-|
|BaselineCorrectionTPC|1 ||[[TPCHit#Baseline Correction]]|
|MaxMultiHitTPC| 2000||[[TPCHit#Hit Reconstruction]]|
|MinDeTPC|20| |[[Baseline Correction#Hit Selection]]|
|MinRmsTPC|10||[[Baseline Correction#Peak Searching]]|
|MinBaseRmsTPC|10||[[Baseline Correction#Selecting candidate waveforms]]|
|TimeBucketTPC|15|150|[[Baseline Correction#Fitting function]]<br>[[Baseline Correction#Peak fitting with Gumbel functions]]|
|NumOfTimeBucket|170||The waveform consists of 170 time buckets. With a sampling interval of 80 ns(12.5 MHz) per bin, the total time window corresponds to 13.6 μs.|

**TPC Tracking**
|parameter | value| tuning | usage|
|-|-|-|-|
|MinCDeTPC| 50|[[Parameter Tuning#MinCDeTPC]]|[[DstTPCHelixTracking#Hit, Cluster Reconstruction]]|
|MinLayerTPC| 5 |[[Gain Calibration#Beam-through Run Analysis]]|[[Track Search (Hough Transform)]]|
|BeamThroughTPC|0||1 : Beam tracks passing through the TPC are not explicitly tagged<br>0 : K18 matching and beam/accidental track tagging are enabled|
|ExclusiveTracking|0||1 : Each TPC track is refitted while excluding its own hit from the fit one at a time. The corresponding exclusive residuals and track parameters are then calculated. <br>0 : The standard inclusive fit is used.|

**TPC Cluster**
|parameter | value| tuning |
|-|-|-|
|MaxYDifClusterTPC| 10|[[Parameter Tuning#Cluster parameters]]|
|MinClusterDeTPC| 50|[[Parameter Tuning#Cluster parameters]]|

**TPC Hough Transformation**
|parameter | value|tuning | description|
|-|-|-|-|
|MaxHoughWindow|10|[[Parameter Tuning#Hough Window]]|[[Track Search (Hough Transform)#Helix-track#Hit Association]]<br>[[Track Search (Hough Transform)#Helix-track#Track Construction]]|
|MaxHoughWindowY|10|[[Parameter Tuning#Hough Window]]|[[Track Search (Hough Transform)#Straight-track#Hit Association]]<br>[[Track Search (Hough Transform)#Helix-track#Track Construction]]|

**TPC Vertex**
|parameter | value| tuning |description|
|-|-|-|-|
|VertexScanRange|100|[[Parameter Tuning#VertexScanRange]]|[[Vertex Search#Closest Approach Search]]|

**TPC Resolution**
|parameter | value| description|
|-|-|-|
|TPC_Dt|0.18||
|TPC_sigma0|0.204||
|MomResScale|1.35||
|dZResScale|1.5||
|PhiResScale|1||