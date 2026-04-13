import pandas as pd

df = pd.read_csv("data.csv", low_memory=False)
total = len(df)

# Protocolos que se consideran cifrados
protocolos_cifrados = ["DNS-over-HTTPS", "DNS-over-TLS"]

# Filtra consultas que usan protocolo cifrado
cifradas = df["protocol"].isin(protocolos_cifrados).sum()
no_cifradas = total - cifradas

# Porcentaje de adopción
tasa_cifrado = cifradas / total * 100

print(f"Total consultas      : {total:,}")
print(f"Consultas cifradas   : {cifradas:,} ({tasa_cifrado:.2f}%)")
print(f"Consultas sin cifrar : {no_cifradas:,} ({100 - tasa_cifrado:.2f}%)")

# Desglose por protocolo
print("\nDistribución por protocolo:")
print(df["protocol"].value_counts())

# Dispositivos que aún usan protocolo sin cifrar
sin_cifrar = df[~df["protocol"].isin(protocolos_cifrados)]
print("\nDispositivos usando protocolo sin cifrar:")
print(sin_cifrar.groupby(["device_id", "device_name", "protocol"]).size().reset_index(name="consultas").sort_values("consultas", ascending=False))