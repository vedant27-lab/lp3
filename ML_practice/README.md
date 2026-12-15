# Jupyter ML practicals
Install with `pip install -r requirements.txt` and launch `jupyter notebook`. Open a notebook and run cells in order.

# Machine Learning practicals
Install Python 3 and run `pip install -r requirements.txt`.
Download the CSV files from the links below and extract them into this folder. Run each script using `python filename.py`.

1. uber.csv — https://www.kaggle.com/datasets/yasserh/uber-fares-dataset
2. emails.csv — https://www.kaggle.com/datasets/balaka18/email-spam-classification-dataset-csv
3. Churn_Modelling.csv — https://www.kaggle.com/barelydedicated/bank-customer-churn-modeling
4. Gradient descent — no dataset required; expected x=-3, y=0.
5. diabetes.csv — https://www.kaggle.com/datasets/abdallamahgoub/diabetes
6. sales_data_sample.csv — https://www.kaggle.com/datasets/kyanyoga/sample-sales-data

The scripts assume the commonly distributed column names for these datasets. Rename downloaded files if needed. Dataset files are not bundled. Model scores depend on the actual data. Churn uses scikit-learn MLPClassifier, a feed-forward neural network; improvement is a candidate architecture, not a guaranteed accuracy gain. The churn label does not independently establish a six-month prediction horizon. Sales clustering uses transaction-level numerical features and a visually selected elbow. Uber uses distance and time features and reports test metrics, including unfiltered fare outliers.
