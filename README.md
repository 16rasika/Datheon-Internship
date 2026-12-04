Task-3 📊 Customer Churn Analysis and Prediction
This project was completed as part of my Machine Learning Internship .

The objective of the project was to analyze telecom customer data and predict whether a customer is likely to churn, so that businesses can identify at-risk customers and take early retention actions.

🎯 Tasks Assigned:

1. Data Preparation
Load the dataset
Handle missing values
Encode categorical variables
Prepare the data for machine learning
2. Train-Test Split
Divide the dataset into 80% training data and 20% testing data
Maintain a representative churn distribution
3. Feature Selection
Identify relevant features affecting churn
Analyze features such as tenure, contract type, monthly charges, and total charges
4. Model Selection
Select suitable binary classification models
Consider models such as Logistic Regression, Random Forest, Decision Tree, or Gradient Boosting
5. Model Training
Train the selected models using the training dataset
Use customer attributes as input and Churn as the target variable
6. Model Evaluation
Evaluate models using:

Accuracy
Precision
Recall
F1-score
ROC-AUC
✅ Work Completed for the Internship Task
To complete the assigned project, I:

Loaded and explored the Telco Customer Churn dataset
Converted TotalCharges into numeric format
Handled missing values
Removed the unnecessary customerID column
Converted Churn into numerical form
Identified numerical and categorical features
Used OneHotEncoder for categorical variables
Used StandardScaler for numerical variables
Split the data using an 80:20 ratio with stratification
Trained Logistic Regression, Random Forest, and XGBoost
Evaluated all models using the required performance metrics
Compared the models and selected Logistic Regression as the final model.

🧠 Model Performance
Model	                        Accuracy   Precision	Recall	F1 Score	ROC-AUC
Logistic Regression	          0.738	     0.504	    0.783  	0.614   	0.841
Random Forest               	0.784	     0.623	    0.473	  0.538   	0.819
XGBoost	                      0.752	      0.526	    0.668	  0.589    	0.819


🏆 Final Model Selection
Logistic Regression was selected as the final model.

Although Random Forest achieved the highest accuracy, Logistic Regression achieved the highest Recall, F1-score, and ROC-AUC.

For churn prediction, Recall is especially important because the goal is to identify as many actual churn customers as possible.

🛠️ Technologies Used
Python
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
XGBoost
Joblib
Streamlit

🛠️ SMOTE Application 
I have added 2 colab file. In task-3 one can see how imbalanced data work.In task.3-smote I applied smote technique to understand how smote work. Why it is important to understand balanceddata and unbalanced dataset.

📌 Conclusion
The internship task helped me understand the complete machine learning workflow, including data preparation, preprocessing, model training, model comparison, and evaluation.
