from extract import extract_from_csv
from transform import transform

def run_etl():#called function

    df_raw = extract_from_csv('DATA/orders.csv')
    print("Data Extracted")
    print("df_raw")

    df_clean = transform(df_raw)
    print(" Data Transformed")
    print(df_clean)

if __name=="main__":
    run_etl()
    