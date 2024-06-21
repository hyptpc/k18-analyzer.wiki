## Drift time integral as initial value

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

where $\frac{dN}{dt}$ corresponds to the *DriftTime* distribution (TDC spectrum).
In other words, the *DriftTime* spectrum corresponds to the drift velocity, and its integral is the XT function that converts time information into position information.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_Hit_DriftTime.png" width="45%"/>
<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/run00456_DCTracking_for_wiki_BLC1a_DTIntegral.png" width="45%"/>

### Macro

```sh
$ ./runmanager/run.py runlist/foobar.yml # First, create a root file.
$ ./macro/dctracking-dcdrft.py runlist/foobar.yml -u
```

$$$$

The drift parameters thus created are the initial values and proceed to the next chapter on tracking.
Using the *DriftTime* distribution of hits participating in a **track** is better because it may remove noise and second signals.

## XT function optimization

The above approach is not bad, but it is based on some assumptions,
and there is still room for optimization to minimize the chi-square of tracking.