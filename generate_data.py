import pandas as pd
import numpy as np

np.random.seed(42)

df = pd.DataFrame({
    'customer_id': list(range(1, 491)) + [10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
    'name': ['Customer_' + str(i) for i in range(1, 491)] + ['Customer_10', 'Customer_20', 'Customer_30', 'Customer_40', 'Customer_50', 'Customer_60', 'Customer_70', 'Customer_80', 'Customer_90', 'Customer_100'],
    'email': ['user' + str(i) + '@email.com' for i in range(1, 476)] + [None]*25,
    'age': list(np.random.randint(18, 60, 490)) + [150, 200, -5, 999, 0, 180, 250, -10, 999, 120],
    'salary': list(np.random.randint(30000, 100000, 485)) + [None]*15,
    'join_date': ['2023-01-15']*490 + ['not-a-date', '99/99/99', 'January', '2023-13-01', None, 'not-a-date', '99/99/99', 'January', '2023-13-01', None]
})

df.to_csv('sample_data.csv', index=False)
print('sample_data.csv created with', len(df), 'rows')