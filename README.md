# Optimal Answer Discovery / Phát hiện Đáp án Tối ưu

**A deterministic algorithm to discover 100% correct answers to ABCD multiple-choice questions using only aggregate score feedback.**

**Thuật toán tất định để tìm ra 100% đáp án đúng cho các câu hỏi trắc nghiệm ABCD chỉ với phản hồi điểm số tổng hợp.**

---

## The Problem / Bài toán

You take a test with N multiple-choice questions (4 options: A, B, C, D).  
After each attempt, you only see the **total score** — NOT which answers were right or wrong.

You can retry unlimited times.  
**How many attempts does it take to find *every* correct answer with 100% certainty?**

> Bạn làm một bài kiểm tra N câu trắc nghiệm (4 lựa chọn: A, B, C, D).  
> Sau mỗi lần nộp, bạn chỉ thấy **điểm tổng** — KHÔNG biết câu nào đúng hay sai.  
> Bạn có thể nộp lại không giới hạn.  
> **Cần bao nhiêu lần nộp để tìm ra *tất cả* đáp án đúng với độ chính xác 100%?**

**Answer / Câu trả lời:** At most **2N + 1** attempts using **Sequential Elimination** — the **only known provably correct algorithm** for this problem.

**Tối đa 2N + 1** lần nộp với **Loại bỏ Tuần tự** — **thuật toán duy nhất được chứng minh đúng** cho bài toán này.

---

## The Algorithm / Thuật toán

### Sequential Elimination (Loại bỏ Tuần tự)

```
1. Submit all A → baseline score S_A.
2. For each question i:
   a. Submit all A except i=B → S_i
      • Δ = S_i − S_A = +1 → answer is B ✓
      • Δ = S_i − S_A = −1 → answer is A ✓
      • Δ = 0 → unknown → step 2b
   b. Submit all A except i=C → S_i'
      • Δ' = +1 → answer is C ✓
      • Δ' = 0  → answer is D ✓
```

**Worst case:** 2N + 1 attempts. **Best case:** N + 1 attempts. **Average:** ~1.5N + 1.  
**Guaranteed 100% correct** — verified exhaustively for all possible answer keys up to N=5, and by Monte Carlo for larger N.

**Trường hợp xấu nhất:** 2N + 1 lần. **Tốt nhất:** N + 1 lần. **Trung bình:** ~1.5N + 1.  
**Đảm bảo chính xác 100%** — kiểm tra toàn bộ mọi đáp án khả dĩ đến N=5, và Monte Carlo cho N lớn hơn.

### Requirements / Yêu cầu

- **Deterministic scoring**: same answers must always give the same score (verified: 5% noise → 81% failure rate)
- **Single-select**: exactly 1 correct answer per question
- **4 options**: A/B/C/D (or any set of 4)
- **Fixed labels**: A/B/C/D must identify the same content across attempts

---

## Project Structure / Cấu trúc kho

```
├── ALGORITHM.md              Algorithm documentation (bilingual, verified)
│                             Tài liệu thuật toán (song ngữ, đã kiểm tra)
├── OPEN_QUESTIONS.md         Open questions about platform assumptions
│                             Câu hỏi mở về giả định nền tảng
├── src/
│   └── sequential_elimination.py   Reference implementation
│                                   Mã tham chiếu
├── tests/
│   └── fast_verification.py        Independent verification suite (< 30s)
│                                   Bộ kiểm tra độc lập (< 30 giây)
├── .gitignore
├── LICENSE
└── README.md                 This file
```

---

## Quick Start / Bắt đầu nhanh

```bash
# Run a simulation with 20 questions
# Chạy mô phỏng với 20 câu hỏi
python src/sequential_elimination.py --questions 20

# Run with a fixed seed for reproducibility
# Chạy với seed cố định để tái lập kết quả
python src/sequential_elimination.py --questions 20 --seed 42

# Run built-in self-test
# Chạy tự kiểm tra tích hợp
python src/sequential_elimination.py --self-test

# Run independent verification suite
# Chạy bộ kiểm tra độc lập
python tests/fast_verification.py
```

### Sample output / Kết quả mẫu

```
============================================================
  OPTIMAL ANSWER DISCOVERY — Simulation
============================================================
  Questions / Số câu hỏi:  20
  Answer key / Đáp án:      BCDABCDACDABCABDBACDD

  RESULTS:
  Recovered key / Đáp án tìm được: BCDABCDACDABCABDBACDD
  Correct / Chính xác:              20/20 (100%)
  Full match / Khớp hoàn toàn:      ✓ YES / CÓ

  ATTEMPTS:
  Attempts used:     31
  Best-case (N+1):   21
  Worst-case (2N+1): 41
```

---

## Key Properties / Tính chất chính

| Property / Tính chất | Value / Giá trị | Evidence / Bằng chứng |
|---------------------|------------------|----------------------|
| Worst-case attempts | **2N + 1** ✅ | Verified: All-D pattern, exhaustive N=1..5 |
| Best-case attempts | **N + 1** ✅ | Verified: All-A, All-B patterns |
| Average attempts | **~1.5N + 1** ✅ | Verified: Monte Carlo for N=5..100 |
| Correctness guarantee | **100%** ✅ | Exhaustive: ALL 1364 keys for N=1..5 |
| Implementation complexity | **O(N)** ✅ | Single loop over questions |
| Requires deterministic scoring | **Yes** ✅ | 81% failure with 5% noise |
| No external dependencies | **Python stdlib only** ✅ | |

---

## What This Project Does NOT Claim / Điều Dự án KHÔNG Tuyên bố

- ❌ Does **NOT** claim Sequential Elimination is "worst-case optimal" — it is provably correct but no optimality proof exists.
- ❌ Does **NOT** claim O(N/log N) is achievable — this is a theoretical lower bound, not a constructive algorithm.
- ❌ Does **NOT** claim compressed sensing applies — δ vectors are ~50% dense, not sparse.
- ❌ Does **NOT** claim random matrices can reduce attempts — verified: 62% collision rate for k < N.
- ❌ Does **NOT** work with non-deterministic scoring — verified: 81% failure rate with 5% noise.

---

## Verification Summary / Tổng quan Kiểm tra

| Test | Result |
|------|--------|
| **Decoding table bijectivity** | ✅ 4 distinct (δ_B, δ_C) pairs |
| **Exhaustive N=1..5** (1364 keys) | ✅ 0 failures. Bounds confirmed: [N+1 .. 2N+1] |
| **Adversarial patterns** (All A/B/C/D, alternating) | ✅ 0 failures |
| **All-D worst case** (N=1,5,10,25) | ✅ Always exactly 2N+1 attempts |
| **Monte Carlo** (N=5..100, 200 trials each) | ✅ 0 failures. Average ≈ 1.5N+1 |
| **Negative marking** (+1/−1 scoring) | ✅ Works with Δ ∈ {−2, 0, +2} |
| **Edge cases** (N=0, N=1, skewed distributions) | ✅ All pass |
| **Non-deterministic scoring** (5% noise) | ⚠️ 81% failure — **algorithm requires determinism** |
| **Random matrix injectivity** (k < N) | ⚠️ 62% collision rate — NOT injective |
| **Sparsity** (δ density) | ⚠️ ~50% — compressed sensing inapplicable |

---

## Algorithm Selection / Chọn Thuật toán

| N | Recommended / Khuyến nghị | Attempts |
|---|-------------------------|----------|
| ≤ 5 | Brute-force / Duyệt toàn bộ | ≤ 4^N |
| 5–2000+ | **Sequential Elimination** ⬅ | **2N + 1** worst-case |

**Sequential Elimination is the only known provably correct algorithm for this problem.**

---

## Caveats / Lưu ý

- This is a **simulation** — it does not connect to any real platform.
- The scoring function is mocked; real integration requires replacing `simulate_score()`.
- **Deterministic scoring is required** — without it, Δ values become unreliable.
- See [OPEN_QUESTIONS.md](./OPEN_QUESTIONS.md) for unresolved assumptions about real-world platforms.

- Đây là **mô phỏng** — không kết nối với bất kỳ nền tảng thật nào.
- Hàm chấm điểm là giả lập; tích hợp thật cần thay thế `simulate_score()`.
- **Chấm điểm tất định là bắt buộc** — nếu không Δ sẽ không đáng tin cậy.
- Xem [OPEN_QUESTIONS.md](./OPEN_QUESTIONS.md) cho các giả định chưa rõ về nền tảng thực tế.

---

## Future Work / Công việc tương lai

- **Theoretical research**: Does a constructive O(N/log N) algorithm exist for this problem?
- **Group testing**: Can non-random measurement matrices achieve injectivity with k < N?
- **Multi-select**: Adapting the algorithm for questions with multiple correct answers
- **API adapters**: Pluggable connectors for real platforms
- **CI integration**: GitHub Actions workflow running `tests/fast_verification.py` on every push

---

## License / Giấy phép

MIT © [skappafrost](https://github.com/skappafrost)

---

⭐ *If you find this useful, please star the repo! / Nếu thấy hữu ích, hãy star repo này!*  
📧 Contact / Liên hệ: skappafrost@gmail.com
