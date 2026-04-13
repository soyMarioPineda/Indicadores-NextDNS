import pandas as pd

df = pd.read_csv("data.csv", low_memory=False)
total = len(df)

# Reemplaza vacíos en destination_country por "Desconocido"
df["destination_country"] = df["destination_country"].fillna("").replace("", "Desconocido")

# Cuenta consultas por país y calcula porcentaje
por_pais = df.groupby("destination_country").size().reset_index(name="consultas")
por_pais["porcentaje"] = por_pais["consultas"] / total * 100
por_pais = por_pais.sort_values("consultas", ascending=False)

print("Distribución de tráfico por país destino:")
print(por_pais.to_string(index=False))

# País dominante y su concentración
top_pais = por_pais.iloc[0]
print(f"\nPaís con más tráfico: {top_pais['destination_country']} ({top_pais['porcentaje']:.1f}%)")

# Países inusuales: menos del 1% del tráfico pero presentes
inusuales = por_pais[(por_pais["porcentaje"] < 1) & (por_pais["destination_country"] != "Desconocido")]
print(f"\nPaíses con menos del 1% de tráfico ({len(inusuales)} países):")
print(inusuales.to_string(index=False))