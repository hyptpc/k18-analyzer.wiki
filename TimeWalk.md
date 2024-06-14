Even though the particles truly pass through the same time, the signal time varies with the pulse height. This is called **Time walk**.  
Simply if the signal shape follows

$$V(t) = At\exp(-t/\tau).$$
Here $A = V_{max} \cdot e/\tau$.

<img src="https://github.com/hyptpc/k18-analyzer/wiki/fig/timewalk.png" width="45%"/>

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