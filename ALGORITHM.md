# Optimal Answer Discovery Algorithm
# Thuật toán Phát hiện Đáp án Tối ưu

> **Status / Trạng thái:** Concept · Snapshot for future development  
> **Author / Tác giả:** NEXUS (Cybersecurity Intelligence Subsystem)

---

## 1. Problem Formalization / Bài toán hình thức

### Input / Đầu vào
- **N** multiple-choice questions.
- Each question has exactly **4 options**: A, B, C, D.
- Exactly **1 correct answer** per question (single-select).

### Feedback / Phản hồi
- Each attempt returns only the **total score** — an integer in range [0, N].
- **No per-question feedback** — you do NOT learn which specific answers are correct or incorrect.
- Unlimited retry attempts on the same question set.

### Goal / Mục tiêu
Determine the **100% correct answer key** for all N questions while minimizing the number of attempts.

### Constraint / Ràng buộc
The scoring model is an external black box. The only observable signal is the change in aggregate score between attempts.

---

## 2. Information-Theoretic Lower Bound
## Giới hạn dưới theo lý thuyết thông tin

| Measure | Value |
|---------|-------|
| Total possible answer keys | 4^N |
| Information content | log₂(4^N) = **2N bits** |
| Feedback per attempt | Integer in [0, N] → at most **log₂(N+1) bits** |
| **Minimum attempts required** | **⌈2N / log₂(N+1)⌉** |

### Examples / Ví dụ

| N | Lower bound / Giới hạn dưới |
|---|---------------------------|
| 10 | ⌈20 / 3.46⌉ = **6** |
| 25 | ⌈50 / 4.70⌉ = **11** |
| 50 | ⌈100 / 5.67⌉ = **18** |
| 100 | ⌈200 / 6.66⌉ = **31** |
| 200 | ⌈400 / 7.66⌉ = **53** |

No algorithm can beat this bound. The question is how close a practical algorithm can get.

> **Open question:** Is the scoring model exactly +1 per correct answer, 0 otherwise? The bound assumes uniform scoring.

---

## 3. The Optimal Strategy: Two-Phase Linear Probing
## Chiến lược tối ưu: Thăm dò tuyến tính hai giai đoạn

### 3.1 Core Insight / Ý tưởng chính

Each answer can be encoded as a **2-bit vector**:

| Answer / Đáp án | Bit₀ | Bit₁ | Binary code / Mã nhị phân |
|----------------|------|------|--------------------------|
| A | 0 | 0 | 00 |
| B | 1 | 0 | 01 |
| C | 0 | 1 | 10 |
| D | 1 | 1 | 11 |

The key observation: **changing a single question's answer from A to another option has a predictable effect on the total score**. By designing probe attempts as *difference measurements*, we reconstruct per-question answers from aggregate scores.

The core principle: if two attempts differ at exactly one position i, the score difference reveals information about question i alone — all other positions cancel.

### 3.2 Phase 1: A/B Probing (determines δ_B)
## Giai đoạn 1: Dò A/B (xác định δ_B)

For a single probe attempt, we select one question i and change its answer from A to B while keeping all other questions at A.

Let δ_B_i ∈ {−1, 0, +1} denote the score change contributed by question i when switching from A to B:

- δ_B_i = **+1** → the correct answer is **B** (switching from A to B gains 1 point)
- δ_B_i = **−1** → the correct answer is **A** (switching from A to B loses 1 point)
- δ_B_i = **0** → the correct answer is **C** or **D** (switching from A to B does not affect score)

For a probe attempt j that modifies a subset of questions Sⱼ:

```
Scoreⱼ − Score_{all-A} = ∑_{i∈Sⱼ} δ_B_i
```

This is a **linear measurement** of the vector **δ_B** ∈ {−1, 0, +1}ᴺ.

### 3.3 Phase 2: A/C Probing (determines δ_C)
## Giai đoạn 2: Dò A/C (xác định δ_C)

Same structure, but we switch between A and C:

Let δ_C_i ∈ {−1, 0, +1} denote the score change when switching from A to C:

- δ_C_i = **+1** → correct answer is **C**
- δ_C_i = **−1** → correct answer is **A**
- δ_C_i = **0** → correct answer is **B** or **D**

### 3.4 Decoding Table / Bảng giải mã

From (δ_B, δ_C), each question's answer is uniquely determined:

| δ_B | δ_C | Answer / Đáp án |
|-----|-----|----------------|
| −1 | −1 | **A** |
| +1 | 0 | **B** |
| 0 | +1 | **C** |
| 0 | 0 | **D** |

**Proof of uniqueness / Chứng minh tính duy nhất:**

Each of the four answers produces a distinct (δ_B, δ_C) pair, spanning the entire space of outcomes. No two correct answers can produce the same pair.

---

## 4. The Practical Champion: Sequential Elimination
## Giải pháp thực tiễn: Loại bỏ tuần tự

### 4.1 Full Procedure / Quy trình đầy đủ

```
Step 1 — BASELINE:
   Submit all A answers.
   Record score S_A (baseline score).
   This equals the count of questions where A is correct.

Step 2 — PER-QUESTION PROBING:
   For each question i from 1 to N:

   Step 2a — A/B PROBE:
      Submit: all A except question i = B.
      Record score S_i.
      Compute Δ = S_i − S_A.

      If Δ = +1 → answer is B.      ✓ DONE with question i.
      If Δ = −1 → answer is A.      ✓ DONE with question i.
      If Δ =  0 → answer is C or D. → proceed to Step 2b.

   Step 2b — A/C PROBE:
      Submit: all A except question i = C.
      Record score S_i'.
      Compute Δ' = S_i' − S_A.

      If Δ' = +1 → answer is C.     ✓ DONE.
      If Δ' =  0 → answer is D.     ✓ DONE.
```

```
Bước 1 — THAM CHIẾU:
   Gửi tất cả A.
   Ghi nhận điểm S_A (điểm tham chiếu).

Bước 2 — DÒ TỪNG CÂU:
   Với mỗi câu i từ 1 đến N:

   Bước 2a — DÒ A/B:
      Gửi: tất cả A, ngoại trừ câu i = B.
      Ghi nhận điểm S_i.
      Tính Δ = S_i − S_A.

      Nếu Δ = +1 → đáp án là B.     ✓ XONG.
      Nếu Δ = −1 → đáp án là A.     ✓ XONG.
      Nếu Δ =  0 → đáp án là C hoặc D. → sang Bước 2b.

   Bước 2b — DÒ A/C:
      Gửi: tất cả A, ngoại trừ câu i = C.
      Ghi nhận điểm S_i'.
      Tính Δ' = S_i' − S_A.

      Nếu Δ' = +1 → đáp án là C.    ✓ XONG.
      Nếu Δ' =  0 → đáp án là D.    ✓ XONG.
```

### 4.2 Correctness Proof / Chứng minh tính đúng đắn

The algorithm is correct because:

1. **Difference measurement isolates each question**: each probe attempt differs from the baseline at exactly one position i. The score difference Δ = S_i − S_A depends **only** on question i, because all other N−1 positions are identical between the two attempts and cancel by subtraction.

2. **The outcome space is fully covered**: the four possible correct answers map to four distinct (Δ_B, Δ_C) pairs. No ambiguity exists:
   - A: Δ_B = −1, Δ_C = −1
   - B: Δ_B = +1, Δ_C = 0
   - C: Δ_B = 0, Δ_C = +1
   - D: Δ_B = 0, Δ_C = 0

3. **No external randomness**: the scoring function is deterministic — identical answer sets always produce identical scores. Determinism ensures reproducibility of each probe.

### 4.3 Complexity Analysis / Phân tích độ phức tạp

| Case / Trường hợp | Attempts / Số lần nộp | Description / Mô tả |
|-------------------|----------------------|---------------------|
| **Best / Tốt nhất** | **N + 1** | All answers are A or B (identified after first probe per question) |
| **Average / Trung bình** | **~1.5N + 1** | Approximately half need a second probe |
| **Worst / Xấu nhất** | **2N + 1** | All answers are D (both probes always show Δ = 0) |

> The information-theoretic lower bound is tighter for large N, but this approach is guaranteed correct with simple O(N) implementation.

---

## 5. Measurement Matrices and Group Testing
## Ma trận đo lường và Kiểm thử nhóm

### 5.1 Beyond Per-Question Probing / Vượt ra ngoài dò từng câu

Instead of testing one question per attempt, we can test **groups** of questions simultaneously. Each attempt becomes a linear combination of single-question changes.

Let M be a k × N binary matrix where Mⱼᵢ = 1 if question i is modified in probe j, and 0 otherwise.

**Phase 1 (A/B):** y_B = M · δ_B  
**Phase 2 (A/C):** y_C = M · δ_C

We solve for δ_B and δ_C given y_B, y_C, and M.

### 5.2 Matrix Design Options / Lựa chọn thiết kế ma trận

| Matrix type / Loại ma trận | k needed | Decoding / Giải mã | Characteristics / Đặc điểm |
|---------------------------|----------|-------------------|---------------------------|
| **Identity** (I) | k = N | Trivial (M⁻¹ = I) | Sequential elimination |
| **Hadamard / Walsh** | k = N | O(N²) linear solve | Deterministic, exact |
| **Random binary** | k ≈ 0.6N–0.8N | Compressed sensing (ℓ₁ recovery) | ≈40–50% fewer attempts |
| **Sparse random** | k ≈ 2N/log(N) | Integer programming or belief propagation | Approaches information bound |

### 5.3 The Theoretical Frontier: O(N/log N)
## Biên giới lý thuyết: O(N/log N)

For very large N where 2N+1 attempts is prohibitive:

1. **Design M** as a k × N binary matrix with k ≈ 2N / log₂(N+1), using columns from a binary code with minimum distance ≈ k/2 (BCH codes, random sparse construction).

2. **Total attempts**: 2k + 2 (including two baselines: all-A, all-B).

3. **Decoder**: Solve the combinatorial recovery problem:
   ```
   Given y_B = M·δ_B, find δ_B ∈ {−1, 0, +1}ᴺ minimizing ‖M·δ_B − y_B‖₂
   ```
   Approach via:
   - **ℓ₁ relaxation** — treat {−1, 0, +1} as continuous with sparsity prior
   - **Belief propagation** — effective when M is sparse
   - **Branch-and-bound** — practical for N ≤ 200
   - **Learned decoder** — neural network trained on simulated data

4. **Success guarantee**: For well-designed M with k ≥ c·N/log(N) (c ≈ 4), the mapping δ → y is injective with high probability.

> **Note / Lưu ý:** The group testing approach is theoretical and documented here for future development. The Sequential Elimination algorithm (Section 4) is the recommended practical implementation.

---

## 6. Edge Cases and Extensions
## Các trường hợp biên và mở rộng

| Scenario / Tình huống | Impact / Tác động | Mitigation / Giải pháp |
|----------|--------|-------------|
| **Negative marking** (−1 per wrong answer) | δ range changes: A→B gives +2 if B is correct, −2 if A, 0 if C/D. Still linear. | Adjust decision thresholds: Δ ∈ {−2, 0, +2}. Algorithm structure unchanged. |
| **Multi-select** (any subset of A/B/C/D correct per question) | Entropy increases from 4 to 16 possibilities per question. | Need 4 probe types (test each option independently). Total attempts: 4N + 1. |
| **Platform randomizes answer order** per attempt | Labels A/B/C/D are fixed — the platform randomizes the choices (content) not the labels. | No impact. Algorithm addresses labels, not content positions. |
| **Non-uniform scoring** (weighted questions) | Each question i has weight w_i. δ ∈ {−w_i, 0, +w_i}. | Requires weighted decoding. Still linear. |
| **Very small N (N ≤ 5)** | 4^N ≤ 1024 possibilities. | Brute-force enumeration is simpler. |
| **Noisy score feedback** (non-deterministic system) | Single probe Δ may be unreliable. | Use majority vote: repeat each probe 3× and take median. |

---

## 7. Algorithm Selection Guide
## Hướng dẫn chọn thuật toán

| Your N | Recommended / Khuyến nghị | Attempts | Complexity / Độ phức tạp |
|-------|-------------------------|----------|------------------------|
| ≤ 5 | Brute-force enumeration / Duyệt toàn bộ | ≤ 4^N | Trivial |
| 5–200 | **Sequential Elimination** (this project) | **2N+1** worst-case | O(N), simple |
| > 200 | Group testing with integer programming | ≈ 2N/log₂N | O(N²) decoder, complex |

---

## 8. Key References / Tài liệu tham khảo chính

- Group Testing Theory: Du & Hwang (1993), "Combinatorial Group Testing and Its Applications"
- Compressed Sensing: Donoho (2006), "Compressed Sensing"
- Discrete Signal Recovery from Linear Measurements: Candès & Tao (2006)
- Hadamard Matrices: Sylvester (1867), construction for Walsh–Hadamard transform

---

## 9. Open Questions / Câu hỏi mở

This document records the algorithm as designed. Several details depend on the specific deployment platform and are documented as open questions in [OPEN_QUESTIONS.md](./OPEN_QUESTIONS.md).

---

*This document is a snapshot for future development. It preserves the algorithm exactly as designed without adding new ideas or implementation details.*
