## BeamFlag

BeamFlag is defined to identify beam particles.
Basically, we use TriggerFlag, which is a coincidence flag created by hardware (such as NIM or HUL).
However, since the beam time of flight (BTOF) should be also used, a beam flag is additionally provided.

```cpp
namespace beam
{
enum EBeamFlag {
  kAll, kPion, kKaon, /* kProton, */ kUnknown, kBeamFlag
};
const std::vector<TString> BeamFlagList{"", "_Pi", "_K", /* "_P" */};
}
```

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