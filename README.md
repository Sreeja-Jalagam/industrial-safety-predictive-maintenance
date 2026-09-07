# Industrial Safety & Predictive Maintenance

## Machine Failure Risk Prediction System

A machine learning-based predictive maintenance system that predicts machine failure probability, classifies operational risk, and provides maintenance recommendations using the AI4I 2020 Predictive Maintenance Dataset.

## Overview

Industrial machines can experience failures due to factors such as excessive torque, high rotational speed, temperature variations, and tool wear.

This project develops a machine learning system that analyzes machine operating parameters and predicts the probability of machine failure.

The system provides:

* Failure probability
* Failure prediction
* Risk classification
* Maintenance recommendations

A Streamlit web application provides an interactive interface for using the trained model.

## Problem Statement

Unexpected machine failures can lead to:

* Production downtime
* Increased maintenance costs
* Equipment damage
* Safety risks

The objective of this project is to analyze machine operating conditions and identify potential failure risks before they result in unexpected machine downtime.

## Dataset

This project uses the **AI4I 2020 Predictive Maintenance Dataset**.

The dataset contains:

* 10,000 machine records
* 14 columns

### Important Features

* Type
* Air Temperature [K]
* Process Temperature [K]
* Rotational Speed [rpm]
* Torque [Nm]
* Tool Wear [min]

### Target Variable

**Machine Failure**

* `0` → No Failure
* `1` → Failure

The dataset also contains failure-mode indicators such as TWF, HDF, PWF, OSF, and RNF.

## Machine Learning Workflow

AI4I 2020 Dataset
        ↓
Data Exploration
        ↓
Data Preprocessing
        ↓
Feature Selection
        ↓
Train-Test Split
        ↓
┌───────────────────────┐
│                       │
↓                       ↓
Logistic Regression   Random Forest
   Baseline              Model
│                       │
└───────────┬───────────┘
            ↓
     Model Evaluation
            ↓
     Model Comparison
            ↓
   Final Model Selection
            ↓
      Random Forest
            ↓
  Permutation Importance
            ↓
    Threshold Analysis
            ↓
 Failure Threshold = 0.45
            ↓
    Risk Classification
      ↙      ↓       ↘
   Low     Medium    High
            ↓
Maintenance Recommendations
            ↓
  Save Trained Model (.pkl)
            ↓
   Streamlit Application
            ↓
    User Input Parameters
            ↓
   Failure Probability
            ↓
      Risk Prediction
            ↓
Maintenance Recommendation

## Data Preprocessing

The following steps were performed:

1. Loaded the dataset using Pandas
2. Examined dataset structure and data types
3. Analyzed the target variable
4. Analyzed machine-type distribution
5. Studied relationships between features and machine failure
6. Selected relevant input features
7. Separated features and target variable
8. Applied One-Hot Encoding to the categorical `Type` feature
9. Split the dataset into training and testing sets

### Model Input Features

The model uses six input features:

* Type
* Air Temperature [K]
* Process Temperature [K]
* Rotational Speed [rpm]
* Torque [Nm]
* Tool Wear [min]

## One-Hot Encoding

The `Type` feature is categorical and contains three machine types:

* H
* L
* M

One-Hot Encoding is applied to convert the categorical feature into numerical representation suitable for the machine learning model.

The encoder is integrated into the Scikit-learn pipeline using `ColumnTransformer`.

## Train-Test Split

The dataset was divided into:

* Training samples: **8,000**
* Testing samples: **2,000**

A stratified split was used to preserve the class distribution between the training and testing datasets.

## Model Comparison

Two classification models were evaluated using the same train-test split and preprocessing pipeline.

| Metric    | Logistic Regression | Random Forest |
| --------- | ------------------: | ------------: |
| Precision |              14.36% |    **71.00%** |
| Recall    |          **82.35%** |        66.00% |
| F1-score  |              24.45% |    **69.00%** |
| Accuracy  |              82.70% |    **97.95%** |

### Model Selection

Logistic Regression achieved higher recall (82.35%), meaning it detected more of the actual machine failures. However, its very low precision (14.36%) indicates that it generated a large number of false alarms.

Random Forest achieved substantially higher precision (71.00%) and F1-score (69.00%), while also achieving higher overall accuracy (97.95%). Although its recall (66.00%) was lower than Logistic Regression, it provided a better balance between detecting failures and limiting false alarms.

Therefore, **Random Forest was selected as the final model for deployment**.

## Model Performance

The model achieved:

**Accuracy: 97.95%**

### Confusion Matrix

```text
[[1914   18]
 [  23   45]]
```

### Classification Report

| Class          | Precision | Recall | F1-Score |
| -------------- | --------: | -----: | -------: |
| 0 - No Failure |      0.99 |   0.99 |     0.99 |
| 1 - Failure    |      0.71 |   0.66 |     0.69 |

Because the dataset is imbalanced, accuracy was not treated as the only evaluation metric. Precision, recall, F1-score, and the confusion matrix were also considered.

## Permutation Feature Importance

Permutation Importance was used to analyze which input features had the greatest influence on model performance.

| Feature                 | Importance |
| ----------------------- | ---------: |
| Torque [Nm]             |   0.413591 |
| Rotational Speed [rpm]  |   0.404134 |
| Air Temperature [K]     |   0.225043 |
| Tool Wear [min]         |   0.138969 |
| Process Temperature [K] |   0.071890 |
| Type                    |   0.020821 |

According to the analysis, **Torque** and **Rotational Speed** were the most influential features.

## Classification Threshold

The Random Forest model produces a failure probability.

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

A threshold of **0.45** was selected to provide a higher recall than the default 0.50 threshold while maintaining reasonable precision.

The application therefore uses:

```text
Probability >= 0.45
        |
Failure Predicted

Probability < 0.45
        |
No Failure Predicted
```

## Risk Classification

The application uses three risk levels:

| Failure Probability | Risk Level  |
| ------------------: | ----------- |
|              < 0.30 | Low Risk    |
|       0.30 – < 0.60 | Medium Risk |
|             >= 0.60 | High Risk   |

The **failure prediction threshold (0.45)** and **risk thresholds** are intentionally different.

This allows the application to distinguish between the binary failure prediction and the broader operational risk level.

## Streamlit Application

The project includes an interactive Streamlit web application.

### User Inputs

Users can enter:

* Machine Type
* Air Temperature [K]
* Process Temperature [K]
* Rotational Speed [rpm]
* Torque [Nm]
* Tool Wear [min]

### Application Outputs

The application displays:

* Failure Probability
* Failure Prediction
* Risk Level
* Maintenance Recommendations
## Application Screenshots

### Machine Parameters

![Machine Parameters](assets/app_input.png)

### Prediction Results

![Prediction Results](assets/app_prediction.png)

## Maintenance Recommendations

The system provides maintenance recommendations based on predicted risk and machine operating conditions.

Examples include:

* Continue normal monitoring
* Schedule a maintenance inspection
* Check for excessive mechanical load or abnormal torque
* Inspect rotational-speed conditions
* Inspect tool wear and consider tool replacement

These recommendations are intended to support maintenance decisions and should not replace professional industrial inspection or safety procedures.

## Saved Model

The trained preprocessing and machine learning pipeline is saved as:

```text
industrial_safety_model.pkl
```

The saved model allows the Streamlit application to generate predictions without retraining the model every time the application starts.

## Project Structure

```text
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
```

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Joblib
* Streamlit
* Jupyter Notebook
* Visual Studio Code

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Sreeja-Jalagam/industrial-safety-predictive-maintenance.git
```

### 2. Navigate to the project directory

```bash
cd industrial-safety-predictive-maintenance
```

### 3. Create and activate the virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Streamlit application

```bash
python -m streamlit run app.py
```

### 6. Open the application

Streamlit will display the local application URL in the terminal.

## Limitations

This project is a predictive-maintenance prototype and is not a certified industrial safety system.

The model was trained using the AI4I 2020 dataset, so its performance may differ when applied to real industrial equipment.

The dataset is imbalanced, with substantially fewer failure cases than normal operating cases.

The predicted probability should not be interpreted as a guaranteed real-world failure probability without probability calibration and external validation.

The Logistic Regression vs. Random Forest comparison used a single train-test split rather than cross-validation, so the exact size of the performance gap between the two models should be treated as indicative rather than statistically confirmed.

### Real-World Deployment Would Require

* Real industrial sensor data
* External model validation
* Continuous monitoring
* Model performance monitoring
* Safety engineering
* Domain-expert supervision

## Future Improvements

Possible future improvements include:

* Real-time IoT sensor integration
* Continuous machine monitoring
* Historical failure trend analysis
* Automated maintenance scheduling
* Real industrial data integration
* Advanced anomaly detection
* Real-time dashboard monitoring
* Cloud deployment
* Probability calibration
* Automated high-risk alerts
* Integration with industrial maintenance systems

## Conclusion

This project demonstrates how machine learning can be applied to predictive maintenance.

A Random Forest Classifier analyzes machine operating parameters and produces a failure probability. The system then converts this probability into a failure prediction, risk level, and maintenance recommendations.

The model achieved **97.95% accuracy** on the test dataset, while the failure class achieved an **F1-score of 0.69**.

Permutation Importance identified **Torque** and **Rotational Speed** as the most influential features.

The final system combines machine learning, model interpretation, threshold analysis, risk classification, and a Streamlit interface into an end-to-end predictive maintenance system.
