# Student Performance Indicator

## Project Overview
This machine learning project predicts student academic performance using Multiple Linear Regression based on academic and lifestyle factors.

## Project Objectives
- Analyze student performance data.
- Identify factors associated with academic performance.
- Train and evaluate a machine learning model.
- Predict performance using custom user inputs.

## Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook

## Dataset Information
- Original records: 10,000
- Duplicate records removed: 127
- Cleaned records: 9,873
- Missing values: None
- - Dataset Source: Kaggle
- Dataset Author: Nikhil Narayan
- [Download Dataset](https://www.kaggle.com/datasets/nikhil7280/student-performance-multiple-linear-regression)

## Input Features
- Hours Studied
- Previous Scores
- Extracurricular Activities
- Sleep Hours
- Sample Question Papers Practiced

## Machine Learning Algorithm
Multiple Linear Regression

## Project Workflow
1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis
4. Data Visualization
5. Categorical Data Encoding
6. Train-Test Split
7. Model Training
8. Model Evaluation
9. Residual Analysis
10. Feature Coefficient Analysis
11. Model Saving
12. User Input Prediction

## Model Performance

| Evaluation Metric | Result |
|-------------------|--------|
| R2 Score | 0.9884 |
| MAE | 1.65 |
| MSE | 4.31 |
| RMSE | 2.08 |

The model explains approximately 98.84% of the variance in student performance on the test dataset.

## Project Features
- Correlation Heatmap
- Actual vs Predicted Performance
- Residual Analysis
- Regression Coefficient Visualization
- Interactive Performance Prediction
- Input Validation and Error Handling
- Saved Machine Learning Model

## Example Prediction

Input:
- Study Hours: 7
- Previous Score: 85
- Extracurricular Activities: Yes
- Sleep Hours: 8
- Sample Papers Practiced: 5

Predicted Performance Index: 77.84

## How to Run
1. Download or clone this repository.
2. Install the required Python libraries.
3. Obtain the original Student_Performance.csv dataset.
4. Place the dataset in the notebook folder.
5. Open the Jupyter Notebook.
6. Run the cells sequentially.
7. Enter student details to generate predictions.

## Future Improvements
- Compare multiple machine learning algorithms.
  
- Validate the model using real-world student data.
  

## Conclusion
The Multiple Linear Regression model demonstrated strong predictive performance on the test dataset. Further real-world validation is required before practical deployment.
## Live Application

[Launch Student Performance Prediction App](https://student-performance-indicator-subodh.streamlit.app)

## Dashboard Screenshot

![Streamlit Dashboard](dashboard.png)
## Author
Subodh-45
