#!/usr/bin/env python3
"""
optimal-answer-discovery — Example Implementation
===================================================

This script implements the Sequential Elimination algorithm for discovering
correct answers to ABCD multiple-choice questions using only aggregate score
feedback (no per-question feedback).

This is a SIMULATION. It does not connect to any real platform or API.
The scoring function is a local, deterministic mock that mimics a black-box
test system.

Usage:
    python src/sequential_elimination.py [--questions N] [--seed S]

Author:
    NEXUS (Cybersecurity Intelligence Subsystem)
"""

import argparse
import random
import sys
from typing import List


# ============================================================
# 1. SCORING SIMULATOR — Black-box scoring function
# ============================================================
# This is the ONLY part that would be replaced when integrating
# with a real platform. The algorithm is otherwise platform-agnostic.
# ============================================================

def simulate_score(submitted: List[str], answer_key: List[str]) -> int:
    """
    Simulate the platform's scoring function.

    Returns the total number of correct answers (+1 per correct, 0 otherwise).
    This is a deterministic function: identical inputs → identical outputs.

    In a real deployment, this would be replaced by an actual API call
    that submits answers and returns the score.

    Args:
        submitted: List of submitted answers (A/B/C/D).
        answer_key: List of correct answers (A/B/C/D) — hidden from the algorithm.

    Returns:
        Integer score in range [0, N].
    """
    return sum(1 for s, k in zip(submitted, answer_key) if s == k)


# ============================================================
# 2. SEQUENTIAL ELIMINATION ALGORITHM
# ============================================================
# As documented in ALGORITHM.md Section 4.
#
# Strategy:
#   1. Baseline: submit all A → S_A
#   2. For each question i:
#      a. Submit A except i=B → S_i
#         • Δ = +1 → answer is B
#         • Δ = −1 → answer is A
#         • Δ =  0 → unknown (C or D) → go to (b)
#      b. Submit A except i=C → S_i'
#         • Δ' = +1 → answer is C
#         • Δ' =  0 → answer is D
# ============================================================

def sequential_elimination(
    submit_fn,  # Callable[[List[str]], int]
    N: int,
) -> List[str]:
    """
    Recover the correct answer key for N questions using Sequential Elimination.

    Args:
        submit_fn: A function that accepts a list of N answers (A/B/C/D)
                   and returns an integer score in [0, N].
                   This is the black-box scoring oracle.

    Returns:
        A list of N answers (A/B/C/D) — the recovered answer key.

    Complexity:
        Worst-case attempts: 2N + 1
        Best-case attempts:  N + 1
    """
    # --- Step 1: Baseline ---
    if N == 0:
        return [], 0

    all_a = ['A'] * N
    score_baseline = submit_fn(all_a)
    attempt_count = 1  # account for the baseline

    recovered = [''] * N

    # --- Step 2: Per-question probing ---
    for i in range(N):
        # ---- Step 2a: A/B Probe ----
        attempt_b = all_a.copy()
        attempt_b[i] = 'B'
        score_b = submit_fn(attempt_b)
        attempt_count += 1

        delta_b = score_b - score_baseline

        if delta_b == +1:
            recovered[i] = 'B'
            continue
        elif delta_b == -1:
            recovered[i] = 'A'
            continue
        # delta_b == 0 → answer is C or D
        # Fall through to Step 2b.

        # ---- Step 2b: A/C Probe ----
        attempt_c = all_a.copy()
        attempt_c[i] = 'C'
        score_c = submit_fn(attempt_c)
        attempt_count += 1

        delta_c = score_c - score_baseline

        if delta_c == +1:
            recovered[i] = 'C'
        else:
            # delta_c == 0 → answer is D
            recovered[i] = 'D'

    return recovered, attempt_count


# ============================================================
# 3. VERIFICATION
# ============================================================

def verify_recovered(recovered: List[str], answer_key: List[str]) -> bool:
    """Return True if the recovered key exactly matches the hidden answer key."""
    return recovered == answer_key


# ============================================================
# 4. MAIN — Run the simulation and report results
# ============================================================

def run_simulation(N: int, seed: int = None) -> dict:
    """
    Run the full Sequential Elimination simulation.

    Args:
        N: Number of questions.
        seed: Random seed for reproducibility.

    Returns:
        Dictionary with results.
    """
    if seed is not None:
        random.seed(seed)

    # Generate a random answer key (hidden from the algorithm)
    answer_key = [random.choice(['A', 'B', 'C', 'D']) for _ in range(N)]

    print(f"{'='*60}")
    print(f"  OPTIMAL ANSWER DISCOVERY — Simulation")
    print(f"  THUẬT TOÁN PHÁT HIỆN ĐÁP ÁN TỐI ƯU — Mô phỏng")
    print(f"{'='*60}")
    print(f"\n  Questions / Số câu hỏi:  {N}")
    print(f"  Random seed / Hạt giống: {seed or 'N/A'}")
    print(f"  Answer key / Đáp án:      {''.join(answer_key)}")
    print(f"  {'─'*58}")

    # Wrap the scoring function to track attempts
    def scorable_submission(answers: List[str]) -> int:
        return simulate_score(answers, answer_key)

    # Run the algorithm
    recovered, attempts_used = sequential_elimination(scorable_submission, N)

    # Verify
    correct = verify_recovered(recovered, answer_key)
    score = simulate_score(recovered, answer_key)

    # Stats
    lower_bound_n = N + 1  # best case
    upper_bound_n = 2 * N + 1  # worst case
    theoretical_min = max(1, round((2 * N) / (__import__('math').log2(N + 1)))) if N > 1 else 1
    efficiency = (lower_bound_n / attempts_used) * 100 if attempts_used > 0 else 0

    print(f"\n  {'─'*58}")
    print(f"  RESULTS / KẾT QUẢ:")
    print(f"  {'─'*58}")
    print(f"  Recovered key / Đáp án tìm được: {''.join(recovered)}")
    print(f"  Correct / Chính xác:              {score}/{N} ({100*score//N if N > 0 else 0}%)")
    print(f"  Full match / Khớp hoàn toàn:      {'✓ YES / CÓ' if correct else '✗ NO / KHÔNG'}")
    print(f"  {'─'*58}")
    print(f"  ATTEMPTS / SỐ LẦN NỘP:")
    print(f"  {'─'*58}")
    print(f"  Attempts used / Đã dùng:          {attempts_used}")
    print(f"  Best-case (N+1) / Tốt nhất:       {lower_bound_n}")
    print(f"  Worst-case (2N+1) / Xấu nhất:     {upper_bound_n}")
    print(f"  Theor. lower bound / Cận dưới:    {theoretical_min}")
    print(f"  Efficiency so far / Hiệu suất:    {efficiency:.1f}% of best case")
    print(f"  {'='*60}")

    return {
        "N": N,
        "seed": seed,
        "answer_key": answer_key,
        "recovered": recovered,
        "attempts_used": attempts_used,
        "score": score,
        "full_match": correct,
        "lower_bound": lower_bound_n,
        "upper_bound": upper_bound_n,
        "theoretical_min": theoretical_min,
    }


# ============================================================
# 5. SELF-TEST — Built-in verification
# ============================================================

def self_test():
    """Run the algorithm on a fixed answer key to verify correctness.

    If the algorithm is correct, the recovered key must match the hidden key
    exactly, every time, for any possible answer key and any N.
    """
    print(f"\n  {'─'*58}")
    print(f"  SELF-TEST / TỰ KIỂM TRA")
    print(f"  {'─'*58}")

    test_cases = [
        ("All A",        ['A', 'A', 'A', 'A']),
        ("All B",        ['B', 'B', 'B', 'B']),
        ("All C",        ['C', 'C', 'C', 'C']),
        ("All D",        ['D', 'D', 'D', 'D']),
        ("Mixed ABCD",   ['A', 'B', 'C', 'D']),
        ("Reversed DCBA", ['D', 'C', 'B', 'A']),
        ("Random 10",    None),  # generated with seed=42
    ]

    all_passed = True
    for name, key in test_cases:
        if key is None:
            # Generate a deterministic random test
            random.seed(42)
            key = [random.choice(['A', 'B', 'C', 'D']) for _ in range(10)]

        def scorable(answers):
            return simulate_score(answers, key)

        recovered, attempts = sequential_elimination(scorable, len(key))
        passed = (recovered == key)
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"  {status} | {name:18s} | {''.join(key):10s} → {''.join(recovered):10s} | {attempts} attempts")
        if not passed:
            all_passed = False

    print(f"  {'─'*58}")
    print(f"  Overall / Tổng thể: {'✓ ALL PASSED / TẤT CẢ ĐÚNG' if all_passed else '✗ SOME FAILED / CÓ LỖI'}")
    return all_passed


# ============================================================
# ENTRY POINT
# ============================================================

def main():
    parser = argparse.ArgumentParser(
        description="Optimal Answer Discovery — Sequential Elimination Algorithm\n"
                    "Thuật toán phát hiện đáp án tối ưu — Loại bỏ tuần tự",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        '--questions', '-q',
        type=int,
        default=20,
        help="Number of questions (default: 20) / Số câu hỏi (mặc định: 20)",
    )
    parser.add_argument(
        '--seed', '-s',
        type=int,
        default=None,
        help="Random seed for reproducibility / Hạt giống để tái lập kết quả",
    )
    parser.add_argument(
        '--self-test', '-t',
        action='store_true',
        help="Run built-in self-test instead of simulation / Chạy tự kiểm tra thay vì mô phỏng",
    )

    args = parser.parse_args()

    if args.self_test:
        all_ok = self_test()
        sys.exit(0 if all_ok else 1)
    else:
        run_simulation(N=args.questions, seed=args.seed)


if __name__ == "__main__":
    main()
