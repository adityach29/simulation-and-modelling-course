"""
UCS751: Modeling and Simulation - Assignment 1 Verification Script
Author: Aditya Chauhan (Roll No.: 102496001)
"""

import math


def verify_q1_queue():
    iats = [0, 3, 2, 5, 1, 4, 6, 2]
    services = [4, 5, 3, 2, 6, 3, 4, 3]

    at = 0
    prev_se = 0
    total_wait = 0
    total_sys = 0
    total_idle = 0
    waited_count = 0
    rows = []

    for idx, (iat, s) in enumerate(zip(iats, services), start=1):
        at = 0 if idx == 1 else at + iat
        st = max(at, prev_se)
        se = st + s
        w = st - at
        t = se - at
        idle = max(0, at - prev_se)
        if w > 0:
            waited_count += 1
        total_wait += w
        total_sys += t
        total_idle += idle
        prev_se = se
        rows.append((idx, at, st, se, w, t, idle))

    n = len(iats)
    wq = total_wait / n
    p_wait = waited_count / n
    avg_sys = total_sys / n
    rho = sum(services) / prev_se
    lq = total_wait / prev_se

    assert wq == 2.625, f"Expected Wq=2.625, got {wq}"
    assert p_wait == 0.875, f"Expected P(wait)=0.875, got {p_wait}"
    assert avg_sys == 6.375, f"Expected W=6.375, got {avg_sys}"
    assert rho == 1.0, f"Expected rho=1.0, got {rho}"
    assert lq == 0.7, f"Expected Lq=0.7, got {lq}"
    return rows, wq, p_wait, avg_sys, rho, lq


def verify_q2_lcg_ks():
    a, c, m, x = 9, 5, 16, 3
    seen = set()
    seq = []
    curr = x
    while curr not in seen:
        seen.add(curr)
        curr = (a * curr + c) % m
        seq.append(curr)

    assert len(seq) == 16, f"Expected full period 16, got {len(seq)}"

    first_eight = [val / m for val in seq[:8]]
    expected_eight = [0.0, 0.3125, 0.125, 0.4375, 0.25, 0.5625, 0.375, 0.6875]
    assert first_eight == expected_eight, f"Mismatch: {first_eight}"

    sample = sorted(first_eight[:5])
    n = len(sample)
    d_plus = max((i + 1) / n - sample[i] for i in range(n))
    d_minus = max(sample[i] - i / n for i in range(n))
    d = max(d_plus, d_minus)
    assert abs(d - 0.5625) < 1e-12, f"Expected D=0.5625, got {d}"
    return first_eight, d


def verify_q3_variates():
    u = [0.20, 0.75, 0.40, 0.85, 0.15]
    exp_times = [-5.0 * math.log(1.0 - ui) for ui in u[:3]]
    assert [round(x, 4) for x in exp_times] == [1.1157, 6.9315, 2.5541]

    # Composition: U4=0.85 > 0.65 -> complex exponential with mean 10
    assert u[3] > 0.65
    comp_time = -10.0 * math.log(1.0 - u[4])
    assert round(comp_time, 4) == 1.6252
    return exp_times, comp_time


def verify_q4_petri_and_ca():
    # Incidence matrix A = Post - Pre (5x4)
    A = [
        [-1, 1, 0, 0],
        [1, -1, 0, 0],
        [0, 0, -1, 1],
        [0, 0, 1, -1],
        [-1, 1, -1, 1],
    ]
    y = [0, 1, 0, 1, 1]
    y_t_A = [sum(y[r] * A[r][c] for r in range(5)) for c in range(4)]
    assert y_t_A == [0, 0, 0, 0], f"Place invariant failed: {y_t_A}"

    # Rule 90 Cellular Automaton (9 cells, periodic boundary)
    state = [0, 0, 0, 0, 1, 0, 0, 0, 0]
    history = [state[:]]
    for _ in range(3):
        next_state = [
            state[(i - 1) % 9] ^ state[(i + 1) % 9] for i in range(9)
        ]
        state = next_state
        history.append(state[:])

    assert history[1] == [0, 0, 0, 1, 0, 1, 0, 0, 0]
    assert history[2] == [0, 0, 1, 0, 0, 0, 1, 0, 0]
    assert history[3] == [0, 1, 0, 1, 0, 1, 0, 1, 0]
    return history


def verify_q5_sample_size():
    z, s, e = 1.96, 620.0, 80.0
    n_req = math.ceil((z * s / e) ** 2)
    assert n_req == 231, f"Expected 231, got {n_req}"
    additional = n_req - 40
    assert additional == 191
    return n_req, additional


if __name__ == "__main__":
    verify_q1_queue()
    verify_q2_lcg_ks()
    verify_q3_variates()
    verify_q4_petri_and_ca()
    verify_q5_sample_size()
    print("All Assignment 1 checks passed successfully.")
