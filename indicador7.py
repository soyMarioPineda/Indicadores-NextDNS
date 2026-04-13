import pandas as pd

df = pd.read_csv("data.csv", low_memory=False)
total = len(df)

# Índice general: dominios únicos / total de consultas
dominios_unicos = df["domain"].nunique()
indice_general = dominios_unicos / total

print(f"Total consultas  : {total:,}")
print(f"Dominios únicos  : {dominios_unicos:,}")
print(f"Índice general   : {indice_general:.4f}")

if indice_general > 0.5:
    print("⚠ Diversidad alta — posible actividad DGA en la red")
else:
    print("Diversidad normal — red con patrones estables")

# Índice por dispositivo: detecta qué equipo específico tiene diversidad anómala
def indice_diversidad(grupo):
    return grupo["domain"].nunique() / len(grupo)

por_dispositivo = df.groupby(["device_id", "device_name"]).apply(indice_diversidad).reset_index()
por_dispositivo.columns = ["device_id", "device_name", "indice_diversidad"]
por_dispositivo = por_dispositivo.sort_values("indice_diversidad", ascending=False)

print("\nÍndice de diversidad por dispositivo:")
print(por_dispositivo.to_string(index=False))

# Top dominios más consultados en general
print("\nTop 10 dominios más consultados:")
print(df["root_domain"].value_counts().head(10).to_string())