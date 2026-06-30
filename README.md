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

**Answer / Câu trả lời:** At most **2N + 1** attempts using Sequential Elimination.  
**Tối đa 2N + 1** lần nộp với thuật toán Loại bỏ Tuần tự.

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

**Worst case:** 2N + 1 attempts. **Best case:** N + 1 attempts.  
**Guaranteed correct** — difference measurement isolates each question.

**Trường hợp xấu nhất:** 2N + 1 lần. **Tốt nhất:** N + 1 lần.  
**Đảm bảo chính xác** — đo lường chênh lệch cô lập từng câu.

---

## Repository Structure / Cấu trúc kho

```
├── ALGORITHM.md              Algorithm documentation (bilingual)
│                             Tài liệu thuật toán (song ngữ)
├── OPEN_QUESTIONS.md         Open questions about platform assumptions
│                             Câu hỏi mở về giả định nền tảng
├── src/
│   └── sequential_elimination.py   Example implementation (simulation)
│                                   Mã ví dụ (mô phỏng)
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
```

### Sample output / Kết quả mẫu

```
============================================================
  OPTIMAL ANSWER DISCOVERY — Simulation
  THUẬT TOÁN PHÁT HIỆN ĐÁP ÁN TỐI ƯU — Mô phỏng
============================================================

  Questions / Số câu hỏi:  20
  Answer key / Đáp án:      BCDABCDACDABCABDBACDD
  ──────────────────────────────────────────────────────────

  RESULTS / KẾT QUẢ:
  ──────────────────────────────────────────────────────────
  Recovered key / Đáp án tìm được: BCDABCDACDABCABDBACDD
  Correct / Chính xác:              20/20 (100%)
  Full match / Khớp hoàn toàn:      ✓ YES / CÓ
  ──────────────────────────────────────────────────────────
  ATTEMPTS / SỐ LẦN NỘP:
  ──────────────────────────────────────────────────────────
  Attempts used / Đã dùng:          31
  Best-case (N+1) / Tốt nhất:       21
  Worst-case (2N+1) / Xấu nhất:     41
```

---

## Key Properties / Tính chất chính

| Property / Tính chất | Value / Giá trị |
|---------------------|------------------|
| Worst-case attempts / Số lần nộp tối đa | **2N + 1** |
| Best-case attempts / Số lần nộp tối thiểu | **N + 1** |
| Correctness guarantee / Đảm bảo đúng | **100%** — proven / đã chứng minh |
| Implementation complexity / Độ phức tạp | **O(N)** |
| No external dependencies / Không phụ thuộc | Uses Python stdlib only / Chỉ dùng thư viện chuẩn |
| Deterministic / Tất định | Yes — same hidden key → same attempts / Cùng đáp án → cùng kết quả |

---

## When to Use / Khi nào nên dùng

| N | Recommended / Khuyến nghị | Attempts / Số lần |
|---|-------------------------|-------------------|
| ≤ 5 | Brute-force (4^N) | ≤ 1024 |
| 5–200 | **Sequential Elimination ⬅** | **2N+1** |
| > 200 | Group testing (theoretical) | ≈ 2N/log₂N |

---

## Caveats / Lưu ý

- This is a **simulation** — it does not connect to any real platform.
- The scoring function is mocked; real integration requires replacing `simulate_score()`.
- See [OPEN_QUESTIONS.md](./OPEN_QUESTIONS.md) for unresolved assumptions about real-world platforms.

- Đây là **mô phỏng** — không kết nối với bất kỳ nền tảng thật nào.
- Hàm chấm điểm là giả lập; tích hợp thật cần thay thế `simulate_score()`.
- Xem [OPEN_QUESTIONS.md](./OPEN_QUESTIONS.md) cho các giả định chưa rõ về nền tảng thực tế.

---

## Future Work / Công việc tương lai

- **Group testing** — sparse binary matrices to approach theoretical minimum (~2N/log₂N attempts)
- **Weighted questions** — support non-uniform scoring
- **Multi-select** — adapt for questions with multiple correct answers
- **API adapters** — pluggable connectors for real platforms

- **Kiểm thử nhóm** — ma trận nhị phân thưa để tiến gần giới hạn lý thuyết
- **Câu hỏi có trọng số** — hỗ trợ chấm điểm không đồng đều
- **Nhiều đáp án đúng** — thích ứng cho câu hỏi chọn nhiều
- **Bộ kết nối API** — đầu nối cắm được cho nền tảng thật

---

## License / Giấy phép

MIT © [skappafrost](https://github.com/skappafrost)

---

⭐ *If you find this useful, please star the repo! / Nếu thấy hữu ích, hãy star repo này!*  
📧 Contact / Liên hệ: skappafrost@gmail.com
