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

## XT function optimization

The above approach involves several assumptions, and there is also noise and distortion in the TDC distribution.