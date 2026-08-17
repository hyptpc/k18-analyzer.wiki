## Local BLC track: the starting point

The local tracking code treats the trajectory inside either chamber as a
straight line,

$$
x(z)=x_0+u_0z, \qquad y(z)=y_0+v_0z.
$$

`x0` and `y0` are positions at local `z=0`; `u0=dx/dz` and `v0=dy/dz` are
slopes. A local BLC track is therefore the four-parameter summary
`{x0, u0, y0, v0}` plus the set of accepted hits which made that track.

For a wire at tilt angle `alpha`, the predicted measured coordinate is

$$
s_{\rm pred}=x(z)\cos\alpha+y(z)\sin\alpha.
$$

For a measured hit position `s_meas` with resolution `sigma`, the normalized
residual is

$$
r=\frac{s_{\rm meas}-s_{\rm pred}}{\sigma}.
$$

Thus X, U, and V layers constrain the same physical `(x,y)` trajectory through
their different wire directions.

## 2. How BLC1 and BLC2 local tracking is used

The processing order is:

1. Decode BLC1a/b and BLC2a/b hits, then apply TOT and drift-time cuts.
2. Find straight local tracks independently in BcIn (BLC1) and BcOut (BLC2).
3. Form a possible beam candidate from one BLC1 local track and one BLC2 local
   track.
4. Refit this pair jointly through D5.

The local tracks have two distinct jobs in the joint fit:

- Their fitted `{x0,u0,y0,v0}` values provide the initial fit parameters.
- Their individual `DCLTrackHit` lists are reused as the actual measurements
  in the joint chi-square.

The second point is essential. The global fit does **not** merely compare the
two standalone local track parameters. It recalculates every BLC1 and BLC2
wire residual while varying one common five-parameter trajectory. The fitted
BLC1 state may therefore move a little from the standalone BLC1 fit to obtain
the best simultaneous agreement with BLC2 through D5.

## 3. Common BLC1--D5--BLC2 fit

For each BLC1--BLC2 pair, MIGRAD varies

$$
\mathbf a=(x_{\rm in},u_{\rm in},y_{\rm in},v_{\rm in},\delta).
$$

The first four parameters define the line at the D5 entrance reference plane;
`delta` is the deviation from the central momentum `p0`. The initial line is
the BLC1 local track, transported to the entrance plane, and the usual initial
value is `delta=0`.

At every trial point:

1. Propagate the trial entrance line to each BLC1 hit and add its residual.
2. Transport the trial entrance state through the D5 transfer matrix.
3. Take the resulting exit state, propagate it to each BLC2 hit, and add its
   residual.

The minimized quantity is

$$
\chi^2(\mathbf a)=\sum_{h\in\mathrm{BLC1}}r_h^2+
\sum_{h\in\mathrm{BLC2}}r_h^2,
\qquad
\mathrm{ndf}=N_{\rm hit}^{\rm BLC1}+N_{\rm hit}^{\rm BLC2}-5.
$$

This is one fit across both detectors. The D5 transfer matrix is the physical
constraint that connects the two otherwise independent straight-line fits.

## 4. What the D5 matrix does

Internally the matrix uses the entrance vector

$$
(x,\theta_x,y,\theta_y,0,\delta),
\qquad \theta_x=\arctan(u)\times1000,\quad
\theta_y=\arctan(v)\times1000.
$$

It includes first- and second-order optics terms,

$$
q_i=\sum_jR_{ij}p_j+\sum_{jk}T_{i,jk}p_jp_k.
$$

The output provides `{x_out, theta_x_out, y_out, theta_y_out}` at the exit
reference plane. Angles are changed back to slopes with
`u_out=tan(theta_x_out/1000)` and `v_out=tan(theta_y_out/1000)`, then extended
as a straight line to each BLC2 wire. D5 has substantial horizontal momentum
dispersion, so changing `delta` changes the predicted BLC2 position and angle.
The fit uses this dependence to determine momentum.

### 4.1 Forward use in the fit

The fit does not invert D5Matrix to obtain momentum from one BLC2 position.
For every trial of the five fit parameters, it performs the forward calculation

$$
\text{entrance state and trial }\delta
\longrightarrow
\text{predicted exit state}.
$$

The predicted exit state is compared with every BLC2 wire hit. MIGRAD changes
the input parameters until the BLC1+BLC2 chi-square is smallest. Therefore
delta is an input of the matrix at each trial; its value at the minimum is the
reconstructed momentum deviation.

### 4.2 Matrix coordinates and units

The internal matrix input is p=(x, theta_x, y, theta_y, l, delta).
Its units are fixed by the matrix parameter file:

| coordinate | matrix unit | tracking-code conversion |
| --- | --- | --- |
| x, y | cm | mm / 10 |
| theta_x, theta_y | mrad | atan(u or v) * 1000 |
| l | -- | fixed to 0 in this fit |
| delta | % | fitted directly by D5Tracking |

The local tracking state instead uses x,y in mm and u=dx/dz, v=dy/dz.
Thus atan changes a slope into a physical angle, and 1000 changes radians into
mrad before matrix multiplication. At the output the code reverses this with
u_out=tan(theta_x_out/1000) and v_out=tan(theta_y_out/1000).


### 4.3 First-order R matrix and dispersion

D5Matrix: 1 is the 6x6 first-order matrix R. Ignoring higher-order effects,

$$
\mathbf q=R\mathbf p.
$$

For the current p0=0.735 GeV/c parameter file, its horizontal rows are

$$
x_{\rm out}[{\rm cm}]=0.19678x_{\rm in}[{\rm cm}]
 +0.20554\theta_{x,\rm in}[{\rm mrad}]-1.33079\delta[\%],
$$

At fixed entrance position and angle, delta=+1% shifts this first-order exit
position by -1.33079 cm = -13.3079 mm. The theta_x row likewise has a
-7.67738 mrad per percent delta term. These coefficients are the horizontal
momentum dispersion: BLC2 sees a different exit track when the momentum varies.


### 4.4 Second-order T matrices

D5Matrix: 21 through D5Matrix: 25 contain the quadratic coefficient blocks.
For output component i, the transport code evaluates

$$
q_i=(R\mathbf p)_i+\sum_{j,k}T_{i,jk}p_jp_k.
$$

For example, block 21 corrects x_out and block 22 corrects theta_x_out.
Terms such as x*x, x*theta_x, and delta*delta describe non-linear optics away
from the central ray. R and T are evaluated together at every trial point;
there is no later, separate quadratic-correction stage.

## 5. D5 and K18 conventions to keep separate

Both use the physical relation

$$
p=p_0(1+\Delta),\qquad \Delta=\frac{p-p_0}{p_0}.
$$

However, D5 stores `delta` in **percent**, whereas K18 stores `dp` as a
**fraction**:

| Analysis | stored value | momentum |
