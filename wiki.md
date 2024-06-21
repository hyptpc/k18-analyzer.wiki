---
stylesheet: https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/2.10.0/github-markdown.min.css
body_class: markdown-body
pdf_options:
  format: A4
  margin: 30mm 20mm
  displayHeaderFooter: true
  headerTemplate: |-
    <style>
      section {
        margin: 0 auto;
        font-family: system-ui;
        font-size: 11px;
      }
    </style>
    <section>
    </section>
  footerTemplate: |-
    <section>
      <div>
        <span class="pageNumber"></span>
        <!-- /<span class="totalPages"></span> -->
      </div>
    </section>
---

<script async src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/2.7.0/MathJax.js?config=TeX-AMS_CHTML"></script>
<script type="text/x-mathjax-config">
 MathJax.Hub.Config({
 tex2jax: {
 inlineMath: [["$","$"] ],
 displayMath: [ ['$$','$$'], ["\\[","\\]"] ]
 }
 });
</script>
# k18-analyzer wiki 

<div style="text-align: right;">2024-06-21 4b1fbc0</div>

## Home
<a id=Home></a>
Welcome to the k18-analyzer wiki!  
Click here for the [PDF](https://github.com/hyptpc/k18-analyzer/wiki/wiki.pdf) version.

* [README](#README)
* [DstAnalysis](#DstAnalysis)
* [Common](#Common)
  * [Conf](#Conf)
  * [Status](#Status)
  * [BeamFlag](#BeamFlag)
* [Hodoscope](#Hodoscope)
  * [HDPRM](#HDPRM)
  * [TimeWalk](#TimeWalk)
  * [HDPHC](#HDPHC)  
* [DCTracking](#DCTracking)
  * [DCTDC](#DCTDC)
  * [DCDRFT](#DCDRFT)

# 1. README
<a id=README></a>
k18-analyzer
============

K1.8(BR) analyzer

## Environment variables

Example setting in .bashrc.

```sh
module load gcc/830
module load git/2260
. /opt/python-3.7/etc/profile.d/conda.sh
. /group/had/sks/software/root/6.22.08/bin/thisroot.sh
```

Since PATH to unpacker is specified in Makefile, it is unnecessary to be set.

## Anaconda setting

To use Python,
it is necessary to build the Anaconda local environment once using the `conda` command as follows.
Note that it is recommended to use `conda install` instead of `pip install` in the anaconda environment.

```sh
$ conda create -n py37 python=3.7 # py37 is an example name
$ conda activate py37
$ conda install numpy psutil pyyaml rich
```

Add the following line in .bashrc to activate your environment.

```sh
conda activate py37
```

If the prompt header of conda is annoying, add the following line in .condarc.

```yaml
changeps1: False
```

## Build and Run analyzer

By default, usr is empty and is created by copying from example.
User part is removed from git management because it will be changed frequently by each user.
First, run the script that copies from example to usr. And make.
To use the same runmanager, the runtime arguments are the same structure as in K1.8.

```sh
cd e73_2024
cp Makefile.org Makefile
sh script/copy-example-to-user.sh
make
./bin/RawHist param/conf/analyzer_e73_2024.conf \
  /group/had/knucl/e15/e73_data/run91/run00117.dat.gz \
  tmp.root
```

Ctrl-C will terminate the analysis.

## Use runmanager

__runmanager__ is a script for managing jobs on KEKCC.
Prepare runlist.yml by referring to the example.yml.
Note that the indentation determines the nest depth in yaml.

```yml
#
# RUN LIST (YAML format)
#
# The allowed keys are
#   queue  <- bsub queue (eg. s, l, etc...)
#   unit   <- dividing event unit
#   nporc  <- number of process for merging
#             (must be less than 20)
#   buff   <- intermediate root files will be placed here
#             if nproc is more than 2
#   bin    <- path to executable binary
#   conf   <- path to conf directory/file from the work directory
#   data   <- path to data directory/file
#   root   <- path to the output ROOT output directory/file
#   fig    <- path to figure pdf/png files only used for macro
#
# Be careful of the indent rule
# because YAML format is sensitive to it.
# Some problems will happen
# if there is no default setting declaration.
#

#____________________________________________________
# work directory path
# The following paths must be relative to this path

WORKDIR: ~/k18analyzer/pro

#____________________________________________________
# default setting
# default setting MUST have all items.
# This setting will be inherited unless you explicitly set values
# for the individual cases.

DEFAULT:
  queue: s
  unit:  100000
  nproc: 1
  buff:  /group/had/sks/Users/user/buffer
  bin:   ./bin/Hodoscope
  conf:  ./param/conf/analyzer_default.conf
  data:  ../data
  root:  ../rootfile
  fig:   ../fig/hodo

#____________________________________________________
# Individual settings
# If you want to adapt the default setting to some runs,
# you only have to list keys.

RUN:

  test: # Any keys are OK unless it overlaps.
    bin:  ./bin/Hodoscope
    conf: ./param/conf/analyzer_default.conf
    data: ./test.dat.gz
    root: ./test.root

  3838:
  # The default setting will be adapted.
  # In this case run03838.dat(.gz) will be loaded.

  3800: # ./param/conf/analyzer_03800.conf will be loaded.
    bin:  ./bin/KuramaTracking
    conf: ./param/conf
    data: ./tmp_data

  hodo:
    data: ../data/run03800.dat.gz
```

Run run.py.
Note that the process runs until all jobs have finished.
Ctrl-C kills all jobs and terminates the process.

```sh
./runmanager/run.py runmanager/runlist/foo.yml
```

Run monitor.py on another tty to see the progress of the jobs.
The job status is updated in the "stat" directory, using the same name as the runlist in json format.

```sh
./runmanager/monitor.py runmanager/stat/foo.json
```

## Macro

Macro to list RawHist histograms in single pdf.

```sh
./macro/rawhist.py runmanager/runlist/foo.yml
```



# 2. DstAnalysis
<a id=DstAnalysis></a>
This analyzer is based on the policy of DST analysis. (Data Summary Table)

In `usr` part, decoding is performed from the raw data to extract information of each detector.
The main purpose is to perform parameter adjustment and tracking analysis, and the final physical analysis is not reached here.

In `dst` part, the root file created by `usr` is used as input for analysis.
In this way, parameter adjustment and analysis time is reduced.

Basically, the histograms are used to adjust the parameters, and the tree is carried over to the next `dst`.
Cut conditions for hits and events are in `dst`. It is not recommended to use trees in macros except for simple checks.

Below is the conceptual flowchart in mind at E42.
![](https://github.com/hyptpc/k18-analyzer/wiki/fig/flowchart.png)



# 3. Common
<a id=Common></a>
## Version

The version of the analyzer code is recorded in a TNamed object, `git`, which can be checked with `git->Print()`.

```
$ root tmp.root
root [1] git->Print()
OBJ: TNamed	git	
commit d9a8b36995428d386d33d69e2863e9de794ea571
Author: Shuhei Hayakawa <shuhei.hayakawa.c8@tohoku.ac.jp>
Date:   Wed May 22 14:28:01 2024 +0900

    Add params.

```

## Parameter files

All parameter files are recorded in a directory named `param` in the root file.
They are written as `TMacro` with the key in the conf file as the name.

```
root [2] param
(TDirectoryFile *) 0x4c8fde0
root [3] param->cd()
(bool) true
root [4] .ls
TDirectoryFile*		param	param
 KEY: TMacro	BLDCWire;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/BLDCWire/BLDCWire_1
 KEY: TMacro	CDCASD;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/CDCWire/ASDMap
 KEY: TMacro	CDCGeom;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/CDCWire/CDCGeom
 KEY: TMacro	CDCPHC;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/CDCXT/CDCPHC_1
 KEY: TMacro	CDCXT;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/CDCXT/CDCXT_0
 KEY: TMacro	CDSPHC;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/CDSPHC/CDSPHC_0
 KEY: TMacro	CDSPRM;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/CDSPRM/CDSParam_0
 KEY: TMacro	CMAP;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/CMAP/channel_map_e73_20240505.xml
 KEY: TMacro	CONF;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/runmanager/tmp/tmpb83e4qta/e73-tofstudy-hodoscope_run00456_Hodoscope_0.conf
 KEY: TMacro	DCGEO;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/DCGEO/DCGeomParam_e73_2024_0
 KEY: TMacro	DCTC;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/DCTC/DCTimeCorrBLDC.root
 KEY: TMacro	DCTDC;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/DCTDC/DCTDC_1_017
 KEY: TMacro	DETLIST;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/GEOM/Detectors_he3.list
 KEY: TMacro	DIGIT;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/DIGIT/digit_data_e73_20240505.xml
 KEY: TMacro	GeomBL;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/GEOM/GeomBL.param
 KEY: TMacro	GeomCDS;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/GEOM/GeomCDS.param
 KEY: TMacro	GeomHall;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/GEOM/GeomHall_e73first.param
 KEY: TMacro	HDPHC;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/HDPHC/HodoPHCParam_00456
 KEY: TMacro	HDPRM;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/HDPRM/HodoParam_00456
 KEY: TMacro	RESOL;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/RESOL/ReslMap_standard.param
 KEY: TMacro	TM;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/TM/TransferMatrix.param
 KEY: TMacro	UNPACK;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/runmanager/tmp/tmpb83e4qta/e73-tofstudy-hodoscope_run00456_Hodoscope_0.xml
 KEY: TMacro	USER;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/USER/UserParam_0
 KEY: TMacro	XTMap;1	/gpfs/group/had/sks/Users/shuhei/work/k18analyzer/e73_2024/e73_2024/param/XTMap/XT_1_017
root [5] USER->Print()
#
# UserParam_0
#

#______________________________________________________________________________
# Hodo TDC	min	max
BHT_TDC		1230000	1250000
BHT_TDC_Pi	1230000	1240000
BHT_TDC_K	1240000	1250000
AC_TDC		980	1080
#AC_TDC		640000	680000
T1_TDC		1150000	1200000
T0_TDC		1200000	1250000
...
```


# 3.1 Common-Conf
<a id=Conf></a>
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

$$$$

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

### DCTDC

### DCDRFT

### HDPRM

### HDPHC

### USER



# 3.2 Common-Status
<a id=Status></a>
In user programs, a histogram called `Status` is defined. 
This represents the progress of the event routine of the analysis.
A number from 0 to 20 is filled, and an event that fills 20 means that the analysis has progressed to the end.
While UserRawHist or UserHodoscope always fill 20 for every event, however, in tracking and complex analysis,
bad events may return in the middle of the analysis.


```cpp
Bool_t
ProcessNormal()
{

... something process ...

  EventAnalyzer evAna;

  HF1("Status", 0);
  evAna.TriggerFlag(rawData);

  HF1("Status", 1);

  // BeamFlag
  beam_flag = evAna.BeamFlag(rawData);

  evAna.HodoRawHit(rawData);
  evAna.HodoRawHit(rawData, beam_flag);

  HF1("Status", 2);

... something process ...

  HF1("Status", 6);

  for(Int_t ihodo=kBHT; ihodo<kNumHodo; ++ihodo){
    auto n = NameHodo[ihodo];
    for(Int_t i=0, nh=hodoAna.GetNClusters(n); i<nh; ++i){
      const auto& cl = hodoAna.GetCluster(n, i);
      cl_seg[n].push_back(cl->MeanSeg());
      cl_de[n].push_back(cl->DeltaE());
      cl_time[n].push_back(cl->CTime());
      cl_tdif[n].push_back(cl->TimeDiff());
      cl_size[n].push_back(cl->ClusterSize());
    }
  }

  time0 = hodoAna.Time0();
  btof0 = hodoAna.Btof0();
  ftof0 = hodoAna.Ftof0();

  HF1("Status", 20); // <- This means that the analysis has progressed to the end.

  return true;
```

![](https://github.com/hyptpc/k18-analyzer/wiki/fig/Status.png)



# 3.3 Common-BeamFlag
<a id=BeamFlag></a>
BeamFlag is defined to identify beam particles.
Basically, we use TriggerFlag, which is a coincidence flag created by hardware such as NIM or HUL.  
However, since the beam time of flight (BTOF) should be also used, a beam flag is additionally provided.

The flags are classified as *All*, *Pion*, *Kaon*, and *Unknown*.
A proton or p-bar beam is defined as *Kaon*.

```cpp
namespace beam
{
enum EBeamFlag {
  kAll, kPion, kKaon, /* kProton, */ kUnknown, kBeamFlag
};
const std::vector<TString> BeamFlagList{"", "_Pi", "_K", /* "_P" */};
}
```

BeamFlag uses the AC and BHT TDCs.
When the AC TDC is within the `AC_TDC` range of UserParam, `ac_hit` is set to true.  
There are two types of ranges, `BHT_TDC_Pi` and `BHT_TDC_K`. 
When the BHT TDC is within the ranges, set `btof_pi` and `btof_k` to true in the same way, respectively.

Then, if `ac_hit && btof_pi`, it is identified as *Pion*.
If `!ac_hit && btof_k`, it is identified as *Kaon*.
Otherwise, it is set to *Unknown*.

```cpp
beam::EBeamFlag
EventAnalyzer::BeamFlag(const RawData& rawData)
{
  Bool_t ac_hit = false;
  {
    static const Char_t* name = "AC";
    const auto& cont = rawData.GetHodoRawHC(DetIdAC);
    for(Int_t i=0, n=cont.size(); i<n; ++i){
      auto raw = cont[i];
      if(!raw) continue;
      for(Int_t j=0, m=raw->GetSizeTdcUp(); j<m; ++j){
        auto t = raw->GetTdcUp(j);
        if(gUser.IsInRange(Form("%s_TDC", name), t)){
          ac_hit = true; break;
        }
      }
    }
  }
  Bool_t btof_pi = false;
  Bool_t btof_k = false;
  // BHT
  {
    static const Char_t* name = "BHT";
    for(const auto& hit: rawData.GetHodoRawHC(name)){
      for(Int_t ud=0; ud<2; ++ud){
        for(Int_t i=0, n=hit->GetSizeTdcLeading(ud); i<n; ++i){
          auto t = hit->GetTdc(ud, i);
          if(gUser.IsInRange(Form("%s_TDC_Pi", name), t))
            btof_pi = true;
          if(gUser.IsInRange(Form("%s_TDC_K", name), t))
            btof_k = true;
        }
      }
    }
  }
  beam::EBeamFlag flag;
  if(ac_hit && btof_pi)
    flag = beam::kPion;
  else if(!ac_hit && btof_k)
    flag = beam::kKaon;
  else
    flag = beam::kUnknown;
  HF1("BeamFlag", beam::kAll);
  HF1("BeamFlag", flag);
  return flag;
}
```


# 4. Hodoscope
<a id=Hodoscope></a>
In Hodoscope, the analysis proceeds in the stages of `HodoRawHit`, `HodHit`, and `HodoCluster`,
and these histograms are all recorded for each BeamFlag.

## HodoRawHit

### ADC, TDC, and TOT

`HodoRawHit` has ADC and TDC information for hodoscope.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_ADC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_TDC.png" width="45%"/>

For BHT, Time Over Threshold (TOT) is recorded using the comparator output instead of ADC.
The unit of Raw TOT is also channel.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_RAW_TOT.png" width="45%"/>

### HitPattern, Multiplicity

In HodoRawHit, when TDC is in the range, it means a hit.
*HitPattern* is a distribution of hit segments and *Multiplicity* is the hit multiplicity in a event.
For both *HitPat* and *Multi*, *OR* and *AND* of up/down are prepared. However, coincidence timing is not checked.  
Basically, these are almost the same distribution.
They can be different if there are hot or dead channels.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_HitPat_OR_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_HitPat_AND_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Multi_OR_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Multi_AND_Pi.png" width="45%"/>

## HodoHit

### DeltaE, Time

`HodoHit` has *DeltaE* and *Time* information converted from ADC and TDC using HDPRM parameters.
A hit, i.e., a TDC, is required, and in the case of both-sided readout detector,
the upper and lower coincidence is considered in the segment.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_DeltaE.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Time.png" width="45%"/>

Also for BHT, TDC is converted to Time. TOT is converted from channel to nanosecond, which is further converted to MIP as *DeltaE*.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_Time.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_DeltaE.png" width="45%"/>

In addition, it calculates *MeanTime* and *DeltaE* of the average of up and down.
While arithmetic mean is used for *Time*, geometric mean for *DeltaE*.
This is to cancel out the effect of light attenuation depending on the distance of light transmission.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0M_DeltaE.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0M_Time.png" width="45%"/>

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHTM_DeltaE.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHTM_Time.png" width="45%"/>


### HitPattern, Multiplicity

Also in HodoHit, there are *HitPat* and *Multi*.
The coincidence of up/down is taken into account.
In UserHodoscope, no cut is applied for *Time* and *DeltaE*.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Hit_HitPat_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_Hit_Multi_Pi.png" width="45%"/>

## Parameter tuning

First step is [HDPRM](#HDPRM).


# 4.1 Hodoscope-HDPRM
<a id=HDPRM></a>
General information is [Hodoscope](#Hodoscope).

HDPRM parameters are used to convert ADC and TDC to DeltaE and Time, respectively.
DeltaE is in units of MIP and Time is in nanoseconds.
The first five columns are keys, and the "AorT" field represents 0 for ADC and 1 for TDC.

These, ADC and TDC parameters can be adjusted independently and simultaneously.

## ADC to DeltaE

First, from the ADC, the characteristic quantities in the ADC are the pedestal and MIP-equivalent gain.
These are the parameters p0 (pedestal channel) and p1 (MIP channel), and are prepared for each counter, segment and UD in HDPRM.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
2       0       0       0       0       166.0716710776065       230.6473311641853
2       0       1       0       0       151.3547213355994       202.45557653774193
```

The conversion from ADC to *DeltaE* is shown in the following equation.
$$DeltaE = (ADC - p0) / (p1 - p0)$$
This normalizes the pedestal to 0 and the MIP to 1.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_ADC_HDPRM.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_DeltaE.png" width="45%"/>

## TOT to DeltaE

Only for BHT, *TOT* is used for *DeltaE* instead of ADC.
*TOT* in HodoHit is converted to nanoseconds, and is used to calculate *DeltaE*.
Since there is no pedestal in *TOT*, the p0 should be always set 0.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
1       0       0       0       0       0       9.132001757116548
1       0       1       0       0       0       8.894700797326974
```

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_TOT_HDPRM.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_BHT_DeltaE.png" width="45%"/>

## TDC to Time

Secondly, for TDC, the timing of certain particles you want to select is a characteristic quantity.
The scale factor of channels to nanosecond is fixed by the readout circuit.
So there is only one parameter p0 to be adjusted in the analysis.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
1       0       0       1       0       1232344.4109631162      -0.000939002
1       0       1       1       0       1234029.0286881467      -0.000939002
```

The conversion from TDC to *Time* is shown in the following equation.
$$Time = (TDC - p0) / p1$$
This normalizes the peak timing to 0 and the unit to nanoseconds.
Since we use a common-stop TDC, the sign is reversed with p1.  
For HRTDC, p1 is fixed to -0.000939002.
For MHTDC, p1 is fixed to -0.83333333.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_TDC_HDPRM.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Time.png" width="45%"/>

### T0 Offset (Cable Offset)

Subtracting BHT and T0 times and calculating BTOF, the distribution of time difference is not so narrow.
This is due to different offsets for different combinations of BHT and T0 segments. (In K1.8 it is called cable offset.)
It has a plus or minus offset depending on the T0 segment.
For each T0 segment, the offset is given so that the BTOF is zero.
This is a special parameter, `AorT=1` and `UorD=2`, given only for T0,
where p0 is the offset in nanosecond and p1 is fixed at 1.
After this adjustment, again, run Hodoscope.

```sh
#CId    PlId    SegId   AorT    UorD    p0                      p1
2       0       0       1       2       -0.7770496641793613     1.000000
2       0       1       1       2       -0.2424985830878047     1.000000
```

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_seg1_TimeOffset_Pi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/T0_seg2_TimeOffset_Pi.png" width="45%"/>

## Macros

Macros are provided to do the processes above. It is executed as follows with the run list yaml used for analysis as an argument.

```sh
$ python3 macro/hodo-bht-tdc.py runlist/foobar.yml (-u)
```

The histogram figure is placed in the directory of `fig` field in the runlist. The output parameter file is placed in `macro/tmp`. The option `--update, -u` updates the file in param.

In the end, the following is a list of things to do.

```sh
$ ./runmanager/run.py runlist/foobar.yml # First, create a root file.
$ ./macro/hodo-bht-tdc.py runlist/foobar.yml -u
$ ./macro/hodo-bht-tot.py runlist/foobar.yml -u
$ ./macro/hodo-t0-adc.py runlist/foobar.yml -u
$ ./macro/hodo-t0-tdc.py runlist/foobar.yml -u
$ ./runmanager/run.py runlist/foobar.yml # Recreate root file for DeltaE and Time.
$ ./macro/hodo-t0-offset.py runlist/foobar.yml -u
```

Next is [HDPHC](#HDPHC).


# 4.2 Hodoscope-TimeWalk
<a id=TimeWalk></a>
Even though the particles truly pass through the same time, the signal time varies with the pulse height. This is called **Time walk**.  
Simply if the signal shape follows

$$V(t) = At\exp(-t/\tau).$$
Here $A = V_{max} \cdot e/\tau$.

![](https://github.com/hyptpc/k18-analyzer/wiki/fig/timewalk.png)

## Correction function

To correct the time walk effect, it is necessary to determine the time that the signal exceeds the threshold, $t_{th}$.
Since it is difficult to solve the above equation for $t$,
let's approximate it by Taylor expansion to the first order term.

$$V(t) = At\exp(-t/\tau) \sim At(1-t/\tau)$$

If the pulse height is sufficiently greater than the threshold, $A \gg V_{th}$, then $\tau \gg t_{th}$.
Ignoring the $t^2$ term, we simply obtain a relation that $t_{th}$ is inversely proportional to $A$,

$$t_{th} \sim V_{th}/A.$$

If the pulse height is close to the threshold, $A \sim V_{th}$, then $\tau \sim t_{th}$.
In this case, the quadratic equation is solved to obtain

$$t_{th} \sim \frac{\tau}{2}\left(1-\sqrt{1-\frac{4V_{th}}{A\tau}}\right).$$

The time walk is inversely proportional to the square root of the pulse height. This relation is often used.


# 4.3 Hodoscope-HDPHC
<a id=HDPHC></a>
Previous is [HDPRM](#HDPRM).

HDPHC parameters are used for slewing correction using DeltaE and Time. In K1.8 we call Pulse Height Correction.
The first six columns are keys. The correction function changes depending on the `Type`.
`Type=0` is used when no correction is made, and `Type=1` is usually used when correction is made.
In that case, `nParam` is fixed to 3 and the correction function is as follows.

$$CTime = Time - p0/\sqrt{\mathrm{abs}(DeltaE - p1)} + p2$$

```sh
#CId  PlId  SegId UorD  Type  nParam  p0      p1      p2
1     0     0     0     1     3       4.780960  -0.283277  4.360471
1     0     1     0     1     3       5.078273  -0.127506  4.932970
```

$$$$

The figure on the right below is an example of fitting to determine the correction function.
Here, TProfile is created in the range of $\pm 4$ ns and fitted with it. See the macro `hodoscope-t0-phc.py` for how to do this.
Do not Fit TH2 directly.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Cor.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Cor_HDPHC.png" width="45%"/>

$$$$

See the CBTOF histogram to check the correlation is corrected.
A “C” at the beginning of CTime and CBTOF means that the slewing correction has been completed.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_Cor.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_T0_CCor.png" width="45%"/>

$$$$

Slewing correction using DeltaE is completed by doing this for both BHT and T0.
Finally, check CBTOF.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_CBtof0_deT0.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_CBtof0_deBtof0.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_CBtof0.png" width="45%"/>

$$$$

Similarly, the flight time between T0 and CVC is called Forward Time Of Flight, FTOF.
Parameters are also created for CVC to confirm FTOF.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_Hodoscope_for_wiki_CFtof0.png" width="45%"/>



# 5. DCTracking
<a id=DCTracking></a>
In DCTracking, the analysis proceeds in the stages of `DCRawHit`, `DCHit`, and `DCTracking`,
and these histograms are all recorded for each BeamFlag.

## DCRawHit

### TDC, and TOT

`DCRawHit` has *TDC* and *TOT* information for DCs.
The shape of the TDC distribution may be distorted because it is often noisy.

Example of *TDC* and *TOT*.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1b_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1b_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2a_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2a_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2b_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2b_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_TOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC2_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC2_TOT.png" width="45%"/>

$$$$

In the example above, BPC1 is noisy; the *TOT* distribution shows that there are many small *TOT* hits (noise).
To remove this, *TDC* and *TOT* cuts are provided in the analysis.
For simplicity, the *TOT* is treated as a channel in the DC analysis,
and the ranges of the *TDC* and *TOT* are set by channel in UserParam.

The information after the *TOT* cut is named *CTDC* and *CTOT*, respectively.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1b_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1b_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2a_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2a_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2b_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC2b_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_CTOT.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC2_CTDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC2_CTOT.png" width="45%"/>


### HitPattern, Multiplicity

In DCRawHit, when there is a TDC, it means a hit.
*HitPattern* is a distribution of hit segments and *Multiplicity* is the hit multiplicity in a event.
For both *HitPat* and *Multi*, *CHitPat* and *CMulti* are prepared, which means that the *TDC* and *TOT* cuts are applied.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_HitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Multi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CHitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CMulti.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_HitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Multi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_CHitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_CMulti.png" width="45%"/>

## DCHit

### DriftTime, DriftLength

`DCHit` has *DriftTime* and *DriftLength* information converted from TDC using DCTDC and DCDRFT parameters.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_DriftTime.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_DriftLength.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Hit_DriftTime.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Hit_DriftLength.png" width="45%"/>

### HitPattern, Multiplicity

Also in DCHit, there are *HitPat* and *Multi*.
They are almost the same as DCRawHit.
However, there is no “C” histograms, and hit selection is performed by *DriftTime* and *TOT* of UserParam.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_HitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_Multi.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Hit_HitPat.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BPC1_Hit_Multi.png" width="45%"/>

## Parameter tuning

First step is [DCTDC](#DCTDC).


# 5.1 DCTracking-DCTDC
<a id=DCTDC></a>
General information is [DCTracking](#DCTracking).

DCTDC parameters are used to convert TDC to DriftTime in nanoseconds.
The first three columns are keys.

## TDC to DriftTime

In drift chambers, the TDC does not have a sharp peak as in the hodoscope
because the drift time varies depending on the hit position of the particles passing through.

Simply thinking, if the electric field is uniform and the drift velocity of electrons is roughly constant,
the TDC distribution becomes a flat box shape corresponding to the size of the drift cell.
In reality, however, the TDC shape is distorted depending on the detector, gas, and gain.

At the hit time near the wire corresponding to **drift length 0**,
TDC rises clearly, and **this rise time is called T0** of DC.
On the other hand, as the drift length increases,
the drift time becomes ambiguous due to diffusion and electric field distortion,
so the maximum drift time is difficult to determine.

Here, the clearly visible TDC rise time, *T0* is taken as the typical time reference and is treat it as *p0*.
*p1* is fixed, as in HDPRM, since it is the coefficient that converts TDC channel to nanoseconds.

```sh
#Cid    Plid    WireId  p0      p1
101     0       0       1436.6370783684195      -0.8333333333
101     0       1       1436.6370783684195      -0.8333333333
```

The conversion from TDC to *DriftTime* is shown in the following equation.
$$DriftTime = (TDC - p0) / p1 $$
This normalizes the rise time to 0 in nanoseconds.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_TDC.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_DriftTime.png" width="45%"/>

$$$$

One of the fitting functions often used to find the edges of the *T0* is a step function.
Of course, the rise time is distorted by the time resolution, not the exact step.
So it can be assumed to be a sigmoidal function formed by integrating a Gaussian function.
This is known as the error function, and by ROOT we can easily use `TMath::Erf()`, `TMath::Erfc()`, and `TMath::Freq()`.

$$
erf(x) = \frac{2}{\sqrt\pi}\int^{x}_{0}e^{-t^2}dt
$$

The middle of the rise time can be *T0*, but since we do not want to accept too much negative drift time,
it would be better to shift it a little from there, like $2\sigma$.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_CTDCFit.png" width="45%"/>

$$$$

Next is [DCDRFT](#DCDRFT).


# 5.2 DCTracking-DCDRFT
<a id=DCDRFT></a>
## TDC integral as initial value

To determine the position, consider the relationship between the drift time and the detection position, called **XT function**, $X = f(t)$.
If the beam profile is sufficiently wider than the wire pitch, the probability distribution of the position will be uniform.

Assume that there is an anode wire at $x=0$ and the end of the drift cell at $x=L$.
Let $v(x)$ be the drift velocity at position $x$ and $t(x)$ be the drift time
taken by the ionized electrons at position $x$ to drift to $x = 0$. 
The beam particles are approximated as $N$ particles irradiated uniformly in parallel with respect to position $x$.

$$\frac{dN}{dx} = \frac{N}{L}\ (\mathrm{const.})$$

Also, from

$$dx = v(t)dt,$$

$$v(t) = \frac{dx}{dt} = \frac{dx}{dN}\cdot\frac{dN}{dt} = \frac{L}{N}\cdot\frac{dN}{dt}.$$

Then, we obtain

$$x(t) = \int_0^{t=t(x)} v(x) \cdot dt = \frac{L}{N}\int_0^{t=t(x)}\frac{dN}{dt}dt,$$

where $\frac{dN}{dt}$ corresponds to the drift time distribution (TDC spectrum).
In other words, the TDC spectrum corresponds to the drift velocity, and its integral is the XT function that converts time information into position information.

The drift parameters thus created are the initial values and proceed to the next chapter on tracking.
Using the TDC distribution of hits participating in a **track** is better because it may remove noise and second signals.

## XT function optimization

The above approach is not bad, but it is based on some assumptions,
and there is still room for optimization to minimize the chi-square of tracking.

