# Academic Machine Learning Lab (AML Lab)

Welcome to the AML Lab directory! This repository contains implementations of foundational Machine Learning algorithms in Python, typically taught in university lab courses.

##  Directory Structure & Algorithms

Currently, this folder houses the following algorithms:

### 1. Find-S Algorithm (`find_s.py`)
- **Description:** A concept-learning algorithm that finds the *most specific hypothesis* that fits all positive examples. It ignores negative examples.
- **Dataset used:** `enjoysport.csv`
- **Location:** The root `AML LAB` folder.
- **Execution:** 
  ```bash
  python find_s.py
  ```

### 2. Candidate Elimination Algorithm (`candidate_elimination.py`)
- **Description:** A concept-learning algorithm that uses both positive and negative examples. It maintains a set of all consistent hypotheses by tracking both a *Specific boundary (S)* and a *General boundary (G)*.
- **Dataset used:** `PlayTennis.csv`
- **Location:** The root `AML LAB` folder.
- **Execution:** 
  ```bash
  python candidate_elimination.py
  ```

### 3. ID3 Decision Tree (`lab3/id3.py`)
- **Description:** The Iterative Dichotomiser 3 algorithm uses **Entropy** and **Information Gain** to construct a decision tree. It iteratively splits the dataset based on the feature that provides the highest information gain.
- **Dataset used:** `PlayTennis.csv` (Accessed automatically from the parent directory).
- **Requirements:** Requires the `pandas` library. (`pip install pandas`)
- **Location:** Inside the `lab3` folder.
- **Execution:** 
  ```bash
  cd lab3
  python id3.py
  ```

##  General Requirements

Most of the scripts utilize Python's standard libraries (like the `csv` and `math` modules). For the more complex ones like ID3, `pandas` is leveraged for efficient dataset manipulation.
- **Python 3.x**
- **Pandas** (For ID3 and data manipulation)

##  How to Run

1. Open your terminal or command prompt.
2. Navigate to your `AML LAB` folder:
   ```bash
   cd "C:\Users\Admin\OneDrive\Desktop\AML LAB"
   ```
3. Run the chosen python script using `python <filename.py>`!
