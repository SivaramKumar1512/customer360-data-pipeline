# scripts/init_postgres.py
import sqlalchemy as sa
from sqlalchemy import text
DB = "postgresql://pguser:pgpass@localhost:5432/customerdb"
engine = sa.create_engine(DB)

with engine.connect() as conn:
    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS customers (
      customer_id SERIAL PRIMARY KEY,
      first_name TEXT,
      last_name TEXT,
      email TEXT,
      phone TEXT,
      dob DATE,
      created_at TIMESTAMP DEFAULT now()
    );
    """))
    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS products (
      product_id SERIAL PRIMARY KEY,
      name TEXT,
      category TEXT,
      price NUMERIC
    );
    """))
    conn.execute(text("""
    CREATE TABLE IF NOT EXISTS transactions (
      transaction_id SERIAL PRIMARY KEY,
      customer_id INT REFERENCES customers(customer_id),
      product_id INT,
      amount NUMERIC,
      currency TEXT,
      transaction_date TIMESTAMP DEFAULT now()
    );
    """))

    # Insert sample rows if not present (simple safe insert)
    try:
        conn.execute(text("""INSERT INTO customers (first_name,last_name,email,phone,dob) VALUES
          ('Jane','Doe','jane.doe@example.com','+911234567890','1990-05-15'),
          ('Siva','Kumar','siva.kumar@example.com','+919876543210','1988-01-20');
        """))
    except Exception:
        pass
    try:
        conn.execute(text("""INSERT INTO products (name,category,price) VALUES
          ('Widget A','Gadgets',49.9),
          ('Widget B','Gadgets',79.9);
        """))
    except Exception:
        pass
    try:
        conn.execute(text("""INSERT INTO transactions (customer_id,product_id,amount,currency) VALUES
          (1,1,49.9,'INR'),
          (1,2,79.9,'INR'),
          (2,1,49.9,'INR');
        """))
    except Exception:
        pass
print('Postgres initialized (if container running).')
