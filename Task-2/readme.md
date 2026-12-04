Real Estate Housing Price Prediction
A comprehensive machine learning project focused on predicting the median house value of neighborhoods in California. This project demonstrates a complete data science pipeline, from data cleaning and feature engineering to regression modeling, residual analysis, and advanced optimization.

Problem Statement
The goal is to predict the median_house_value (target variable) for various districts in California using demographic and geographical features such as median income, house age, total rooms, and proximity to the ocean.

Dataset
The project uses the California Housing Dataset, which contains 20,640 observations and 10 features:

Numerical Features: longitude, latitude, housing_median_age, total_rooms, total_bedrooms, population, households, median_income.
Categorical Feature: ocean_proximity (e.g., NEAR BAY, INLAND, <1H OCEAN).
Target Variable: median_house_value.
Methodology & Pipeline
1. Data Preprocessing
Missing Value Imputation: Handled 207 missing values in the total_bedrooms column using median imputation to prevent outlier skew.
Correlation Analysis: Generated a correlation heatmap to identify multicollinearity (e.g., high correlation between total_rooms, population, and households) and strong predictors (median_income has a 0.69 correlation with the target).
2. Feature Engineering
To capture hidden non-linear relationships and mitigate multicollinearity, three interaction ratio features were created:

rooms_per_household
bedrooms_per_room
population_per_household
3. Data Transformation
Encoding: Applied One-Hot Encoding to the ocean_proximity categorical variable.
Scaling: Used StandardScaler to normalize numerical features, which is critical for the convergence and penalty calculations of Ridge and Lasso regression.
4. Modeling
Three regression models were trained and compared using a 80/20 train-test split:

Ordinary Least Squares (OLS): Baseline linear regression.
Ridge Regression (L2): Regularized model to handle multicollinearity.
Lasso Regression (L1): Regularized model with built-in feature selection. Hyperparameter tuning (alpha) for Ridge and Lasso was performed using GridSearchCV.
5. Advanced Optimization (Crucial Step)
During residual analysis, a major data artifact was discovered: the dataset artificially caps house prices at $500,001. This created a "brick wall" effect and severe right-skew in the target variable.

Fix: Dropped the capped rows and applied a Log-Transformation (log1p) to the target variable. This normalized the distribution and allowed the linear models to capture the underlying patterns much more effectively.
Results & Evaluation
Models were evaluated using RMSE (Root Mean Squared Error), MAE (Mean Absolute Error), and R² Score.

Baseline Models (Original Scale)
Model	RMSE ($)	MAE ($)	R² Score
OLS	72,668	50,888	0.597
Ridge	72,677	50,897	0.597
Lasso	72,668	50,889	0.597
Optimized Model (Log-Transformed Target)
By applying the log-transformation, the model's ability to explain variance improved significantly:

Optimized R² Score: 0.658 (Up from 0.597)
Optimized RMSE: 0.316 (Log scale)
Note: The baseline models performed identically because GridSearchCV selected a low regularization strength (alpha=1.0), indicating that our feature engineering successfully mitigated multicollinearity.

Visualizations
The notebook includes the following diagnostic plots:

Correlation Heatmap: Visualizing feature relationships.
Predicted vs. Actual Values: Highlighting the model's calibration and the $500k data cap artifact.
Residual Distribution: Showing the error spread (improved from a skewed distribution to a near-normal bell curve after log-transformation).