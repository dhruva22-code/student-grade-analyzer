# 📊 Student Grade Analyzer

A Python tool that analyzes student scores from a CSV file and generates a full **performance dashboard** with statistics, grade distribution, and visualizations.

---

## 🖼️ Sample Output

![Grade Report Dashboard](grade_report.png)

---

## ✨ Features

- 📥 Load student data from any CSV file
- 🏅 Automatic letter grade assignment (A+ to F)
- 📈 4-panel dashboard: individual scores, grade pie chart, frequency histogram, class stats
- 🧮 Summary statistics: mean, median, std deviation, pass rate, top student
- 🖨️ Formatted console report with medal rankings
- 💾 Saves dashboard as high-resolution PNG

---

## 🛠️ Tech Stack

- **Python 3.8+**
- **Pandas** — data loading & statistics
- **Matplotlib** — charts & visualizations
- **NumPy** — numerical operations

---

## 🚀 Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/dhruva22-code/student-grade-analyzer.git
cd student-grade-analyzer
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Prepare your CSV

Your CSV must have at minimum a `name` and `score` column. An optional `subject` column is supported.

```csv
name,score,subject
Aarav Sharma,92,Mathematics
Priya Patel,78,Mathematics
...
```

### 4. Run the analyzer

```bash
python grade_analyzer.py students.csv grade_report.png
```

---

## 📂 Project Structure

```
student-grade-analyzer/
├── grade_analyzer.py   # Main script
├── students.csv        # Sample dataset (15 students)
├── grade_report.png    # Sample output dashboard
├── requirements.txt    # Dependencies
└── README.md
```

---

## 📊 Grade Scale

| Grade | Score Range |
|-------|-------------|
| A+    | 95 – 100    |
| A     | 90 – 94     |
| B+    | 80 – 89     |
| B     | 70 – 79     |
| C     | 60 – 69     |
| D     | 50 – 59     |
| F     | 0  – 49     |

---

## 👤 Author

**Dhruva Raj Singh**  
Engineering Student | IILM University  
[LinkedIn](https://www.linkedin.com/in/dhruva-raj-singh-b20992360) • [GitHub](https://github.com/dhruva22-code)
