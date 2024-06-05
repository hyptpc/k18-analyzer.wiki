This analyzer is based on the policy of DST analysis. (Data Summary Table)

In `usr` part, decoding is performed from the raw data to extract information of each detector.
The main purpose is to perform parameter adjustment and tracking analysis, and the final physical analysis is not reached here.

In `dst` part, the root file created by `usr` is used as input for analysis.
In this way, parameter adjustment and analysis time is reduced.

Basically, the histograms are used to adjust the parameters, and the tree is carried over to the next `dst`.
Cut conditions for hits and events are in `dst`. It is not recommended to use trees in macros except for simple checks.

Below is the conceptual flowchart in mind at E42.
![](https://github.com/hyptpc/k18-analyzer/wiki/fig/flowchart.png)
