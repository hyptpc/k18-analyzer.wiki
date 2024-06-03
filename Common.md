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