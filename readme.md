## Cómo ejecutar

Cada indicador es un script independiente. Asegúrate de tener el archivo
`data.csv` en la misma carpeta antes de ejecutar cualquier script.

```bash
python indicador_1.py
python indicador_2.py
# ... y así sucesivamente
```

---

## Indicadores

### Indicador 1 — Tasa de bloqueos DNS
Mide el porcentaje de consultas DNS que fueron bloqueadas por NextDNS
sobre el total de consultas registradas. Es el indicador más directo
de que las políticas de seguridad están activas. Un pico repentino
puede ser la primera señal de un dispositivo infectado intentando
contactar servidores maliciosos.

**Campos:** `status`, `reasons`

---

### Indicador 2 — Consultas por dispositivo por hora
Calcula el promedio de consultas DNS que genera cada dispositivo en
una hora y detecta horas donde ese volumen supera significativamente
su propio historial. Al comparar cada dispositivo contra sí mismo,
el indicador identifica comportamientos anómalos sin necesidad de
definir umbrales fijos para toda la red.

**Campos:** `timestamp`, `device_id`, `device_name`

---

### Indicador 3 — Tasa de adopción de DNS cifrado
Mide la proporción de consultas que viajan cifradas usando
DNS-over-HTTPS o DNS-over-TLS, versus las que viajan en texto plano.
El DNS clásico expone todos los dominios consultados a cualquier
dispositivo en la red o al ISP. Este indicador refleja el nivel
de privacidad real de la red.

**Campos:** `protocol`

---

### Indicador 4 — Concentración de tráfico por país destino
Muestra la distribución porcentual de consultas DNS según el país
al que pertenece el servidor de destino. Permite detectar dos cosas:
la dependencia geográfica de la infraestructura, y conexiones hacia
países inusuales que pueden indicar comunicación con servidores
de comando y control de malware.

**Campos:** `destination_country`, `root_domain`

---

### Indicador 5 — Ratio de madurez IPv6
Calcula la proporción entre consultas de tipo AAAA (IPv6) y consultas
de tipo A (IPv4). Un ratio cercano a 0 indica una red predominantemente
IPv4; un ratio cercano a 1 indica paridad. Desglosado por dispositivo,
revela cuáles equipos ya adoptaron IPv6 y cuáles tienen configuración
desactualizada.

**Campos:** `query_type`

---

### Indicador 6 — Índice de actividad nocturna
Mide el porcentaje de consultas DNS que ocurren entre las 00:00 y
las 05:59 horas, periodo en que la actividad humana esperada es nula.
La mayor parte del malware, ransomware y exfiltración de datos opera
de madrugada para evitar supervisión. Un dispositivo con alta actividad
nocturna sin justificación operativa es una señal de alerta directa.

**Campos:** `timestamp`, `device_id`, `device_name`

---

### Indicador 7 — Índice de diversidad de dominios
Calcula la proporción entre dominios únicos consultados y el total
de consultas. Una red sana consulta los mismos dominios repetidamente
(índice bajo). Un índice alto, especialmente en un dispositivo
específico, puede indicar actividad de DGA (Domain Generation
Algorithm), técnica usada por malware para generar miles de dominios
aleatorios y evadir listas negras. Se calcula tanto para la red
general como por dispositivo individual.

**Campos:** `domain`, `root_domain`, `device_id`

---

### Indicador 8 — Cobertura de perfiles de filtrado
Mide el porcentaje de dispositivos activos en la red que tienen
un perfil de NextDNS asignado versus los que operan sin ninguna
política aplicada. Un dispositivo sin perfil evade todos los
controles de seguridad configurados. Este indicador produce una
lista directamente accionable: cada dispositivo sin perfil debe
ser identificado, registrado o bloqueado.

**Campos:** `device_id`, `device_name`, `client_name`
