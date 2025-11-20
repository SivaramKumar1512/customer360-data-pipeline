📌 README.md — Customer360 Data Pipeline (Free Stack)
# 🧩 Customer360 Data Pipeline (Free Stack)

An end-to-end **Data Engineering** project built using a completely **free local stack**:

- **Postgres** → source OLTP system  
- **MinIO (S3 compatible)** → Data Lake (Raw & Processed Zones)  
- **Pandas / PySpark** → ETL transformations  
- **DuckDB** → Analytics Warehouse  
- **FastAPI** → Data Access Layer (REST API)

This project is designed for **Data Engineer portfolio**, **interview preparation**, and **hands-on practice**.

---

# 🚀 Architecture



Postgres → MinIO (Raw Zone) → Pandas/PySpark Cleaning
→ MinIO (Processed Zone) → DuckDB Warehouse → FastAPI API Layer


---

# 📁 Project Structure



.
├── docker-compose.yml
├── requirements.txt
├── scripts/
│ ├── init_postgres.py
│ └── create_minio_bucket.py
├── ingest/
│ └── pg_to_minio.py
├── jobs/
│ ├── curate_pandas.py
│ └── clean_and_curate.py (pyspark version)
├── api/
│ └── main.py
├── utils/
│ └── init_duckdb.py
└── data/ (generated)


---

# 🏗️ 1. Start Infrastructure

```bash
docker compose up -d
docker ps


This starts Postgres + MinIO.

Open MinIO Console:

http://localhost:9001


Login:

username: minioadmin
password: minioadmin

🐍 2. Setup Python Environment
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
pip install pyarrow   # for parquet support

🗄️ 3. Initialize Postgres + MinIO Buckets
python scripts/init_postgres.py
python scripts/create_minio_bucket.py

📥 4. Ingest Data (Postgres → MinIO Raw Zone)
python ingest/pg_to_minio.py


Expected CSVs inside customer360-raw/raw in MinIO:

customers.csv

products.csv

transactions.csv

🔄 5. Transform and Curate (ETL)
Option 1: Lightweight Pandas (default)
python jobs/curate_pandas.py

Option 2: PySpark (optional)
spark-submit jobs/clean_and_curate.py


Output:

data/customer360.parquet

🏛️ 6. Load into DuckDB Warehouse
python utils/init_duckdb.py


Test:

import duckdb
con = duckdb.connect('data/warehouse.duckdb')
con.execute("SELECT * FROM customer_360 LIMIT 5").fetchdf()

🌐 7. Start REST API (FastAPI)
uvicorn api.main:app --reload --port 8000


Test API:

http://localhost:8000/customer/1
http://localhost:8000/customer/2

🛑 8. Stop Everything
docker compose down
deactivate   # optional
CTRL+C       # stop API

🧪 Tests
pytest -q

🎯 Features Implemented

Automated ingestion from Postgres

S3-like data lake built with MinIO

ETL pipeline: merge, clean, aggregate customer data

Customer metrics:

Lifetime value

Average order value

Purchase count

Data masking utilities

DuckDB analytics warehouse

FastAPI endpoint to serve analytics

📌 Future Enhancements 

Add dbt models on DuckDB

Add Airflow-style scheduling

Add Spark masking/tokenization

Deploy FastAPI using Docker

Add CI/CD workflow (GitHub Actions)



