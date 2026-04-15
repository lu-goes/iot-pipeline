import pandas as pd
from sqlalchemy import create_engine

print("Iniciando pipeline...")

engine = create_engine(
    "postgresql://postgres:123456@localhost:5432/iotdb"
)

print("Conectado ao banco!")

df = pd.read_csv("data/temperature_readings.csv")

print("CSV carregado!")

df = df.dropna()

df.to_sql(
    "temperature_readings",
    engine,
    if_exists="replace",
    index=False
)

print("Dados inseridos com sucesso!")