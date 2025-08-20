from extract import extract_csv, extract_api
from transform import transform_sales
from load import load_to_postgres

def main():
    # CSV Extract
    csv_df = extract_csv("C:\DataEngineer\Projects\etl_project\data\sales.csv")

    # API Extract (sample public API)
    api_df = extract_api("https://jsonplaceholder.typicode.com/posts")

    # Transform CSV
    transformed_df = transform_sales(csv_df)

    # Load into DB
    load_to_postgres(transformed_df, "sales")

if __name__ == "__main__":
    main()
