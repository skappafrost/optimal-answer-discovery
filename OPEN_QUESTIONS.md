# Open Questions / Câu hỏi mở

> This file documents assumptions and unknowns about the deployment platform.
> It preserves these as open questions rather than making assumptions.
>
> Tệp này ghi lại các giả định và điều chưa rõ về nền tảng triển khai.
> Các câu hỏi được giữ nguyên thay vì đưa ra giả định.

---

## Scoring Model / Mô hình chấm điểm

**Q1:** Is the scoring model exactly **+1 per correct answer, 0 otherwise**?  
Or does it include negative marking (−1 for wrong answers)?  
Or weighted scoring (some questions worth more points)?

*Impact:* The decision thresholds (Δ ∈ {−1, 0, +1}) change if scoring is different. With negative marking, Δ ∈ {−2, 0, +2}. With weighted scoring, each question i has weight w_i and δ ∈ {−w_i, 0, +w_i}.

---

**Q2:** Is the score returned as an integer, or could there be partial credit (e.g., 0.5 points for partially correct)?

*Impact:* Fractional scores would require tolerance-based comparison rather than exact equality.

---

## Question Format / Định dạng câu hỏi

**Q3:** Are questions **single-select** (exactly 1 correct answer) or **multi-select** (any subset of A/B/C/D may be correct)?

*Impact:* Multi-select increases per-question entropy from 4 to 16 possibilities. The algorithm would need 4 probe types (test each option independently) instead of 2, extending total attempts to 4N + 1.

---

**Q4:** Is there always exactly 4 options (A/B/C/D), or can the number of options vary between questions?

*Impact:* Variable option counts would change the encoding scheme. The 2-bit vector representation only works for exactly 4 options.

---

## Platform Behavior / Hành vi của nền tảng

**Q5:** Is the scoring function **deterministic**?  
Will submitting the same answer set always produce the same score?

*Impact:* Non-deterministic feedback would require repeated probing (e.g., majority vote over 3 attempts) to obtain reliable Δ values, increasing total attempts.

---

**Q6:** Does the platform **randomize answer order** between attempts?  
Specifically, are the labels A/B/C/D attached to the same content across attempts, or are they shuffled?

*Impact:* If labels are randomly reassigned per attempt, the A→B→C encoding becomes meaningless. If labels are stable but content within them is randomized, the algorithm is unaffected (it addresses labels, not content positions).

---

**Q7:** Is the set of questions **fixed** across attempts, or can the platform rotate question bank items?

*Impact:* Question rotation would break the assumption that attempts are comparable. The algorithm requires the same question set each time.

---

## Operational Constraints / Ràng buộc hoạt động

**Q8:** Are there **rate limits** or **time limits** on submission attempts?

*Impact:* Rate limits affect the feasibility of the algorithm in practice. With a limit of, say, 5 attempts per hour, a run of 2N+1 = 101 attempts would take over 20 hours.

---

**Q9:** Is there a **cooldown period** between attempts, or are they instant?

*Impact:* Cooldown periods affect total wall-clock time. The algorithm's attempt count is theoretical; real time depends on platform throttling.

---

**Q10:** What happens at the boundaries?  
- N = 0?  
- N = 1?  
- Score returns the full range [0, N] or is truncated?

*Impact:* Edge cases may need special handling in real integration.

---

## Integration / Tích hợp

**Q11:** How is the API accessed?  
- REST API?  
- Web UI automation?  
- Direct database access?

*Impact:* The integration mechanism affects error handling, concurrency, and rate limiting.

---

**Q12:** Is there an existing authentication mechanism (session tokens, API keys, OAuth)?

*Impact:* Session expiry or token rotation mid-run could invalidate intermediate probe results.

---

## Algorithmic / Thuật toán

**Q13:** Is the **A/B/C/D labeling** policy known?  
Are answers identified by position (options arranged in a circle) or by explicit letter labeling?

*Impact:* If the platform uses positional options (first/second/third/fourth) rather than letters, the encoding changes but the algorithm structure remains.

---

**Q14:** Is there a **pass/fail threshold** (e.g., need 80% to pass) rather than raw score feedback?

*Impact:* A pass/fail binary output provides even less information than aggregate score, but difference measurement still works: Δ becomes "did the outcome change from pass to fail or vice versa?".

---

---

## Verification Findings / Phát hiện từ Kiểm tra

The following questions have been **verified through exhaustive testing** and can be considered **CLOSED**:

**Q5 (Determinism):** ✅ **CLOSED** — The algorithm **REQUIRES** deterministic scoring.  
*Evidence:* 5% random noise → 81% failure rate in 100 trials (N=20).  
*Impact:* Any real platform must guarantee that same answers → same score.

**Q10 (Edge cases):** ✅ **CLOSED — Handled.**  
*Evidence:* N=0 returns `([], 0)` correctly. N=1 all 4 variants pass.  
*Impact:* No special handling needed beyond the `if N == 0` guard.

Additional findings:

**Q15 (Group testing / Random matrix injectivity):** ⚠️ **NOT SUPPORTED.**  
*Evidence:* Random binary matrices with k < N have **62% collision rate** (N=10, k=8, 100 matrices tested).  
*Impact:* Group testing with k < N measurements does NOT guarantee unique recovery for δ ∈ {−1, 0, +1}ᴺ.

**Q16 (Compressed sensing applicability):** ⚠️ **NOT APPLICABLE.**  
*Evidence:* δ_B and δ_C vectors are ~50% dense (5000+ trials, N=100). Compressed sensing requires sparsity (≪N nonzeros).  
*Impact:* Compressed sensing theory does not apply to this problem.

**Q17 (O(N/log N) achievability):** ⚠️ **OPEN — Theoretical bound only.**  
*Status:* The information-theoretic lower bound ⌈2N/log₂(N+1)⌉ is valid but no constructive algorithm achieving it is known. This is an open research direction.

---

*These open questions are preserved for future development. They should be clarified with the platform owner before production integration.*  
*Verified questions (Q5, Q10) are closed with empirical evidence.*

*Các câu hỏi mở này được lưu lại để phát triển sau này. Cần làm rõ với chủ nền tảng trước khi tích hợp vào sản phẩm.*  
*Các câu hỏi đã kiểm tra (Q5, Q10) đã đóng với bằng chứng thực nghiệm.*
