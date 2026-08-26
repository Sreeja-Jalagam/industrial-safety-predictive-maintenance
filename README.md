### Industrial Safety & Predictive Maintenance

## Machine Failure Risk Prediction System

## Overview
Industrial machines can experience failures due to factors such as excessive torque, high rotational speed, temperature variations, and tool wear.
This project develops a Machine Learning-based predictive maintenance system that analyzes machine operating parameters and predicts the probability of machine failure.

# The system provides:

> Failure probability
> Failure prediction
> Risk classification
> Maintenance recommendations

A Streamlit web application is used to provide an interactive interface for the trained model.

## Problem Statement

Unexpected machine failures can lead to:
> Production downtime
> Increased maintenance costs
> Equipment damage
> Safety risks

The objective of this project is to develop a Machine Learning system that analyzes machine operating conditions and predicts the likelihood of machine failure, allowing potential risks to be identified earlier.

## Dataset

The project uses the AI4I 2020 Predictive Maintenance Dataset.
# The dataset contains:
10,000 machine records
14 columns

# Important features include:
Type
Air Temperature [K]
Process Temperature [K]
Rotational Speed [rpm]
Torque [Nm]
Tool Wear [min]

# Target variable:
Machine Failure
0 → No Failure
1 → Failure
The dataset also contains failure-mode indicators such as TWF, HDF, PWF, OSF, and RNF.

## Machine Learning WorkFlow

Dataset
   |
Data Analysis
   |
Data Preprocessing
   |
One-Hot Encoding
   |
Train-Test Split
   |
Random Forest Classifier
   |
Model Evaluation
   |
Permutation Importance
   |
Threshold Analysis
   |
Risk Classification
   |
Maintenance Recommendations
   |
Streamlit Application

## Data Preprocessing

The following preprocessing steps were performed:

1. Dataset loading using Pandas
2. Dataset structure and data-type analysis
3. Missing-value checking
4. Target-variable analysis
5. Machine-type distribution analysis
6. Feature and failure relationship analysis
7. Feature-target separation
8. One-Hot Encoding of the categorical Type feature
9. Train-test splitting

# The model uses six input features:
>Type
>Air Temperature [K]
>Process Temperature [K]
>Rotational Speed [rpm]
>Torque [Nm]
>Tool Wear [min]

## One-Hot Encoding
The Type feature contains three categories:
 H
 L
 M
These were converted using One-Hot Encoding into:
> Type_H
> Type_L
> Type_M
This allows the categorical machine type to be processed by the machine learning model without assuming any numerical ordering between the categories.

## Train-Test Split
The dataset was divided into:
> Training samples: 8,000
> Testing samples: 2,000
The training set was used to train the Random Forest model, while the testing set was used to evaluate performance on unseen data.

## Model
A Random Forest Classifier was used for machine failure prediction.
# Random Forest was selected because it:
> Handles nonlinear relationships
> Works well with tabular data
> Can capture feature interactions
> Provides feature importance
> Does not require extensive feature scaling
The preprocessing steps and Random Forest model were combined into a Scikit-learn Pipeline.

## Model Performance
The model achieved:
  Accuracy: 97.95%
  # Confusion Matrix
  [[1914   18]
   [  23   45]]
  # Classification Report
  | Class          | Precision | Recall | F1-Score |
  | -------------- | --------- | ------ | -------- |
  | 0 - No Failure | 0.99      | 0.99   | 0.99     |
  | 1 - Failure    | 0.71      | 0.66   | 0.69     |
  Since the dataset is imbalanced, accuracy was not considered the only evaluation metric. Precision, recall, F1-score, and the confusion matrix were also analyzed.

## Permutation Feature Importance
Permutation Importance was used to determine which features had the greatest influence on model performance.
| Feature                 | Importance |
| ----------------------- | ---------: |
| Torque [Nm]             |   0.413591 |
| Rotational Speed [rpm]  |   0.404134 |
| Air Temperature [K]     |   0.225043 |
| Tool Wear [min]         |   0.138969 |
| Process Temperature [K] |   0.071890 |
| Type                    |   0.020821 |
According to the analysis, Torque and Rotational Speed were the most influential features.

## Classification Threshold
Different probability thresholds were evaluated using precision, recall, and F1-score.
| Threshold | Precision | Recall | F1-Score |
| --------: | --------: | -----: | -------: |
|      0.20 |      0.39 |   0.88 |     0.54 |
|      0.25 |      0.45 |   0.85 |     0.59 |
|      0.30 |      0.51 |   0.84 |     0.64 |
|      0.35 |      0.54 |   0.79 |     0.64 |
|      0.40 |      0.61 |   0.75 |     0.67 |
|      0.45 |      0.66 |   0.72 |     0.69 |
|      0.50 |      0.71 |   0.66 |     0.69 |
A threshold of 0.45 was selected based on the observed precision-recall trade-off.
Therefore:
Probability >= 0.45
        |
Failure Predicted
Probability < 0.45
        |
No Failure Predicted

## Risk Classification
The application uses three risk levels.
> Low Risk    : Probability < 0.30
> Medium Risk : 0.30 <= Probability < 0.60
> High Risk   : Probability >= 0.60
The failure prediction threshold and risk thresholds are intentionally different.

## Streamlit Application
The project includes an interactive Streamlit web application.
# Users can enter:
> Machine Type
> Air Temperature [K]
> Process Temperature [K]
> Rotational Speed [rpm]
> Torque [Nm]
> Tool Wear [min]
# The application displays:
> Failure Probability
> Failure Prediction
> Risk Level
> Maintenance Recommendations

## Maintenance Recommendations
The system provides recommendations based on machine conditions and predicted risk.
Examples include:
> Continue normal monitoring.
> Schedule a maintenance inspection.
> Check for excessive mechanical load or abnormal torque.
> Inspect rotational-speed conditions.
> Inspect tool wear and consider tool replacement.
These recommendations are intended to support maintenance decisions and should not replace professional industrial inspection or safety procedures.

## Saved Model
The trained preprocessing and machine learning pipeline is saved as:
  >  industrial_safety_model.pkl
The saved model allows the Streamlit application to generate predictions without retraining the model each time.

## Project Structure
industrial-safety-predictive-maintenance/
│
├── data/
│   └── ai4i2020.csv
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── app.py
├── industrial_safety_model.pkl
├── README.md
└── requirements.txt

## Technologies Used
> Python
> Pandas
> NumPy
> Scikit-learn
> Joblib
> Matplotlib
> Streamlit
> Jupyter Notebook
> Visual Studio Code

## Installation
1. Clone or open the project
2. Activate the virtual environment
     .\venv\Scripts\Activate.ps1
3. Install dependencies
     pip install -r requirements.txt
4. Run the application
     python -m streamlit run app.py
5. Open the application
Open the following address in your browser:
  > Open the local URL displayed in the terminal after starting the Streamlit application.

## Limitations
This project is a predictive-maintenance prototype and is not a certified industrial safety system.
The model was trained using the AI4I 2020 dataset, so its performance may differ when applied to real industrial equipment.
The dataset is imbalanced, with substantially fewer failure cases than normal operating cases.
The predicted probability should not be interpreted as a guaranteed real-world failure probability without probability calibration and external validation.
# Real-world deployment would require:
> Real industrial sensor data
> External model validation
> Continuous monitoring
> Model performance monitoring
> Safety engineering
> Domain-expert supervision

## Future Improvements
Possible future improvements include:
> Real-time IoT sensor integration
> Continuous machine monitoring
> Historical failure trend analysis
> Automated maintenance scheduling
> Real industrial data integration
> Advanced anomaly detection
> Real-time dashboard monitoring
> Cloud deployment
> Probability calibration
> Automated high-risk alerts
> Integration with industrial maintenance systems

## Conclusion
This project demonstrates how Machine Learning can be applied to predictive maintenance.
A Random Forest Classifier analyzes machine operating parameters and produces a failure probability. The system then converts this probability into a failure prediction, risk level, and maintenance recommendations.
The model achieved 97.95% accuracy on the test dataset, while the failure class achieved an F1-score of 0.69.
Permutation Importance identified Torque and Rotational Speed as the most influential features.
The final system combines Machine Learning, model interpretation, threshold analysis, risk classification, and a Streamlit interface into an end-to-end predictive maintenance System.




