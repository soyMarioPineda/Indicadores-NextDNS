markdown# Indicadores DNS — NextDNS
### Análisis de 406,800 registros DNS

---

# Indicador 1 — Tasa de bloqueos DNS

## ¿Qué mide?
El porcentaje de consultas DNS que fueron bloqueadas por NextDNS
respecto al total de consultas registradas en el periodo analizado.

## ¿Cómo se calcula?
Tasa de bloqueo = (consultas bloqueadas / total de consultas) × 100

## Campos utilizados
- `status` — contiene el valor "blocked" en las consultas bloqueadas
- `reasons` — indica la razón del bloqueo (lista negra, categoría, etc.)

## ¿Cómo se interpreta?
| Resultado | Interpretación |
|-----------|----------------|
| 0% | Los filtros pueden no estar activos o no hay amenazas |
| 1% - 10% | Rango normal en redes domésticas o pequeñas empresas |
| > 20% | Actividad inusualmente alta, posible dispositivo infectado |

## ¿Por qué es importante?
Es el indicador más directo de que las políticas de seguridad están
funcionando. Un pico repentino en la tasa de bloqueos puede ser la
primera señal de que un dispositivo está intentando contactar
servidores maliciosos.

---

# Indicador 2 — Consultas por dispositivo por hora

## ¿Qué mide?
El volumen promedio de consultas DNS que genera cada dispositivo
en una hora, y detecta horas donde ese volumen supera
significativamente su propio promedio histórico.

## ¿Cómo se calcula?
Promedio = total de consultas del dispositivo / número de horas activas
Anomalía = horas donde consultas > promedio × 3

## Campos utilizados
- `timestamp` — para extraer la hora de cada consulta
- `device_id` — identificador único del dispositivo
- `device_name` — nombre legible del dispositivo

## ¿Cómo se interpreta?
| Resultado | Interpretación |
|-----------|----------------|
| Dentro del promedio | Comportamiento normal del dispositivo |
| 2x su promedio | Actividad elevada, puede ser una actualización |
| 3x o más | Anomalía — investigar ese dispositivo y esa hora |

## ¿Por qué es importante?
Cada dispositivo tiene su propio patrón de uso. Al comparar cada
hora contra el historial del mismo dispositivo, el indicador
detecta comportamientos fuera de lo normal sin necesidad de
definir umbrales fijos para toda la red.

---

# Indicador 3 — Tasa de adopción de DNS cifrado

## ¿Qué mide?
La proporción de consultas DNS que viajan cifradas (DNS-over-HTTPS
o DNS-over-TLS) versus las que viajan en texto plano y pueden
ser interceptadas.

## ¿Cómo se calcula?
Tasa de cifrado = (consultas DoH + consultas DoT) / total × 100

## Campos utilizados
- `protocol` — contiene el protocolo usado en cada consulta

## Protocolos y su significado
| Protocolo | Cifrado | Puerto |
|-----------|---------|--------|
| DNS-over-HTTPS (DoH) | Sí | 443 |
| DNS-over-TLS (DoT) | Sí | 853 |
| DNS clásico (UDP) | No | 53 |

## ¿Cómo se interpreta?
| Resultado | Interpretación |
|-----------|----------------|
| > 90% | Red bien protegida |
| 50% - 90% | Hay dispositivos sin actualizar o mal configurados |
| < 50% | La mayor parte del tráfico DNS es visible para terceros |

## ¿Por qué es importante?
El DNS clásico expone todos los dominios que consulta tu red.
Cualquier dispositivo en el mismo segmento de red, o tu ISP,
puede ver exactamente qué sitios visitas. El cifrado DNS
es la primera línea de privacidad de la red.

---

# Indicador 4 — Concentración de tráfico por país destino

## ¿Qué mide?
La distribución porcentual de consultas DNS según el país al
que pertenece el servidor de destino. Identifica dependencias
geográficas y conexiones hacia países inusuales.

## ¿Cómo se calcula?
Porcentaje por país = (consultas hacia país X / total) × 100

## Campos utilizados
- `destination_country` — código de país del servidor destino
- `root_domain` — dominio raíz consultado

## ¿Cómo se interpreta?
| Resultado | Interpretación |
|-----------|----------------|
| 1 país > 70% | Alta dependencia de una sola región geográfica |
| País inusual con < 1% | Puede ser legítimo o una conexión no autorizada |
| País inesperado con volumen creciente | Señal de alerta — investigar dispositivo de origen |

## ¿Por qué es importante?
Permite detectar dos cosas: primero, la dependencia geográfica
de la infraestructura de la red. Segundo, conexiones hacia países
que no corresponden al perfil normal de la organización, que pueden
indicar malware comunicándose con servidores de comando y control.

---

# Indicador 5 — Ratio de madurez IPv6

## ¿Qué mide?
La proporción entre consultas de tipo AAAA (IPv6) y consultas
de tipo A (IPv4), indicando qué tan avanzada está la transición
hacia IPv6 en la red.

## ¿Cómo se calcula?
Ratio IPv6 = consultas AAAA / consultas A
Valor 0   = solo IPv4
Valor 1   = paridad perfecta IPv4 e IPv6
Valor > 1 = predominancia IPv6

## Campos utilizados
- `query_type` — tipo de registro DNS consultado (A, AAAA, HTTPS)

## Tipos de registro y su función
| Tipo | Protocolo | Devuelve |
|------|-----------|----------|
| A | IPv4 | Dirección como 192.168.1.1 |
| AAAA | IPv6 | Dirección como 2806:106e:25:... |
| HTTPS | Ambos | IP + información de conexión segura |

## ¿Cómo se interpreta?
| Ratio | Interpretación |
|-------|----------------|
| < 0.3 | Red principalmente IPv4, baja madurez |
| 0.3 - 0.7 | Transición en progreso |
| > 0.7 | Red con buena adopción de IPv6 |

## ¿Por qué es importante?
IPv4 tiene un espacio de direcciones agotado. Las redes que no
avanzan hacia IPv6 enfrentarán problemas de escalabilidad.
A nivel dispositivo, un equipo que nunca hace consultas AAAA
puede tener configuración desactualizada o software legacy.

---

# Indicador 6 — Índice de actividad nocturna

## ¿Qué mide?
El porcentaje de consultas DNS que ocurren entre las 00:00 y
las 05:59 horas, periodo en que la actividad humana esperada
es mínima o nula.

## ¿Cómo se calcula?
Índice nocturno = (consultas entre 00:00 y 05:59 / total) × 100

## Campos utilizados
- `timestamp` — fecha y hora de cada consulta
- `device_id` — para desglosar por dispositivo
- `device_name` — nombre legible del dispositivo

## ¿Cómo se interpreta?
| Resultado | Interpretación |
|-----------|----------------|
| < 5% | Normal — backups, sincronizaciones automáticas |
| 5% - 15% | Revisar qué procesos o dispositivos están activos |
| > 15% | Alerta — actividad significativa sin supervisión humana |

## ¿Por qué es importante?
La mayor parte del malware, ransomware y exfiltración de datos
opera de madrugada precisamente porque hay menos supervisión.
Si un dispositivo específico genera cientos de consultas a las
3am sin una razón operativa conocida, es una señal concreta
de investigación.

---

# Indicador 7 — Índice de diversidad de dominios

## ¿Qué mide?
La proporción entre dominios únicos consultados y el total de
consultas. Detecta si la red consulta siempre los mismos
dominios (normal) o genera dominios nuevos constantemente
(posible malware con DGA).

## ¿Cómo se calcula?
Índice = dominios únicos / total de consultas
Valor cercano a 0 = pocos dominios muy repetidos (normal)
Valor cercano a 1 = casi cada consulta es un dominio nuevo (alerta)

## Campos utilizados
- `domain` — dominio completo consultado
- `root_domain` — dominio raíz agrupado
- `device_id` — para análisis por dispositivo

## ¿Cómo se interpreta?
| Índice general | Interpretación |
|----------------|----------------|
| < 0.2 | Red estable con servicios fijos |
| 0.2 - 0.5 | Normal en redes con muchos usuarios |
| > 0.5 | Diversidad alta — revisar por dispositivo |

| Índice por dispositivo | Interpretación |
|------------------------|----------------|
| < 0.3 | Comportamiento normal |
| > 0.7 | Posible actividad DGA — investigar |

## ¿Qué es DGA?
Domain Generation Algorithm. Es una técnica usada por malware
para generar automáticamente miles de dominios aleatorios
(como `a3f7k9xm2.com`) e intentar conectarse a ellos. Así
evitan las listas negras porque los dominios cambian
constantemente.

## ¿Por qué es importante?
Es uno de los pocos indicadores que puede detectar malware
sofisticado que no está en ninguna lista negra. Un dispositivo
con índice de diversidad de 0.9 es una alerta crítica
independientemente de si los dominios están bloqueados o no.

---

# Indicador 8 — Cobertura de perfiles de filtrado

## ¿Qué mide?
El porcentaje de dispositivos activos en la red que tienen
un perfil de filtrado asignado en NextDNS, versus los que
operan sin ninguna política aplicada.

## ¿Cómo se calcula?
Cobertura = (dispositivos con client_name / total dispositivos únicos) × 100

## Campos utilizados
- `device_id` — identificador único de cada dispositivo
- `device_name` — nombre del dispositivo
- `client_name` — perfil de NextDNS asignado al dispositivo

## ¿Cómo se interpreta?
| Resultado | Interpretación |
|-----------|----------------|
| 100% | Todos los dispositivos están bajo control |
| 80% - 99% | Hay dispositivos nuevos o no registrados |
| < 80% | Brecha de cobertura significativa — riesgo real |

## Dispositivos sin perfil: ¿qué significa?
Un dispositivo sin perfil asignado es un dispositivo al que
no se le aplica ninguna regla de filtrado. Puede ser:

- Un dispositivo nuevo que olvidaste registrar
- Un dispositivo de un visitante que se conectó a tu red
- Un dispositivo que se conectó intencionalmente para
  evadir los controles de seguridad

## ¿Por qué es importante?
No importa qué tan buenas sean tus políticas de seguridad si
hay dispositivos que las evaden por no estar registrados.
Este indicador produce una lista directamente accionable:
cada dispositivo sin perfil debe ser identificado, registrado
o bloqueado. Es el indicador más operativo de los ocho.