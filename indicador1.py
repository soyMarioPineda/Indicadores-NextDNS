import pandas as pd

# Carga el CSV desde la carpeta del proyecto
df = pd.read_csv("data.csv", low_memory=False)

total = len(df)

# Filtra filas donde status sea exactamente "blocked"
bloqueados = df["status"].str.lower().eq("blocked").sum()

# Calcula el porcentaje sobre el total
tasa = bloqueados / total * 100

print(f"Total de consultas   : {total:,}")
print(f"Consultas bloqueadas : {bloqueados:,}")
print(f"Tasa de bloqueo      : {tasa:.2f}%")

# Muestra qué razones de bloqueo son las más frecuentes
print("\nTop razones de bloqueo:")
print(df[df["status"].str.lower().eq("blocked")]["reasons"].value_counts().head(10))