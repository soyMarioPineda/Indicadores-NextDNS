import pandas as pd

df = pd.read_csv("data.csv", low_memory=False)

# Cuenta cada tipo de registro relevante
conteo_tipos = df["query_type"].value_counts()
total_A    = conteo_tipos.get("A", 0)
total_AAAA = conteo_tipos.get("AAAA", 0)
total_HTTPS = conteo_tipos.get("HTTPS", 0)

# Ratio AAAA / A: cercano a 1 = paridad IPv4-IPv6
ratio = total_AAAA / total_A if total_A > 0 else 0

print("Distribución de tipos de consulta:")
print(df["query_type"].value_counts().to_string())
print(f"\nConsultas A (IPv4)   : {total_A:,}")
print(f"Consultas AAAA (IPv6): {total_AAAA:,}")
print(f"Consultas HTTPS      : {total_HTTPS:,}")
print(f"Ratio IPv6/IPv4      : {ratio:.2f}")

# Ratio por dispositivo para ver cuáles ya adoptaron IPv6
por_dispositivo = df[df["query_type"].isin(["A", "AAAA"])].groupby(["device_id", "device_name", "query_type"]).size().unstack(fill_value=0)
por_dispositivo.columns.name = None
if "A" in por_dispositivo.columns and "AAAA" in por_dispositivo.columns:
    por_dispositivo["ratio_ipv6"] = (por_dispositivo["AAAA"] / por_dispositivo["A"]).round(2)
    print("\nRatio IPv6 por dispositivo:")
    print(por_dispositivo.reset_index().to_string(index=False))