from sqlalchemy import create_engine
from sqlalchemy_utils import create_database, database_exists
import pandas as pd

# Database credentials
user = "postgres"
password = "postgres"
host = "localhost"  # default for local PostgreSQL
port = 5432         # default port
dbname = "my_etl_db"  # choose a name for your DB

# Connection string (to the server, not specific DB yet)
server_url = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/postgres"

# Create engine to connect to default 'postgres' database
engine = create_engine(server_url)

# Create the new database if it doesn't exist
if not database_exists(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{dbname}"):
    create_database(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{dbname}")
    print(f"Database {dbname} created!")
else:
    print(f"Database {dbname} already exists.")

# Now connect to the newly created database
db_engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{dbname}")