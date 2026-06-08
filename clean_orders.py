import pandas as pd

def clean_orders():
    # Read the raw orders data
    orders_df = pd.read_csv('data/raw_orders.csv')
    
    order_df = orders_df[ orders_df['amount'] > 0 ]
    
    # Save the cleaned data to a new CSV file
    order_df.to_csv('data/processed/cleaned_orders.csv', index=False)