import pandas as pd

df = pd.read_csv("data.csv", low_memory=False)

# Convierte timestamp a datetime y extrae la hora
df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
df["hora"] = df["timestamp"].dt.hour

# Cuenta consultas por dispositivo por hora
consultas_por_hora = df.groupby(["device_id", "device_name", "hora"]).size().reset_index(name="consultas")

# Calcula el promedio de consultas por hora para cada dispositivo
promedio_por_dispositivo = consultas_por_hora.groupby(["device_id", "device_name"])["consultas"].mean().reset_index()
promedio_por_dispositivo.columns = ["device_id", "device_name", "promedio_consultas_hora"]
promedio_por_dispositivo = promedio_por_dispositivo.sort_values("promedio_consultas_hora", ascending=False)

print("Promedio de consultas por hora por dispositivo:")
print(promedio_por_dispositivo.to_string(index=False))

# Detecta horas donde un dispositivo supera 3x su promedio (posible anomalía)
consultas_por_hora = consultas_por_hora.merge(promedio_por_dispositivo, on=["device_id", "device_name"])
anomalias = consultas_por_hora[consultas_por_hora["consultas"] > consultas_por_hora["promedio_consultas_hora"] * 3]

print(f"\nHoras con actividad anómala (>3x promedio): {len(anomalias)}")
print(anomalias.sort_values("consultas", ascending=False).head(10).to_string(index=False))