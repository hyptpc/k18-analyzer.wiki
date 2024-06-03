## BeamFlag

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

Then, when `ac_hit && btof_pi`, it is identified as *Pion*.
When `!ac_hit && btof_k`, it is identified as *Kaon*.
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