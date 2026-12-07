# 📊 Student Performance Analysis using NumPy

A Python-based student performance analysis project that uses **NumPy** for numerical computation, data manipulation, statistical analysis, filtering, and performance evaluation, along with **Matplotlib** for data visualization.

The project generates a random dataset of student marks across five subjects and performs detailed student-wise and subject-wise analysis.

## 🚀 Project Overview

This project simulates a student database containing 10 students and their marks in 5 subjects:

- Mathematics
- Physics
- Chemistry
- Computer Science
- English

It calculates student performance metrics, assigns grades, identifies top performers, analyzes subject performance, applies normalization, and visualizes student averages.

## ✨ Features

### 1. Dataset Creation
- Generates random marks using `np.random.randint()`.
- Creates unique student IDs using `np.arange()`.
- Stores subject names in NumPy arrays.

### 2. Student Performance Analysis
- Calculates total marks.
- Calculates average marks.
- Finds highest and lowest marks.
- Assigns grades based on average performance.
- Calculates percentage.

### 3. Array Information
Explores NumPy array properties:
- Dimensions using `np.ndim()`
- Shape using `np.shape()`
- Number of elements using `np.size()`
- Data type using `dtype`
- Memory size using `itemsize`

### 4. Subject-Wise Analysis
- Calculates average marks for each subject.
- Identifies highest and lowest marks.
- Finds the best-performing subject.
- Finds the weakest subject.
- Identifies the most consistent subject using standard deviation.

### 5. Student Filtering
Uses NumPy conditional filtering to identify:
- Students with an average of 60 or above.
- Students scoring 80 or above in Mathematics.
- Students scoring 40 or below in any subject.
- Top 3 students based on their highest individual subject marks.

### 6. Advanced Analysis
- Calculates subject-wise class averages.
- Measures differences between individual marks and subject averages.
- Performs Min-Max Normalization.
- Calculates weighted student scores.
- Identifies the most consistent student using standard deviation of normalized marks.

### 7. Data Visualization
Uses Matplotlib to generate a bar chart representing average marks for each student.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical computation and data analysis |
| Matplotlib | Data visualization |

## 📚 NumPy Concepts Practiced

This project demonstrates practical implementation of:

- Array creation and manipulation
- Array indexing and slicing
- Axis-based operations (`axis=0`, `axis=1`)
- Broadcasting
- Aggregation functions (`sum`, `mean`, `max`, `min`)
- Statistical functions (`std`, `average`)
- Conditional selection (`np.where`)
- Sorting and ranking (`np.argsort`, `np.argmax`, `np.argmin`)
- Matrix operations (`np.dot`)
- Min-Max Normalization

## 📁 Project Structure

```text
Student-Performance-Analysis/
│
├── main.py
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Student-Performance-Analysis.git
```

### 2. Navigate to the Project Directory

```bash
cd Student-Performance-Analysis
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install numpy matplotlib
```

### 4. Run the Project

```bash
python main.py
```

## 📦 Requirements

Create a `requirements.txt` file:

```text
numpy
matplotlib
```

## 📈 Sample Visualization

The project generates a bar chart showing the average marks obtained by each student.

The chart includes:
- Student IDs on the X-axis.
- Average marks on the Y-axis.
- A 0–100 marks scale.
- Grid lines for easier comparison.

## 🎯 Learning Objectives

The main objective of this project is to strengthen practical understanding of NumPy before moving towards Data Science and Machine Learning.

Through this project, I practiced:
- Working with multidimensional arrays.
- Performing mathematical and statistical operations.
- Applying Boolean indexing and filtering.
- Understanding broadcasting and vectorized computation.
- Using normalization techniques.
- Visualizing numerical data.

## 🔮 Future Improvements

- Add Pandas for structured student data management.
- Read student records from CSV files.
- Add Seaborn for advanced statistical visualization.
- Implement student ranking based on total and weighted scores.
- Create interactive visualizations.
- Build a simple dashboard for student performance analysis.

## 👨‍💻 Author

**Shreyash Mete**

B.Tech Information Technology Student

Interested in Python, Data Science, Machine Learning, and AI Engineering.

---

⭐ If you find this project useful, consider giving the repository a star!
