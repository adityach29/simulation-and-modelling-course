"""
UCS751: Modeling and Simulation - Assignment 2 Verification Script
Author: Aditya Chauhan (Roll No.: 102496001)
"""

import math


def verify_q1_inventory():
    demands = [4, 2, 3, 2, 3, 4, 1, 2, 5, 3, 2, 1]
    lead_times = {4: 1, 8: 2, 12: 0}
    M = 12
    N = 4

    inv = M
    arrivals = {}
    total_received = 0
    total_ending = 0
    total_lost = 0
    orders = 0

    for day, d in enumerate(demands, start=1):
        rec = arrivals.pop(day, 0)
        total_received += rec
        beg = inv + rec
        end = max(0, beg - d)
        lost = max(0, d - beg)
        total_ending += end
        total_lost += lost

        if day % N == 0:
            q = M - end
            orders += 1
            lt = lead_times[day]
            arrivals[day + lt + 1] = q

        inv = end

    avg_end = total_ending / 12
    service_level = (sum(demands) - total_lost) / sum(demands)
    total_cost = orders * 120 + total_ending * 3 + total_lost * 25

    assert total_received == 19
    assert sum(demands) == 32
    assert total_ending == 46
    assert total_lost == 6
    assert orders == 3
    assert round(avg_end, 4) == 3.8333
    assert service_level == 0.8125
    assert total_cost == 648
    return total_ending, total_lost, service_level, total_cost


def verify_q2_prng_tests():
    obs = [
        0.32, 0.58, 0.74, 0.89, 0.45, 0.61, 0.23, 0.14, 0.67, 0.82,
        0.91, 0.50, 0.38, 0.71, 0.85, 0.42, 0.19, 0.63, 0.77, 0.28,
    ]
    counts = [0, 0, 0, 0]
    for x in obs:
        if x < 0.25:
            counts[0] += 1
        elif x < 0.50:
            counts[1] += 1
        elif x < 0.75:
            counts[2] += 1
        else:
            counts[3] += 1

    assert counts == [3, 5, 7, 5], f"Counts mismatch: {counts}"
    chi2 = sum((o - 5) ** 2 / 5 for o in counts)
    assert abs(chi2 - 1.60) < 1e-12

    signs = ["+" if obs[i + 1] > obs[i] else "-" for i in range(len(obs) - 1)]
    runs = 1 + sum(1 for i in range(1, len(signs)) if signs[i] != signs[i - 1])
    assert runs == 10, f"Expected 10 runs, got {runs}"

    n = len(obs)
    mu_a = (2 * n - 1) / 3
    var_a = (16 * n - 29) / 90
    z0 = (runs - mu_a) / math.sqrt(var_a)
    assert abs(z0 - (-1.6684)) < 1e-3
    return chi2, runs, z0


def verify_q3_variates():
    u1, u2 = 0.25, 0.60
    r = math.sqrt(-2.0 * math.log(u1))
    z1 = r * math.cos(2.0 * math.pi * u2)
    z2 = r * math.sin(2.0 * math.pi * u2)
    x1 = 50.0 + 8.0 * z1
    x2 = 50.0 + 8.0 * z2
    assert round(x1, 4) == 39.2231 or round(x1, 4) == 39.2232
    assert round(x2, 4) == 42.1702 or round(x2, 4) == 42.1703

    # Poisson product method
    threshold = math.exp(-1.5)
    u_stream = [0.45, 0.72, 0.90, 0.55]
    prod = 1.0
    draws = 0
    for u in u_stream:
        draws += 1
        prod *= u
        if prod < threshold:
            break
    poisson_n = draws - 1
    assert poisson_n == 3
    return x1, x2, poisson_n


def verify_q4_nasch():
    # Vehicles: (x, v), road length 12, v_max 4
    # Post-randomisation velocities: V1=3, V2=2, V3=3
    positions = [1, 5, 9]
    gaps = [
        (positions[1] - positions[0] - 1) % 12,
        (positions[2] - positions[1] - 1) % 12,
        (positions[0] - positions[2] - 1) % 12,
    ]
    assert gaps == [3, 3, 3]
    new_v = [3, 2, 3]
    new_x = [(positions[i] + new_v[i]) % 12 for i in range(3)]
    assert new_x == [4, 7, 0]
    return new_x, new_v


def verify_q5_batch_means():
    batches = [3.1, 2.7, 3.4, 2.9, 3.6, 2.8, 3.2, 3.1]
    k = len(batches)
    mean = sum(batches) / k
    ss = sum((y - mean) ** 2 for y in batches)
    s2 = ss / (k - 1)
    s = math.sqrt(s2)
    t_crit = 2.365
    h = t_crit * s / math.sqrt(k)
    ci = (mean - h, mean + h)
    assert round(mean, 2) == 3.10
    assert abs(ss - 0.64) < 1e-12
    assert round(ci[0], 4) == 2.8472
    assert round(ci[1], 4) == 3.3528
    return mean, h, ci


if __name__ == "__main__":
    verify_q1_inventory()
    verify_q2_prng_tests()
    verify_q3_variates()
    verify_q4_nasch()
    verify_q5_batch_means()
    print("All Assignment 2 checks passed successfully.")
