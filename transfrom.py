import pandas as pd



def transform_data(customers_df, orders_df):
    # Merge on customer_id
    df = pd.merge(customers_df, orders_df, on='customer_id', how='inner')

    # Fill missing emails
    df.loc[df['email'].isna(), 'email'] = (df['name'].str.replace(' ', '', regex=False).str.lower() + '@example.com')
    df['email'] = df['email'].str.replace(' ', '').str.lower()

    # Clean phone numbers
    df['phone'] = df['phone'].fillna('9999999999')
    df['phone'] = df['phone'].str.split('x').str[0]
    df['phone'] = df['phone'].str.replace(r'[^\d]', '', regex=True).str[-10:]

    # Aggregate orders per customer
    df = df.groupby('customer_id')['transaction_id'].count().reset_index()
    df = df.rename(columns={'transaction_id': 'order_count'})
    df = df.sort_values(by='order_count', ascending=False)
    return df
