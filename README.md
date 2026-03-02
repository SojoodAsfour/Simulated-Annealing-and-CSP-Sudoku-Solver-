# 🧩 Sudoku Solver (CSP Backtracking vs Simulated Annealing)

This project implements and compares **two AI approaches** for solving Sudoku puzzles:
- ✅ **CSP Backtracking** with heuristics (**MRV** & **LCV**)
- 🔥 **Simulated Annealing (SA)** as an optimization approach (minimizing constraint violations)

The solver supports **two grid sizes**:
- **9×9**
- **16×16**

---

## 📌 Project Overview
Sudoku is formulated as:
- **CSP**: Find a complete assignment that satisfies all constraints (rows/cols/subgrids).
- **Optimization (SA)**: Minimize the number of constraint violations (duplicates). A score of **0** means a valid solution. :contentReference[oaicite:0]{index=0}

This project also generates puzzles with varying difficulty (easy/medium/hard) and compares runtime, success, and robustness. :contentReference[oaicite:1]{index=1}

---

## 🎯 Difficulty Levels (Clues Range)
The difficulty is based on **how many cells remain filled** (more clues = easier). :contentReference[oaicite:2]{index=2}

| Size | Easy | Medium | Hard |
|------|------|--------|------|
| 9×9  | 35–40 | 28–35 | 22–27 |
| 16×16 | 100–112 | 78–98 | 62–76 |

:contentReference[oaicite:3]{index=3}

✅ **Symmetry constraint** is applied during puzzle generation (except for Hard) to keep puzzles balanced and realistic. :contentReference[oaicite:4]{index=4}

---

## 🧠 Algorithms Implemented

### 1) CSP Backtracking
- Standard backtracking solver
- Heuristics used:
  - **MRV (Minimum Remaining Values)**
  - **LCV (Least Constraining Value)** :contentReference[oaicite:5]{index=5}

### 2) Simulated Annealing (SA)
- Starts with a complete filled grid and improves it using neighbor swaps.
- Objective = minimize constraint violations.
- Uses temperature cooling and probabilistic acceptance. :contentReference[oaicite:6]{index=6}

---

## ⚙️ SA Parameters (Used in Report)
Parameters differ by size/difficulty (temperature, cooling rate, max iterations). :contentReference[oaicite:7]{index=7}

---

## 🛠️ Technologies Used
- **Python 3**
- **Matplotlib** (plots & dashboard)
- Standard Python libraries

---

## 📂 Project Structure
```text
.
├── CSP&SA_Sudoku.py
├── CSP&SA_report.pdf
├── assets/
│   └── dashboard.png   (optional)
└── README.md
