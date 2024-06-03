## Common Histograms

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
