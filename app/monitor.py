from scipy.stats import ks_2samp
import pandas as pd
import numpy as np

reference_data = pd.read_csv('../Housing.csv')
try:
    current_data = pd.read_csv('logs/history.csv')
except FileNotFoundError:
    print('No Current Data Log Found')
    exit()

num_cols = ['bedrooms', 'area', 'bathrooms', 'stories', 'parking']

print(f"<---Monitoring Report Started--->")
print(f"Historical Training Data Samples: {len(reference_data)}")
print(f"Current Data Samples: {len(current_data)}")
print('-' * 30)

drift_detected = False

for col in num_cols:
    ref_col = reference_data[col]
    curr_col = current_data[col]

    stat, p_value = ks_2samp(ref_col, curr_col)
    if p_value < 0.05:
        drift_detected = True
        print(f'Current and Historical Data for {col.upper()} shows signs of Drift')
        print(f'Historical Data Mean: {reference_data[col].mean()}')
        print(f'Current Data Mean: {current_data[col].mean()}')
    else:
        print(f'{col} shows no signs of drift')

if drift_detected:
    print('Retrain the model on newer data immediately!')


