# Reporte de Escaneo Pasivo con OWASP ZAP (Entorno Local)

- **Herramienta:** OWASP ZAP (`ghcr.io/zaproxy/zaproxy:stable`, `zap-baseline.py` en modo **pasivo seguro**, sin escaneo activo ni payloads ofensivos).
- **Red:** `atlas-network` (`http://atlas-frontend:80` y `http://atlas-backend:4000/docs/`).
- **Evidencias generadas:**
  - Frontend: [zap_frontend_report.html](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/owasp_zap/zap_frontend_report.html), [zap_frontend_report.json](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/owasp_zap/zap_frontend_report.json), [zap_frontend.log](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/owasp_zap/zap_frontend.log)
  - Backend: [zap_backend_report.html](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/owasp_zap/zap_backend_report.html), [zap_backend_report.json](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/owasp_zap/zap_backend_report.json), [zap_backend.log](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/owasp_zap/zap_backend.log)
  - Inspección HTTP complementaria: [inspeccion_cabeceras_http.txt](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/owasp_zap/inspeccion_cabeceras_http.txt)

---

## 1. Resultados Frontend (`http://atlas-frontend`) — 11 Alertas
| Riesgo | Alerta | CWE / Plugin | Ocurrencias |
| :--- | :--- | :---: | :---: |
| **Medium** | Content Security Policy (CSP) Header Not Set | CWE-693 (`10038`) | 1 |
| **Medium** | Missing Anti-clickjacking Header (`X-Frame-Options`) | CWE-1021 (`10020`) | 1 |
| **Medium** | Sub Resource Integrity Attribute Missing | CWE-345 (`90003`) | 2 |
| **Low** | Cross-Origin-Embedder-Policy Header Missing or Invalid | CWE-693 (`90004`) | 1 |
| **Low** | Cross-Origin-Opener-Policy Header Missing or Invalid | CWE-693 (`90004`) | 1 |
| **Low** | Cross-Origin-Resource-Policy Header Missing or Invalid | CWE-693 (`90004`) | 1 |
| **Low** | Permissions Policy Header Not Set | CWE-693 (`10063`) | 1 |
| **Low** | Server Leaks Version Information via `"Server"` (`nginx/1.31.10`) | CWE-497 (`10036`) | 1 |
| **Low** | X-Content-Type-Options Header Missing | CWE-693 (`10021`) | 1 |
| **Informational** | Modern Web Application / Storable and Cacheable Content | `10109`, `10049` | 2 |

## 2. Resultados Backend (`http://atlas-backend:4000/docs/`) — 14 Alertas
| Riesgo | Alerta | CWE / Plugin | Ocurrencias |
| :--- | :--- | :---: | :---: |
| **High** | **Vulnerable JS Library** (en Swagger UI servido por `swagger-ui-express`) | **CWE-1395 (`10003`)** | 1 |
| **Medium** | CSP: Failure to Define Directive with No Fallback | CWE-693 (`10055`) | 3 |
| **Medium** | Content Security Policy (CSP) Header Not Set | CWE-693 (`10038`) | 1 |
| **Medium** | **Cross-Domain Misconfiguration** (`Access-Control-Allow-Origin: *`) | **CWE-264 (`10098`)** | 5 |
| **Medium** | Missing Anti-clickjacking Header (`X-Frame-Options`) | CWE-1021 (`10020`) | 1 |
| **Low** | Cross-Origin-Embedder-Policy / Opener-Policy Missing | CWE-693 (`90004`) | 2 |
| **Low** | Permissions Policy Header Not Set | CWE-693 (`10063`) | 5 |
| **Low** | Server Leaks Information via `"X-Powered-By"` (`Express`) | CWE-497 (`10037`) | 5 |
| **Low** | Timestamp Disclosure - Unix | CWE-497 (`10096`) | 5 |
| **Low** | X-Content-Type-Options Header Missing | CWE-693 (`10021`) | 5 |
| **Informational** | Modern Web Application / Storable Content | `10109`, `10049` | 10 |

## 3. Conclusión de Seguridad Pasiva
El escaneo pasivo de OWASP ZAP confirma **1 alerta High** (librería JS vulnerable en `/docs/`), **7 alertas tipo Medium** entre ambos servicios (ausencia de `CSP`, `X-Frame-Options`, `SRI` y `CORS *`), y **12 alertas Low** (divulgación de versiones `Express` y `nginx/1.31.10`, falta de `X-Content-Type-Options`, `Permissions-Policy`, `COOP/COEP/CORP`), además de operar sobre HTTP sin TLS (`NFR-SEG-1`).
