# utils/init_duckdb.py
import duckdb, os
os.makedirs('data', exist_ok=True)
con = duckdb.connect('data/warehouse.duckdb')
try:
    con.execute("CREATE TABLE IF NOT EXISTS customer_360 AS SELECT * FROM read_parquet('data/customer360.parquet')")
    print('Loaded customer_360 into data/warehouse.duckdb (if parquet exists).')
except Exception as e:
    print('Could not load parquet - make sure data/customer360.parquet exists or run jobs/curate_pandas.py first.', e)
