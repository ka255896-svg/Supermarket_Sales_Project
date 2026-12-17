
import pandas as pd
from database import connect_db

# Connect to MySQL
db = connect_db()
cursor = db.cursor()

# Clear the table before the first import
cursor.execute("TRUNCATE TABLE sales")

# Read and import data in batches
file_path = "kaggle_data/train.csv"
batch_size = 5000
total_rows = 0

for chunk in pd.read_csv(file_path, chunksize=batch_size):

    records = [
        (
            row.date,
            int(row.store_nbr),
            row.family,
            float(row.sales),
            int(row.onpromotion)
        )
        for row in chunk.itertuples(index=False)
    ]

    sql = """
        INSERT INTO sales
        (sale_date, store_nbr, family, sales, onpromotion)
        VALUES (%s, %s, %s, %s, %s)
    """

    cursor.executemany(sql, records)
    db.commit()

    total_rows += len(records)
    print("Imported rows:", total_rows)

cursor.close()
db.close()

print("\nAll sales data imported successfully!")
