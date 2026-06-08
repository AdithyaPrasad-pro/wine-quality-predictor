# Wine Quality Predictor

## About

I built this project to learn more about regression problems in Machine Learning.

The goal of the project is to predict the quality of a wine based on its chemical properties such as acidity, sugar content, alcohol level, pH, and other factors.

Instead of stopping at one model, I experimented with two different regression algorithms and compared their performance on the same dataset. This helped me understand how different Machine Learning models approach the same prediction problem.

---

## Technologies Used

* Python
* Pandas
* Scikit-learn
* Linear Regression
* Random Forest Regressor

---

## Dataset Features

The dataset contains several properties of wine, including:

* Fixed Acidity
* Volatile Acidity
* Citric Acid
* Residual Sugar
* Chlorides
* Free Sulfur Dioxide
* Total Sulfur Dioxide
* Density
* pH
* Sulphates
* Alcohol

Target:

* Quality

The model predicts a wine quality score based on these features.

---

## Project Workflow

```text
Wine Dataset
      ↓
Load CSV File
      ↓
Create X and y
      ↓
Train-Test Split
      ↓
Train Regression Model
      ↓
Evaluate with R² Score
      ↓
Predict Wine Quality
```

---

## Model Comparison

One of the main objectives of this project was to compare two regression algorithms.

### Linear Regression

R² Score:

```text
0.32
```

Linear Regression tries to find a straight-line relationship between the input features and the target value.

---

### Random Forest Regressor

R² Score:

```text
0.46
```

Random Forest Regressor uses multiple decision trees and combines their predictions to produce a final result.

---

### Observation

The Random Forest Regressor performed better than Linear Regression on this dataset.

This comparison helped me understand that not all datasets follow simple linear relationships and that more advanced models can sometimes capture patterns that simpler models miss.

---

## Features

* Loads data from a CSV file
* Trains a Machine Learning model
* Evaluates model performance using R² Score
* Compares Linear Regression and Random Forest Regressor
* Allows interactive prediction through user input

---

## What I Learned

Through this project I learned:

* The difference between regression and classification problems
* How to use R² Score for evaluating regression models
* How Linear Regression works
* How Random Forest Regressor works
* Why model comparison is important
* How to build interactive Machine Learning applications

---

## How to Run

Install the required libraries:

```bash
pip install pandas scikit-learn
```

Run the program:

```bash
python main.py
```

Enter the wine properties when prompted and the model will predict the wine quality score.

---

## Future Improvements

* Experiment with additional regression algorithms
* Perform feature engineering
* Visualize feature importance
* Build a web application version
* Test larger wine quality datasets

---

## Author

Adithya Prasad
