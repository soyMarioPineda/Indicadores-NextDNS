import pandas as pd

df = pd.read_csv("data.csv", low_memory=False)

# Convierte timestamp y extrae hora
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
df["hora"] = df["timestamp"].dt.hour

total = len(df)

# Define horario nocturno entre las 00:00 y las 05:59
nocturnas = df[df["hora"].between(0, 5)]
tasa_nocturna = len(nocturnas) / total * 100

print(f"Total consultas         : {total:,}")
print(f"Consultas nocturnas     : {len(nocturnas):,}")
print(f"Índice actividad nocturna: {tasa_nocturna:.2f}%")

# Consultas por hora para ver la distribución completa
print("\nConsultas por hora del día:")
print(df.groupby("hora").size().to_string())

# Desglose nocturno por dispositivo (el más relevante para detectar anomalías)
print("\nActividad nocturna por dispositivo:")
noc_por_dispositivo = nocturnas.groupby(["device_id", "device_name"]).size().reset_index(name="consultas_nocturnas")
noc_por_dispositivo = noc_por_dispositivo.sort_values("consultas_nocturnas", ascending=False)
print(noc_por_dispositivo.to_string(index=False))