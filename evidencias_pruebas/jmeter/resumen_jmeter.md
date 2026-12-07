# Reporte de Pruebas de Rendimiento con Apache JMeter

- **Herramienta:** Apache JMeter 5.5 (`justb4/jmeter:latest`) conectado a `atlas-network`.
- **Plan de pruebas:** [atlas_lectura.jmx](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/jmeter/atlas_lectura.jmx)
- **Alcance:** Exclusivamente solicitudes de lectura (`GET`), usando un JWT de solo lectura generado en memoria (sin escritura en BD ni modificación de datos).
- **Escenarios ejecutados:** 1, 5 y 10 usuarios concurrentes durante 60 segundos cada uno.

## Resumen Comparativo Global

| Escenario | Usuarios | Duración | Muestras Totales | Errores | Promedio (ms) | Percentil 90 (ms) | Percentil 95 (ms) | Máximo (ms) | Throughput (req/s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1u` | 1 | 60 s | 90 | 0 (0.00%) | 673.79 | 4015.00 | 4019.90 | 4032.00 | 1.48 |
| `5u` | 5 | 60 s | 444 | 0 (0.00%) | 671.50 | 4009.00 | 4012.75 | 4053.00 | 7.00 |
| `10u` | 10 | 60 s | 852 | 0 (0.00%) | 672.55 | 4009.70 | 4016.00 | 4039.00 | 13.48 |

## Detalle por Endpoint

### 1 Usuario (`reporte_1u/index.html`)
| Transacción | Muestras | Errores | Promedio (ms) | P95 (ms) | Máx (ms) | Throughput (req/s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `GET Frontend Home` | 15 | 0% | 5.53 | 49.00 | 49.00 | 0.26 |
| `GET API Health` | 15 | 0% | 3.53 | 9.00 | 9.00 | 0.26 |
| `GET Contratos Dashboard` | 15 | 0% | 7.93 | 21.00 | 21.00 | 0.26 |
| `GET Empresa Usuarios` | 15 | 0% | 4.27 | 8.00 | 8.00 | 0.26 |
| `GET Auditoria` | 15 | 0% | 3.40 | 9.00 | 9.00 | 0.26 |
| `GET Clientes (latencia 4s)` | 15 | 0% | 4018.07 | 4032.00 | 4032.00 | 0.25 |

### 5 Usuarios (`reporte_5u/index.html`)
| Transacción | Muestras | Errores | Promedio (ms) | P95 (ms) | Máx (ms) | Throughput (req/s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `GET Frontend Home` | 74 | 0% | 2.86 | 6.25 | 55.00 | 1.25 |
| `GET API Health` | 74 | 0% | 2.24 | 4.25 | 10.00 | 1.25 |
| `GET Contratos Dashboard` | 74 | 0% | 6.69 | 12.75 | 18.00 | 1.25 |
| `GET Empresa Usuarios` | 74 | 0% | 3.78 | 6.00 | 10.00 | 1.25 |
| `GET Auditoria` | 74 | 0% | 2.31 | 5.00 | 7.00 | 1.25 |
| `GET Clientes (latencia 4s)` | 74 | 0% | 4011.08 | 4021.00 | 4053.00 | 1.17 |

### 10 Usuarios (`reporte_10u/index.html`)
| Transacción | Muestras | Errores | Promedio (ms) | P95 (ms) | Máx (ms) | Throughput (req/s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `GET Frontend Home` | 142 | 0% | 4.46 | 15.00 | 54.00 | 2.40 |
| `GET API Health` | 142 | 0% | 3.26 | 11.70 | 23.00 | 2.40 |
| `GET Contratos Dashboard` | 142 | 0% | 7.21 | 12.85 | 24.00 | 2.40 |
| `GET Empresa Usuarios` | 142 | 0% | 4.92 | 9.00 | 30.00 | 2.40 |
| `GET Auditoria` | 142 | 0% | 3.17 | 8.55 | 39.00 | 2.40 |
| `GET Clientes (latencia 4s)` | 142 | 0% | 4012.28 | 4023.85 | 4039.00 | 2.25 |

## Conclusiones de Rendimiento
1. **Estabilidad y tasa de error**: 0% de errores en los 3 niveles de concurrencia (`1,386` solicitudes totales en 180 segundos).
2. **Cuello de botella intencional**: `GET /clientes` (al igual que `/contratos`, `/metricas` y `POST /autenticacion/login`) contiene `await delay(4000)`, lo que fija un piso de `~4,011–4,018 ms` por petición y limita el rendimiento de cada usuario virtual a ~0.25 iteraciones/s.
3. **Endpoints sin retardo artificial**: Responden en menos de `8 ms` promedio y `<= 55 ms` máximo incluso con 10 usuarios concurrentes.
4. **Riesgo de escalabilidad no evaluado en lectura**: `GET /auditoria` devuelve toda la tabla sin paginación ni filtro por empresa, y `GET /contratos/:id/file` almacena/sirve `bytea` en memoria, lo cual degradará rendimiento cuando crezcan los datos.
