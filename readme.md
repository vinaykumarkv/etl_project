# ETL Project

This repository contains a Python-based **Extract, Transform, Load (ETL)** script designed to load data into a **PostgreSQL** database. The script handles dynamic table creation and efficient data insertion, compatible with the current environment setup.

---

## 📌 Overview
The ETL process:

1. **Extracts** data (data from csv file).  
2. **Transforms** it (transformation can be customized as required).  
3. **Loads** it into a PostgreSQL database named `my_etl_db`.

The script uses:
- **pandas** for data manipulation
- **SQLAlchemy** for database operations  
with a fallback to a SQLAlchemy-only approach to avoid compatibility issues.

---

## ⚙️ Requirements
- **Python**: 3.8 or higher  
- **Dependencies**:
  - `pandas==2.0.3` (downgraded from 2.3.1 to ensure compatibility)
  - `sqlalchemy==1.4.54`
  - `psycopg2-binary==2.9.10`
- **PostgreSQL**: Running locally with a `postgres` user and `my_etl_db` database

---

## 🚀 Setup

### 1. Install Dependencies
Activate your virtual environment and install the required packages:
```bash
cd C:\DataEngineer\Projects\etl_project\scripts
.\airflow_venv\Scripts\activate
pip install pandas==2.0.3 sqlalchemy==1.4.54 psycopg2-binary==2.9.10
pip install --upgrade pip
```

### 2. Configure PostgreSQL
Ensure PostgreSQL is installed and running:
```bash
pg_ctl -D "C:\Program Files\PostgreSQL<version>\data" status
```

Start if needed:
```bash
pg_ctl -D "C:\Program Files\PostgreSQL<version>\data" start
```

Verify connection:
```bash
psql -h localhost -p 5432 -U postgres -d my_etl_db
```
> Use password: `postgres` (default)

Update `pg_hba.conf` if needed to allow local connections:
```
host    all             all             127.0.0.1/32            md5
host    all             all             ::1/128                 md5
```

Restart PostgreSQL after changes:
```bash
pg_ctl -D "C:\Program Files\PostgreSQL<version>\data" restart
```

### 3. Configure Database Credentials
Create `config/db_config.json` at:
```
C:\DataEngineer\Projects\etl_project\config
```

with content:
```json
{
  "user": "postgres",
  "password": "postgres",
  "host": "localhost",
  "port": 5432,
  "dbname": "my_etl_db"
}
```

Adjust values as per your PostgreSQL setup.

---

## ▶️ Usage

### Run the Script
Execute the ETL script from the project directory:
```bash
.\airflow_venv\Scripts\python.exe load.py
```

### Expected Output
On successful execution, you should see logs like:
```
2025-08-20 13:15:00,000 [INFO] Database my_etl_db already exists
2025-08-20 13:15:00,100 [INFO] Created table test_table
2025-08-20 13:15:00,200 [INFO] Loaded 5 rows into test_table
```

### Verify Data
Connect to PostgreSQL:
```bash
psql -h localhost -p 5432 -U postgres -d my_etl_db
```

List tables:
```
\dt
```

Query data:
```sql
SELECT * FROM test_table;
```

Expected sample output:
```
ordernumber | quantityordered | contactfirstname | dealsize
------------+-----------------+------------------+----------
10107       |              30 | Kwai             | Small
10121       |              34 | Paul             | Small
10134       |              41 | Daniel           | Medium
10145       |              45 | Julie            | Medium
10159       |              49 | Julie            | Medium
```

---

## 🛠️ Troubleshooting

**Error: `'Connection' object has no attribute 'cursor'`**  
- Occurs due to a compatibility issue between `pandas 2.3.1` and `SQLAlchemy 1.4.54`.  
- Fix: Downgrade to `pandas 2.0.3` or use the SQLAlchemy-only approach.

**Database Connection Issues**  
- Check PostgreSQL logs at:  
  `C:\Program Files\PostgreSQL<version>\data\log`
- Ensure `pg_hba.conf` allows local connections.

**Missing Dependencies**  
- Verify versions with:
  ```bash
  pip show pandas sqlalchemy psycopg2-binary
  ```

---

## 🔧 Development

### Adding Extract and Transform Steps
- **Extract** from CSV:
  ```python
  df = pd.read_csv("path/to/data.csv")
  ```
- **Transform** (cleaning):
  ```python
  df = df.dropna()
  df["quantityordered"] = df["quantityordered"].astype(int)
  ```

### Performance Optimization
For large datasets, chunk the data:
```python
chunk_size = 1000
for start in range(0, len(df), chunk_size):
    chunk = df.iloc[start:start + chunk_size]
    # Insert chunk
```

---

## 📜 License
This project is licensed under the **MIT License**.

---

## 📬 Contact
For issues or contributions, please contact the project maintainer.