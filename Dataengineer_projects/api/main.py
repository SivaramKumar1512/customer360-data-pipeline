# api/main.py
from fastapi import FastAPI, HTTPException
import duckdb

app = FastAPI()
con = duckdb.connect('data/warehouse.duckdb')

@app.get("/customer/{customer_id}")
def get_customer(customer_id: int):
    df = con.execute("SELECT * FROM customer_360 WHERE customer_id = ?", [customer_id]).fetchdf()
    if df.empty:
        raise HTTPException(status_code=404, detail="Not found")
    return df.to_dict(orient='records')[0]
