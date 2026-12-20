# PhishGuard AI

An AI- and Machine Learning-Based Phishing Email Detection and Threat Assessment System.

## Dataset

This project uses the CEAS_08.csv dataset from the Phishing Email Dataset collection by Naser Abdullah Alam.

- Dataset source: https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset
- File used: CEAS_08.csv
- Original file size: Approximately 67.9 MB
- Records: 39,154
- Features: sender, receiver, date, subject, body, label, urls
- Label 0: Legitimate email
- Label 1: Phishing email

## Machine Learning

- Text feature extraction: TF-IDF
- Classification algorithm: Logistic Regression
- Training/testing split: 80/20
- Evaluation: Accuracy, Precision, Recall, F1-score, Confusion Matrix

## Dataset Limitations

The dataset contains missing values in the receiver and subject fields, duplicate email texts, and anomalous timestamps. These issues were examined during preprocessing and dataset analysis.

The model's reported performance reflects evaluation on this dataset and should not be interpreted as guaranteed real-world detection accuracy.