# UCS751: Modeling and Simulation — Assignment 1

**Name:** Aditya Chauhan  
**Roll Number:** 102496001  
**Course:** UCS751 – Modeling and Simulation  

> Executable verification script: [`assignment1_simulations.py`](./assignment1_simulations.py)

---

## Question 1: Discrete-Event Simulation of a Single-Server Queuing System

### (a) Hand-simulation table

The teller serves customers in the order they arrive, following the First-In, First-Out (FIFO) rule. Customer 1 arrives at time zero. For every customer after that, the arrival time is obtained by adding the given inter-arrival time to the previous customer's arrival time.

- **Arrival time:** $\text{AT}_i = \text{AT}_{i-1} + \text{IAT}_i$
- **Service start:** $\text{ST}_i = \max(\text{AT}_i, \text{SE}_{i-1})$
- **Service end:** $\text{SE}_i = \text{ST}_i + S_i$
- **Waiting time:** $W_i = \text{ST}_i - \text{AT}_i$
- **Time in system:** $T_i = \text{SE}_i - \text{AT}_i$
- **Server idle time:** $I_i = \max(0, \text{AT}_i - \text{SE}_{i-1})$

Applying the formulas gives arrival times of 0, 3, 5, 10, 11, 15, 21, and 23 minutes. These values, along with the service and waiting-time calculations, are set out in the table:

| Customer | Arrival | Service start | Service end | Waiting | Time in system | Server idle |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0 | 0 | 4 | 0 | 4 | 0 |
| 2 | 3 | 4 | 9 | 1 | 6 | 0 |
| 3 | 5 | 9 | 12 | 4 | 7 | 0 |
| 4 | 10 | 12 | 14 | 2 | 4 | 0 |
| 5 | 11 | 14 | 20 | 3 | 9 | 0 |
| 6 | 15 | 20 | 23 | 5 | 8 | 0 |
| 7 | 21 | 23 | 27 | 2 | 6 | 0 |
| 8 | 23 | 27 | 30 | 4 | 7 | 0 |

The teller does not have any idle time during this observation period. Each customer arrives before the previous customer's service is complete, so a queue is already present whenever a new customer arrives.

### (b) Performance measures

- **Average waiting time in the queue:**
  $$W_q = \frac{0 + 1 + 4 + 2 + 3 + 5 + 2 + 4}{8} = \frac{21}{8} = 2.625 \text{ minutes}$$

- **Probability that an arriving customer has to wait:**  
  Out of the eight customers, seven wait for service (the first customer is served immediately):
  $$P(\text{wait}) = \frac{7}{8} = 0.875 = 87.5\%$$

- **Average time spent in the system:**
  $$W = \frac{4 + 6 + 7 + 4 + 9 + 8 + 6 + 7}{8} = \frac{51}{8} = 6.375 \text{ minutes}$$

- **Server utilisation:**  
  The service times add up to 30 minutes over a 30-minute observation period (from time 0 to time 30):
  $$\rho = \frac{\text{Total busy time}}{\text{Total observation time}} = \frac{30}{30} = 1 = 100\%$$

### (c) Why mean queue length is time-weighted

In a discrete-event simulation, the queue length changes whenever an event occurs, for example when a customer arrives or a service is completed. These events do not usually occur at equal time intervals. If we simply averaged the queue length recorded at each event, a queue that existed for a very short time would count just as much as one that remained for several minutes, giving a misleading picture over the full observation period.

Instead, the mean queue length is found by calculating the area under the queue-length-versus-time curve and dividing by the total observation time:

$$L_q = \frac{1}{T} \int_0^T Q(t)\,dt$$

For the present system, the area under the curve equals the total customer waiting time of 21 customer-minutes over a 30-minute observation period:

$$L_q = \frac{21}{30} = 0.7 \text{ customers}$$

This time-based average accounts for how long each queue length persists rather than giving equal weight to every event.

---

## Question 2: Linear Congruential Generators and Statistical Testing

### (a) Hull–Dobell theorem

For the generator $X_{n+1} = (9X_n + 5) \bmod 16$ with starting seed $X_0 = 3$, we have $a = 9$, $c = 5$, and $m = 16$. According to the Hull–Dobell theorem, a mixed LCG achieves a full period of $m$ if and only if:

1. **Increment and modulus are relatively prime:** $\gcd(c, m) = \gcd(5, 16) = 1$. (Satisfied)
2. **Every prime factor of $m$ divides $a - 1$:** The only prime factor of $16$ is $2$, and $a - 1 = 8$ is divisible by $2$. (Satisfied)
3. **If $m$ is a multiple of $4$, $a - 1$ is also a multiple of $4$:** Both $16$ and $8$ are divisible by $4$. (Satisfied)

Since all three conditions hold, the generator cycles through all 16 states before repeating: **Period = 16**.

### (b) First eight uniform random numbers

Starting with $X_0 = 3$, each $R_n = X_n / 16$:

| $n$ | $X_n$ | Calculation | $R_n$ |
| :---: | :---: | :--- | :---: |
| 1 | 0 | $(9 \times 3 + 5) \bmod 16$ | 0.0000 |
| 2 | 5 | $(9 \times 0 + 5) \bmod 16$ | 0.3125 |
| 3 | 2 | $(9 \times 5 + 5) \bmod 16$ | 0.1250 |
| 4 | 7 | $(9 \times 2 + 5) \bmod 16$ | 0.4375 |
| 5 | 4 | $(9 \times 7 + 5) \bmod 16$ | 0.2500 |
| 6 | 9 | $(9 \times 4 + 5) \bmod 16$ | 0.5625 |
| 7 | 6 | $(9 \times 9 + 5) \bmod 16$ | 0.3750 |
| 8 | 11 | $(9 \times 6 + 5) \bmod 16$ | 0.6875 |

The first eight uniform random numbers are `0.0000, 0.3125, 0.1250, 0.4375, 0.2500, 0.5625, 0.3750, 0.6875`.

### (c) Kolmogorov–Smirnov uniformity test

Sorting the first $n = 5$ generated values in ascending order:

$$R_{(i)} = \{0,\; 0.125,\; 0.25,\; 0.3125,\; 0.4375\}$$

- $H_0$: The observations are consistent with a $\text{Uniform}(0, 1)$ distribution.
- $H_1$: The observations are not consistent with a $\text{Uniform}(0, 1)$ distribution.

For $\text{Uniform}(0,1)$, $F(x) = x$. Computing $D^+ = \max[i/n - R_{(i)}]$ and $D^- = \max[R_{(i)} - (i-1)/n]$:

| $i$ | $R_{(i)}$ | $i/5 - R_{(i)}$ | $R_{(i)} - (i-1)/5$ |
| :---: | :---: | :---: | :---: |
| 1 | 0.0000 | 0.2000 | 0.0000 |
| 2 | 0.1250 | 0.2750 | -0.0750 |
| 3 | 0.2500 | 0.3500 | -0.1500 |
| 4 | 0.3125 | 0.4875 | -0.2875 |
| 5 | 0.4375 | 0.5625 | -0.3625 |

- $D^+ = 0.5625$, $D^- = 0$
- Overall KS statistic: $D = \max(D^+, D^-) = 0.5625$

Since $D = 0.5625 < 0.565$ (the 5% critical value), we **do not reject $H_0$**. On this sample, the generator passes the KS uniformity test, though the result is very close to the cut-off and a sample of five values is too small to establish general reliability.

### (d) Limitations of one-dimensional tests and RANDU

A one-dimensional test examines only the marginal distribution of individual outputs and does not detect dependence between successive values. A generator can appear uniform in 1D while exhibiting strong correlations in higher dimensions.

**RANDU**, an IBM LCG, is a classic example: when triples of successive outputs are plotted in 3D space, all points fall onto just **15 parallel planes** instead of filling the unit cube (Marsaglia, 1968). In multidimensional Monte Carlo simulations, such serial dependence invalidates the assumption of independent inputs, showing why 1D uniformity tests alone are insufficient.

---

## Question 3: Non-Uniform Random Variate Generation

Given independent $\text{Uniform}(0,1)$ draws: $U = \{0.20, 0.75, 0.40, 0.85, 0.15\}$.

### (a) Inverse Transform Method: Exponential distribution

With mean $5$ minutes, rate $\lambda = 1/5 = 0.2\text{ min}^{-1}$ and CDF $F(x) = 1 - e^{-\lambda x}$ ($x \ge 0$). Setting $U = 1 - e^{-\lambda x}$ gives:

$$x = -\frac{\ln(1 - U)}{\lambda} = -5 \ln(1 - U)$$

Using $U_1, U_2, U_3$:
- $X_1 = -5 \ln(1 - 0.20) = -5 \ln(0.80) = 1.1157\text{ minutes}$
- $X_2 = -5 \ln(1 - 0.75) = -5 \ln(0.25) = 6.9315\text{ minutes}$
- $X_3 = -5 \ln(1 - 0.40) = -5 \ln(0.60) = 2.5541\text{ minutes}$

### (b) Composition Method

Standard queries occur with probability $0.65$ ($\text{Uniform}(2, 6)$) and complex issues with probability $0.35$ ($\text{Exponential}$ with mean $10$ minutes, $\lambda = 0.1$). Given $(U_4, U_5) = (0.85, 0.15)$:

1. $U_4 = 0.85 > 0.65$, so the ticket is a **complex issue**.
2. Using $U_5 = 0.15$ with the inverse-CDF convention $-\ln(1-U)/\lambda$:
   $$X = -\frac{\ln(1 - 0.15)}{0.1} = -10 \ln(0.85) = 1.6252\text{ minutes}$$

### (c) Acceptance–Rejection Method

Target density $f(x) = 3x^2$ on $[0,1]$, proposal density $g(x) = 1$ on $[0,1]$.

- **Tightest bounding constant:**
  $$c = \max_{x \in [0,1]} \frac{f(x)}{g(x)} = \max_{x \in [0,1]} (3x^2) = 3$$
- **Procedure:**
  1. Generate independent $X, V \sim \text{Uniform}(0,1)$.
  2. Accept $X$ if $V \le \frac{f(X)}{c g(X)} = \frac{3X^2}{3 \cdot 1} = X^2$.
  3. Otherwise reject and repeat.
- **Expected uniform draws per accepted variate:**  
  Acceptance probability is $1/c = 1/3$, requiring $3$ attempts on average. Each attempt uses $2$ uniform draws ($X$ and $V$), so the expected number of uniform random numbers is $2 \times 3 = 6$.

---

## Question 4: Parallel Process Modeling – Petri Nets and Cellular Automata

### (a) Petri nets and mutual exclusion

The Petri net is $\text{PN} = (P, T, F, W, M_0)$:

- **Places:** $P = \{p_{AN}, p_{AC}, p_{BN}, p_{BC}, p_M\}$  
  ($p_{AN}, p_{BN}$: non-critical sections; $p_{AC}, p_{BC}$: critical sections; $p_M$: mutex token)
- **Transitions:** $T = \{t_{A+}, t_{A-}, t_{B+}, t_{B-}\}$  
  ($t_{A+}, t_{B+}$: acquire mutex & enter CS; $t_{A-}, t_{B-}$: exit CS & release mutex)
- **Weights:** $W(a) = 1$ for all arcs.
- **Initial marking** in order $(p_{AN}, p_{AC}, p_{BN}, p_{BC}, p_M)$:
  $$M_0 = [1,\; 0,\; 1,\; 0,\; 1]^T$$
- **Incidence matrix** $A = \text{Post} - \text{Pre}$ (rows: $p_{AN}, p_{AC}, p_{BN}, p_{BC}, p_M$; cols: $t_{A+}, t_{A-}, t_{B+}, t_{B-}$):
  $$A = \begin{bmatrix} -1 & 1 & 0 & 0 \\ 1 & -1 & 0 & 0 \\ 0 & 0 & -1 & 1 \\ 0 & 0 & 1 & -1 \\ -1 & 1 & -1 & 1 \end{bmatrix}$$
- **Mutual exclusion proof via place invariant:**  
  Taking $y = [0, 1, 0, 1, 1]^T$, we have $y^T A = [0, 0, 0, 0]$. Therefore, for every reachable marking $M$:
  $$M(p_{AC}) + M(p_{BC}) + M(p_M) = M_0(p_{AC}) + M_0(p_{BC}) + M_0(p_M) = 1$$
  Since markings are non-negative integers, $M(p_{AC}) + M(p_{BC}) \le 1$, proving Processes A and B cannot simultaneously occupy their critical sections.

Compact transition structure:
- Process A: $p_{AN} + p_M \to t_{A+} \to p_{AC} \to t_{A-} \to p_{AN} + p_M$
- Process B: $p_{BN} + p_M \to t_{B+} \to p_{BC} \to t_{B-} \to p_{BN} + p_M$

### (b) Petri nets and state-space explosion

In a DFA, combining $n$ concurrent processes requires enumerating global states that record every process simultaneously (up to $2^n$ states even if each process has only 2 states), causing **state-space explosion**. A Petri net separates local process places from shared resource/synchronisation places, representing concurrency and resource sharing structurally and compactly. While Petri nets do not eliminate state-space explosion in their reachability graphs, they avoid explicitly enumerating every product-state combination in the model definition.

### (c) Cellular Automata: Wolfram's Rule 90

Nine cells with periodic boundaries ($s(0,t) = s(9,t)$, $s(10,t) = s(1,t)$) updated synchronously via:

$$s(i, t+1) = s(i-1, t) \oplus s(i+1, t)$$

| Cell | $t = 0$ | $t = 1$ | $t = 2$ | $t = 3$ |
| :---: | :---: | :---: | :---: | :---: |
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 1 |
| 3 | 0 | 0 | 1 | 0 |
| 4 | 0 | 1 | 0 | 1 |
| 5 | 1 | 0 | 0 | 0 |
| 6 | 0 | 1 | 0 | 1 |
| 7 | 0 | 0 | 1 | 0 |
| 8 | 0 | 0 | 0 | 1 |
| 9 | 0 | 0 | 0 | 0 |

- $t = 0$: `[0, 0, 0, 0, 1, 0, 0, 0, 0]`
- $t = 1$: `[0, 0, 0, 1, 0, 1, 0, 0, 0]`
- $t = 2$: `[0, 0, 1, 0, 0, 0, 1, 0, 0]`
- $t = 3$: `[0, 1, 0, 1, 0, 1, 0, 1, 0]`

**Why double-buffering is needed:** Because updates are synchronous, every cell at $t+1$ depends strictly on states at time $t$. Updating an array in place causes newly written values at $t+1$ to corrupt the neighbour reads of subsequent cells in the same pass. Double-buffering reads from the current-state array, writes to a separate next-state array, and swaps them only after all nine cells are updated.

---

## Question 5: Simulation Experiment Design, PERT Analysis and Variance Reduction

### (a) Run length and precision

Pilot study: $40$ runs, sample mean = ₹3,450, sample standard deviation $s = ₹620$, target half-width $E = ₹80$, 95% confidence level ($z = 1.96$).

$$n = \left(\frac{z \cdot s}{E}\right)^2 = \left(\frac{1.96 \times 620}{80}\right)^2 = (15.19)^2 = 230.7361 \implies \lceil 230.7361 \rceil = 231\text{ total runs}$$

Since 40 pilot runs are already available:
$$\text{Additional runs needed} = 231 - 40 = 191$$

**Square-root law:** Because $E = \frac{zs}{\sqrt{n}}$, the precision improves with $\sqrt{n}$ rather than $n$; halving the error margin requires quadrupling ($4\times$) the number of runs.

### (b) Terminating and steady-state simulations

- **Terminating simulation:** Has a fixed, natural beginning and end (e.g., simulating a bank branch over a single working day). Initial conditions belong to the scenario and should reflect reality rather than being discarded.
- **Steady-state simulation:** Studies long-run behaviour of a continuous system. Early observations suffer from **initialisation bias** due to artificial starting states.
  - *Replication–Deletion:* Runs multiple independent replications and discards a warm-up period from each. Gives independent variance estimates directly, at the cost of repeating warm-up work in every replication.
  - *Batch Means:* Runs one long simulation, discards one warm-up period, and groups remaining observations into batches. Saves warm-up cost, though batch lengths must be large enough to keep autocorrelation between adjacent batches small.

### (c) Merge-event bias, Monte Carlo simulation and CRN

- **PERT expected activity duration:** $t_e = \frac{a + 4m + b}{6}$.
- **Merge-event bias:** When an activity awaits completion of two paths with durations $T_A$ and $T_B$, it starts at $\max(T_A, T_B)$. By Jensen's inequality:
  $$E[\max(T_A, T_B)] \ge \max(E[T_A], E[T_B])$$
  Using deterministic expected path lengths underestimates the true expected project completion time.
- **Monte Carlo simulation:** Samples activity times across many replications and takes the actual maximum predecessor completion time at each merge per replication, capturing the full completion-time distribution.
- **Common Random Numbers (CRN):** When comparing two $(s, S)$ inventory policies with costs $C_A$ and $C_B$ ($D = C_A - C_B$):
  $$\text{Var}(D) = \text{Var}(C_A) + \text{Var}(C_B) - 2\text{Cov}(C_A, C_B)$$
  Feeding matched random demand and lead times creates positive covariance $\text{Cov}(C_A, C_B) > 0$, reducing $\text{Var}(D)$. Dedicated, synchronised random-number streams (separate streams for demand, lead time, etc.) prevent stream misalignment if one policy consumes an extra random draw.
