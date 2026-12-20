import pandas as pd

def extract_customers():
    df = pd.read_csv('data/customers.csv')
    counta = len(df)
    return df

def extract_products():
    df = pd.read_csv('data/product.csv')
    counta = len(df)
    return df

def extract_orders():
    df = pd.read_csv('data/orders.csv')
    counta = len(df)
    return df

if __name__ == '__main__':
    r = extract_customers()
    print('Customer records: \n',r)

    e = extract_products()
    print('product records: \n',e)

    d = extract_orders()
    print('order records: \n',d)
    

