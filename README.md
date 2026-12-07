# Sistema de Gestión Atlas — Evaluación de Calidad y Seguridad

Repositorio de trabajo y evaluación para el **Sistema de Gestión Atlas** (Caso A — asignatura **ISY1102: Calidad y Seguridad en el Desarrollo de Software**, DUOC UC), contrastado contra la **Especificación de Requerimientos de Software (ERS v2.0)**.

> ⚠️ **Aviso académico:** El código base en `CodigoFuenteAtlas/` contiene vulnerabilidades y defectos introducidos intencionalmente con fines educativos. **No debe utilizarse en entornos de producción.**

---

## Estructura del Repositorio

```text
Atlas/
├── CodigoFuenteAtlas/          # Código fuente original (Frontend React, Backend Express, PostgreSQL, Docker)
├── evidencias_pruebas/         # Reportes, configuraciones, scripts y capturas de evaluación local
│   ├── INFORME_EVALUACION_ATLAS.md   # Informe consolidado + matriz de trazabilidad ERS v2.0
│   ├── sonarqube/              # Análisis estático (Quality Gate, issues, hotspots, medidas)
│   ├── owasp_zap/              # Escaneo pasivo seguro (reportes HTML/JSON y cabeceras HTTP)
│   ├── autorizacion/           # 23 pruebas GET de autenticación, RBAC y aislamiento multi-empresa
│   ├── selenium_webdriver/     # Pruebas E2E automatizadas + capturas desktop y móvil (375x812)
│   ├── selenium_ide/           # Suite .side de referencia
│   └── jmeter/                 # Plan .jmx y reportes de carga (1, 5 y 10 usuarios × 60s)
├── .gitignore
└── README.md
```

---

## Puesta en Marcha Local (Docker)

1. Crear carpeta de subidas si no existe:
   ```bash
   mkdir -p CodigoFuenteAtlas/BACKEND/uploads/contracts
   ```
2. Copiar las plantillas de variables de entorno y completar los valores locales:
   ```bash
   cp CodigoFuenteAtlas/.env.example CodigoFuenteAtlas/.env
   cp CodigoFuenteAtlas/BACKEND/.env.example CodigoFuenteAtlas/BACKEND/.env
   cp CodigoFuenteAtlas/FRONTEND/.env.example CodigoFuenteAtlas/FRONTEND/.env
   ```
3. Levantar los servicios desde `CodigoFuenteAtlas/`:
   ```bash
   cd CodigoFuenteAtlas
   docker-compose up -d
   ```
   > **Nota:** Si la imagen `postgres:15-alpine` falla al ejecutar `BACKEND/sql/init-db.sh` por `/bin/bash` o saltos CRLF, importa `BACKEND/sql/dump-atlas.sql` manualmente en la base `atlas`.

### Accesos locales y credenciales de prueba
* **Frontend (React + Nginx):** `http://localhost:3350`
* **Backend (Express API):** `http://localhost:4450` (Swagger UI en `http://localhost:4450/docs`)
* **PostgreSQL:** `localhost:15432` · Base de datos: `atlas`
* **Usuarios semilla:** `admin` / `admin` (Administrador) y `editor` / `editor` (Editor)

---

## Resumen de Evaluación y Evidencias

* **Informe completo y matriz ERS v2.0:** [`evidencias_pruebas/INFORME_EVALUACION_ATLAS.md`](evidencias_pruebas/INFORME_EVALUACION_ATLAS.md)
* **Análisis estático (SonarQube):** [`evidencias_pruebas/sonarqube/resumen_sonarqube.md`](evidencias_pruebas/sonarqube/resumen_sonarqube.md) — 42 archivos (`6,955` NCLOC), Quality Gate `OK`, 1 Bug, 4 Security Hotspots, 22 Code Smells, 17.5% duplicación.
* **Seguridad pasiva (OWASP ZAP):** [`evidencias_pruebas/owasp_zap/resumen_owasp_zap.md`](evidencias_pruebas/owasp_zap/resumen_owasp_zap.md) — Frontend: 11 alertas (3 Medium, 6 Low); Backend: 14 alertas (1 High en Swagger UI, 4 Medium, 6 Low).
* **Autorización y aislamiento (`GET`):** [`evidencias_pruebas/autorizacion/resumen_autorizacion.md`](evidencias_pruebas/autorizacion/resumen_autorizacion.md) — 8 PASS / 15 FAIL sobre 23 pruebas.
* **Pruebas funcionales (Selenium WebDriver):** [`evidencias_pruebas/selenium_webdriver/resumen_webdriver.md`](evidencias_pruebas/selenium_webdriver/resumen_webdriver.md) — 2 PASS / 1 FAIL + capturas desktop y móvil (`375x812`).
* **Rendimiento (JMeter, solo lectura):** [`evidencias_pruebas/jmeter/resumen_jmeter.md`](evidencias_pruebas/jmeter/resumen_jmeter.md) — 0% error en 1, 5 y 10 usuarios × 60s (`~4,012 ms` en `GET /clientes` por `delay(4000)`).
