# Reporte de Análisis Estático con SonarQube

- **Proyecto:** `atlas-sistema-gestion` (`Sistema de Gestion Atlas`)
- **Versión:** `1.0.0`
- **Entorno:** SonarQube `lts-community` + `sonarsource/sonar-scanner-cli` (ejecución local sobre `CodigoFuenteAtlas` montado en modo `:ro`).
- **Archivos fuente analizados:** 42 (`6,955` NCLOC)
- **Estado del Quality Gate:** `OK`

## Métricas principales (`measures.json`)
| Métrica | Valor |
| :--- | :--- |
| Líneas de código (NCLOC) | 6,955 |
| Archivos analizados | 42 |
| Bugs | 1 (`reliability_rating`: 3.0 / C) |
| Vulnerabilidades (reglas por defecto) | 0 (`security_rating`: 1.0 / A) |
| Security Hotspots | 4 |
| Code Smells | 22 (`sqale_rating`: 1.0 / A, deuda técnica: 112 min) |
| Densidad de duplicación | 17.5% (69 bloques duplicados) |

## Hallazgos clave (`issues.json` y `hotspots.json`)
1. **Bug (Major - `css:S4649`)**: [FRONTEND/src/index.css:6](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/FRONTEND/src/index.css#L6) — falta fuente genérica de respaldo (`sans-serif` en `:root` o regla analizada).
2. **Code Smell Crítico (`javascript:S3776`)**: [FRONTEND/src/pages/clientes/ClienteForm.jsx:61](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/FRONTEND/src/pages/clientes/ClienteForm.jsx#L61) — Complejidad cognitiva 28 (máximo permitido 15).
3. **Code Smell Mayor (`javascript:S2681`)**: [FRONTEND/src/pages/empresas/EmpresaForm.jsx:33](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/FRONTEND/src/pages/empresas/EmpresaForm.jsx#L33) — bloque condicional sin llaves (`if (!id) return; ;(async ...)`), riesgo de mantenimiento/error lógico.
4. **18 Code Smells Mayores (`javascript:S6478`)**: Definición de componentes dentro del render en tablas de [AuditoriaList.jsx](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/FRONTEND/src/pages/auditoria/AuditoriaList.jsx#L61), `ClientesTabList.jsx`, `ContratosTabList.jsx` y `UsuariosTabList.jsx`.
5. **Otros Code Smells**: Imports sin usar (`FormControlLabel`, `Switch` en `ClienteForm.jsx`), código comentado en [users.js:44](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/BACKEND/src/routes/users.js#L44) y comentario `TODO` en [AuthContext.jsx:43](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/FRONTEND/src/context/AuthContext.jsx#L43).
6. **4 Security Hotspots**:
   - **Medium** ([contracts.js:14-15](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/BACKEND/src/routes/contracts.js#L14-L15)): `multer.memoryStorage()` sin límite de tamaño de archivo (`content length limit`).
   - **Low** ([app.js:20](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/BACKEND/src/app.js#L20)): divulgación de tecnología (`X-Powered-By: Express`).
   - **Low** ([app.js:22](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/BACKEND/src/app.js#L22)): `app.use(cors())` sin lista blanca de orígenes.
7. **Duplicación elevada (17.5%)**: `getUserFromAuthHeader` y `JWT_SECRET` repetidos en 7 rutas de backend y configuración repetida de `MaterialReactTable` en las vistas de listado.

> **Observación importante**: Aunque SonarQube Community reporta `0` vulnerabilidades automáticas y Quality Gate `OK`, la revisión manual del código revela vulnerabilidades críticas (contraseñas en texto plano, ausencia de RBAC en backend, IDOR en endpoints sin token y secretos en `.env`) que las reglas sintácticas por defecto no detectan.
