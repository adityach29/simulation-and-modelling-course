# UCS751: Modeling and Simulation — Assignment 2

**Name:** Aditya Chauhan  
**Roll Number:** 102496001  
**Course:** UCS751 – Modeling and Simulation  

> Executable verification script: [`assignment2_simulations.py`](./assignment2_simulations.py)

---

## Question 1: Simulation of an (M, N) Periodic Review Inventory System

### (a) 12-day inventory simulation

The warehouse uses an order-up-to level of $M = 12$ units and reviews its stock every $N = 4$ days. Orders are therefore placed at the end of Days 4, 8, and 12. At the beginning of Day 1, the warehouse has 12 units and no outstanding orders.

- **Ending inventory:** $\max(0,\; \text{beginning inventory} - \text{demand})$
- **Lost sales:** $\max(0,\; \text{demand} - \text{beginning inventory})$
- **Order quantity (on a review day):** $Q = 12 - \text{ending inventory}$
- **Arrival timing:** An order placed at the end of Day $d$ with lead time $L$ arrives at the beginning of Day $d + L + 1$.

| Day | Received | Beginning | Demand | Ending | Lost sales | Order $(Q, L)$ | Arrival |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0 | 12 | 4 | 8 | 0 | — | — |
| 2 | 0 | 8 | 2 | 6 | 0 | — | — |
| 3 | 0 | 6 | 3 | 3 | 0 | — | — |
| 4 | 0 | 3 | 2 | 1 | 0 | $11,\; 1$ | Day 6 |
| 5 | 0 | 1 | 3 | 0 | 2 | — | — |
| 6 | 11 | 11 | 4 | 7 | 0 | — | — |
| 7 | 0 | 7 | 1 | 6 | 0 | — | — |
| 8 | 0 | 6 | 2 | 4 | 0 | $8,\; 2$ | Day 11 |
| 9 | 0 | 4 | 5 | 0 | 1 | — | — |
| 10 | 0 | 0 | 3 | 0 | 3 | — | — |
| 11 | 8 | 8 | 2 | 6 | 0 | — | — |
| 12 | 0 | 6 | 1 | 5 | 0 | $7,\; 0$ | Day 13 |
| **Total** | **19** | **—** | **32** | **46** | **6** | **3 orders** | **—** |

### (b) Performance measures and total cost

- **Average ending inventory:**
  $$\frac{46}{12} = 3.8333 \text{ units}$$

- **Service level:**  
  Total demand is $32$ units and lost sales are $6$ units, so $26$ units are supplied:
  $$\text{Service level} = \frac{26}{32} = 0.8125 = 81.25\%$$

- **Total 12-day cost:**
  - Ordering cost $= 3 \times ₹120 = ₹360$
  - Holding cost $= 46 \text{ unit-days} \times ₹3 = ₹138$
  - Shortage cost $= 6 \text{ units} \times ₹25 = ₹150$
  - **Total cost** $= ₹360 + ₹138 + ₹150 = ₹648$

### (c) Disadvantages and inherent limitations of simulation

- **Disadvantages** are practical difficulties that can often be reduced with more time, money, expertise, or computing resources—such as the cost and effort to build and validate complex models, need for specialised skills, difficulty interpreting stochastic outputs, and long execution times for large models.
- **Inherent limitations** are fundamental to the method: simulation evaluates scenarios chosen by the modeller rather than automatically finding a globally optimal decision; its outputs are statistical estimates rather than exact analytical answers; and conclusions depend directly on the accuracy of assumptions and input distributions.

---

## Question 2: Statistical Testing of Pseudo-Random Number Generators

Given the 20 observations:  
`0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82, 0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28`

### (a) Chi-square uniformity test

- $H_0$: The sequence follows $\text{Uniform}(0, 1)$.
- $H_1$: The sequence does not follow $\text{Uniform}(0, 1)$.

With $4$ equal intervals and $20$ observations, expected frequency $E = 20/4 = 5$:

| Interval | Observed values | $O$ | $E$ | $(O - E)^2 / E$ |
| :--- | :--- | :---: | :---: | :---: |
| $[0, 0.25)$ | `0.23, 0.14, 0.19` | 3 | 5 | 0.80 |
| $[0.25, 0.50)$ | `0.32, 0.45, 0.38, 0.42, 0.28` | 5 | 5 | 0.00 |
| $[0.50, 0.75)$ | `0.58, 0.74, 0.61, 0.67, 0.50, 0.71, 0.63` | 7 | 5 | 0.80 |
| $[0.75, 1]$ | `0.89, 0.82, 0.91, 0.85, 0.77` | 5 | 5 | 0.00 |
| **Total** | | **20** | **20** | **$\chi^2_0 = 1.60$** |

With $3$ degrees of freedom, the 5% critical value is $7.815$. Since $1.60 < 7.815$, we **fail to reject $H_0$**.

### (b) Runs up-and-down independence test

Comparing consecutive observations (`+` if next is larger, `-` if smaller) gives the 19-sign sequence:

`+ + + - + - - + + + - - + + - - + + -`

Grouping consecutive identical signs gives $a = 10$ runs. For $N = 20$:

$$\mu_a = \frac{2N - 1}{3} = \frac{39}{3} = 13$$

$$\sigma_a^2 = \frac{16N - 29}{90} = \frac{291}{90} \approx 3.2333 \implies \sigma_a \approx 1.7981$$

$$Z_0 = \frac{a - \mu_a}{\sigma_a} = \frac{10 - 13}{1.7981} \approx -1.6684$$

Since $|Z_0| = 1.6684 < 1.96$, we **fail to reject $H_0$** at $\alpha = 0.05$.

### (c) Limits of the tests and advantage of Mersenne Twister

Passing both tests does not prove true randomness: PRNGs are deterministic, and each test checks only narrow properties (chi-square tests 1D marginal frequencies; runs test checks adjacent ordering). Long-range correlations or multidimensional lattice patterns can remain undetected, and $N = 20$ provides limited statistical power.

**MT19937** has a massive period of $2^{19937} - 1$ and $623$-dimensional equidistribution to 32-bit precision, avoiding the low-dimensional lattice structures common in classical LCGs.

---

## Question 3: Special and Transformation Methods for Non-Uniform Variates

Given uniform stream $U = \{0.25, 0.60, 0.45, 0.72, 0.90, 0.55\}$.

### (a) Box–Muller normal generation

Using $U_1 = 0.25$ and $U_2 = 0.60$:

$$Z_1 = \sqrt{-2 \ln U_1}\cos(2\pi U_2), \qquad Z_2 = \sqrt{-2 \ln U_1}\sin(2\pi U_2)$$

- Radial term: $\sqrt{-2 \ln 0.25} = \sqrt{2.772589} \approx 1.665109$
- Angle: $2\pi(0.60) = 216^\circ$, where $\cos(216^\circ) \approx -0.809017$ and $\sin(216^\circ) \approx -0.587785$
- Standard normals: $Z_1 \approx -1.3471$, $Z_2 \approx -0.9787$

Scaling to $N(50, 64)$ ($\mu = 50$, $\sigma = 8$):

- $X_1 = 50 + 8(-1.3471) = 39.2232$
- $X_2 = 50 + 8(-0.9787) = 42.1702$

### (b) Poisson variate generation

For mean $\alpha = 1.5$, the product method threshold is $e^{-1.5} \approx 0.2231$. Starting with $U_3 = 0.45$:

| Draw | Uniform | Product | Decision |
| :---: | :---: | :---: | :--- |
| 1 | 0.45 | 0.45000 | Continue |
| 2 | 0.72 | 0.32400 | Continue |
| 3 | 0.90 | 0.29160 | Continue |
| 4 | 0.55 | 0.16038 | Stop: below $0.2231$ |

The product first falls below $0.2231$ on the 4th draw, so the Poisson variate is $N = 4 - 1 = 3$ arrivals.

### (c) Weibull inverse transform and Erlang-k convolution

- **Weibull inverse transform:**  
  Setting $F(X) = 1 - \exp[-(X/\alpha)^\beta] = U$ gives $\exp[-(X/\alpha)^\beta] = 1 - U$, so $-(X/\alpha)^\beta = \ln(1 - U)$, yielding:
  $$X = \alpha\left[-\ln(1 - U)\right]^{1/\beta}$$
  Since $1 - U \sim \text{Uniform}(0,1)$, the equivalent form $X = \alpha(-\ln U)^{1/\beta}$ can also be used.

- **Erlang-$k$ convolution:**  
  Sum of $k$ independent $\text{Exponential}(\lambda)$ variates $Y_i = -\frac{1}{\lambda}\ln U_i$:
  $$X = \sum_{i=1}^k Y_i = -\frac{1}{\lambda}\sum_{i=1}^k \ln U_i = -\frac{1}{\lambda}\ln\left(\prod_{i=1}^k U_i\right)$$
  Using the product rule for logarithms requires $k - 1$ multiplications and only **one** logarithm evaluation.

---

## Question 4: Finite Automata, Petri Net Reachability, and Cellular Traffic Modeling

### (a) Parking ticket machine as a Moore machine / DFA

The machine accepts ₹5 and ₹10 coins and issues a ₹20 pass.  
$M = (Q, \Sigma, \delta, q_0, F)$ with Moore output function $\lambda$:

- $Q = \{q_0, q_5, q_{10}, q_{15}, q_{20}, q_{25}\}$
- $\Sigma = \{5, 10\}$, initial state $q_0$, accepting states $F = \{q_{20}, q_{25}\}$

| Current state | Coin ₹5 | Coin ₹10 | Output |
| :--- | :---: | :---: | :--- |
| $q_0$ (₹0) | $q_5$ | $q_{10}$ | None |
| $q_5$ (₹5) | $q_{10}$ | $q_{15}$ | None |
| $q_{10}$ (₹10) | $q_{15}$ | $q_{20}$ | None |
| $q_{15}$ (₹15) | $q_{20}$ | $q_{25}$ | None |
| $q_{20}$ (₹20) | $q_5$ | $q_{10}$ | Dispense pass; no change |
| $q_{25}$ (₹25) | $q_5$ | $q_{10}$ | Dispense pass + ₹5 change |

At $q_{20}$, the pass is issued with no change; at $q_{25}$, the pass is issued and ₹5 is returned. A coin inserted after a completed transaction starts a new transaction.

### (b) Petri-net behavioural properties

- **$k$-boundedness:** Every place contains at most $k$ tokens in every reachable marking ($k = 1$ is **safeness**).
- **Liveness:** From every reachable marking, every transition can eventually be enabled and fired via some firing sequence.
- **Deadlock:** A reachable marking in which no transition is enabled.
- **Concurrency:** Two transitions do not compete for the same limited tokens and can fire independently.
- **Conflict:** Transitions share an input place with insufficient tokens for both; firing one disables the other.

### (c) Nagel–Schreckenberg traffic cellular automaton

12 cells ($0\text{–}11$) with periodic boundaries, $v_{\max} = 4$, $p = 0.25$. Initial states: $(x_1, v_1) = (1, 3)$, $(x_2, v_2) = (5, 2)$, $(x_3, v_3) = (9, 4)$ (each has gap $3$ ahead).

| Vehicle | Initial $(x,v)$ | Gap | After acceleration | After braking | After randomisation | New $(x,v)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $V_1$ | $(1, 3)$ | 3 | 4 | 3 | 3 | $(4, 3)$ |
| $V_2$ | $(5, 2)$ | 3 | 3 | 3 | 2 | $(7, 2)$ |
| $V_3$ | $(9, 4)$ | 3 | 4 | 3 | 3 | $(0, 3)$ |

After the step, vehicles are at cells $4, 7, 0$ with speeds $3, 2, 3$. Randomisation models minor driver variations; a single slowdown can force trailing vehicles to brake, propagating backwards into a **phantom traffic jam** at higher densities without any physical obstruction.

---

## Question 5: Batch Means Analysis, Variance Reduction, and Simulator V&V

### (a) 95% batch-means confidence interval

Batch means ($k = 8$): `3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1` minutes; critical value $t_{7, 0.975} = 2.365$.

- **Mean:** $\bar{Y} = \frac{24.8}{8} = 3.10\text{ minutes}$
- **Variance & SD:** $\sum (Y_i - \bar{Y})^2 = 0.64 \implies S^2 = \frac{0.64}{7} \approx 0.09143 \implies S \approx 0.30237\text{ minutes}$
- **Half-width:** $H = 2.365 \times \frac{0.30237}{\sqrt{8}} \approx 0.2528\text{ minutes}$
- **95% CI:** $3.10 \pm 0.2528 = [2.8472,\; 3.3528]\text{ minutes}$

### (b) Antithetic variates: variance proof

Let $X^{(1)}$ and $X^{(2)}$ be paired antithetic outputs each with variance $\sigma^2$ and correlation $\rho$, so $\text{Cov}(X^{(1)}, X^{(2)}) = \rho\sigma^2$:

$$\text{Var}\!\left(\frac{X^{(1)} + X^{(2)}}{2}\right) = \frac{1}{4}\left[\text{Var}(X^{(1)}) + \text{Var}(X^{(2)}) + 2\,\text{Cov}(X^{(1)}, X^{(2)})\right] = \frac{1}{4}(\sigma^2 + \sigma^2 + 2\rho\sigma^2) = \frac{\sigma^2}{2}(1 + \rho)$$

Since two independent runs give variance $\sigma^2/2$, antithetic variates reduce variance whenever $\rho < 0$. A common sufficient condition is that the response function is monotonic in each uniform input and the paired runs use $U_i$ and $1 - U_i$.

### (c) Verification versus validation

- **Verification** checks whether the simulator is built correctly (code matches conceptual model without bugs). Techniques: (1) trace analysis / hand-checking against manual calculations; (2) modular unit tests and degenerate-case tests.
- **Validation** checks whether the model accurately represents the real system for its intended purpose. Techniques: (1) historical input-output validation against real system data; (2) face validation or a Turing test with subject-matter experts.
