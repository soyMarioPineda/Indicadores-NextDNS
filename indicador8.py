import pandas as pd

df = pd.read_csv("data.csv", low_memory=False)

# Obtiene todos los dispositivos únicos que aparecen en los logs
todos_dispositivos = df[["device_id", "device_name"]].drop_duplicates()
total_dispositivos = len(todos_dispositivos)

# Un dispositivo tiene perfil si client_name tiene algún valor no vacío
con_perfil = df[df["client_name"].notna() & (df["client_name"].str.strip() != "")][["device_id"]].drop_duplicates()
total_con_perfil = len(con_perfil)

# Dispositivos sin perfil asignado
sin_perfil = todos_dispositivos[~todos_dispositivos["device_id"].isin(con_perfil["device_id"])]

cobertura = total_con_perfil / total_dispositivos * 100

print(f"Total dispositivos únicos  : {total_dispositivos}")
print(f"Dispositivos con perfil    : {total_con_perfil} ({cobertura:.1f}%)")
print(f"Dispositivos sin perfil    : {len(sin_perfil)} ({100 - cobertura:.1f}%)")

# Lista accionable de dispositivos sin perfil
if len(sin_perfil) > 0:
    print("\nDispositivos SIN perfil asignado (requieren acción):")
    print(sin_perfil.to_string(index=False))
else:
    print("\nTodos los dispositivos tienen perfil asignado.")

# Distribución de perfiles existentes
print("\nDistribución de perfiles:")
print(df[df["client_name"].notna()]["client_name"].value_counts().to_string())