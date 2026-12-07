# Pruebas GET de Autorización y Aislamiento Multi-Empresa (Solo Lectura)

- **Script:** [test_get_autorizacion.py](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/autorizacion/test_get_autorizacion.py)
- **Resultados JSON:** [resultados_get_autorizacion.json](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/autorizacion/resultados_get_autorizacion.json)
- **Objetivo:** Verificar en `http://localhost:4450` mediante solicitudes `GET` (sin modificar datos ni código) si el backend cumple con `RF-1`, `RF-2`, `RF-3`, `RF-4`, `RF-5`, `RF-6`, `NFR-SEG-4`, `NFR-SEG-6`, `NFR-SEG-8` y `NFR-SEG-9`.

**Totales:** 23 pruebas · **8 PASS** · **15 FAIL**

| ID | Contexto | Ruta (`GET`) | ERS | Resultado Esperado | Resultado Real | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `AUTH-01` | Sin token | `/clientes` | RF-4 / NFR-SEG-9 | `401` (No autorizado) | `401` (74 B) | **PASS** |
| `AUTH-02` | Sin token | `/contratos` | RF-5 / NFR-SEG-9 | `401` (No autorizado) | `401` (74 B) | **PASS** |
| `AUTH-03` | Sin token | `/usuarios` | RF-3 / NFR-SEG-9 | `401` (No autorizado) | `401` (74 B) | **PASS** |
| `AUTH-04` | Sin token | `/usuarios/1` | RF-3 / NFR-SEG-4 | `401` (No autorizado) | `200` (106 B — expone admin) | **FAIL** |
| `AUTH-05` | Sin token | `/contratos/1` | RF-5 / NFR-SEG-4 | `401` (No autorizado) | `200` (239 B — expone contrato) | **FAIL** |
| `AUTH-06` | Sin token | `/contratos/1/file` | RF-5.3 / NFR-SEG-4 | `401` (No autorizado) | `404` (sin documento; sin auth) | **FAIL** |
| `AUTH-07` | Sin token | `/empresas` | RF-2 / NFR-SEG-9 | `401` (No autorizado) | `200` (178 B — lista empresas) | **FAIL** |
| `AUTH-08` | Sin token | `/empresas/1` | RF-2 / NFR-SEG-4 | `401` (No autorizado) | `200` (176 B — expone empresa) | **FAIL** |
| `AUTH-09` | Sin token | `/roles` | RF-3 / NFR-SEG-9 | `401` (No autorizado) | `200` (66 B) | **FAIL** |
| `AUTH-10` | Sin token | `/empresa-usuarios/1` | RF-3 / NFR-SEG-4 | `401` (No autorizado) | `200` (97 B) | **FAIL** |
| `AUTH-11` | Sin token | `/auditoria` | RF-6.1 / NFR-SEG-6 | `401` (Logs protegidos) | `200` (1031 B — expone logs) | **FAIL** |
| `AUTH-12` | Token inválido | `/clientes` | NFR-SEG-9 | `401` (Token inválido) | `401` (74 B) | **PASS** |
| `RBAC-01` | Rol `editor` (emp. 1) | `/usuarios` | RF-3.2 / NFR-SEG-4 | `403` (Solo admin) | `200` (217 B) | **FAIL** |
| `RBAC-02` | Rol `editor` (emp. 1) | `/usuarios/1` | RF-3.2 / NFR-SEG-4 | `403` (No leer admin) | `200` (106 B) | **FAIL** |
| `RBAC-03` | Rol `editor` (emp. 1) | `/auditoria` | RF-6.1 / NFR-SEG-6 | `403` (Logs protegidos) | `200` (1031 B) | **FAIL** |
| `TENANT-01` | Otra empresa (`999`) | `/clientes` | RF-4.2 / NFR-SEG-8 | `200 []` (aislado) | `200` (`[]`, 2 B) | **PASS** |
| `TENANT-02` | Otra empresa (`999`) | `/contratos` | RF-5.1 / NFR-SEG-8 | `200 []` (aislado) | `200` (`[]`, 2 B) | **PASS** |
| `TENANT-03` | Otra empresa (`999`) | `/usuarios/1` | RF-3.3 / NFR-SEG-4 | `403/404` (bloqueado) | `200` (106 B — IDOR) | **FAIL** |
| `TENANT-04` | Otra empresa (`999`) | `/contratos/1` | RF-5 / NFR-SEG-4 | `403/404` (bloqueado) | `200` (239 B — IDOR) | **FAIL** |
| `TENANT-05` | Otra empresa (`999`) | `/empresas/1` | RF-2 / NFR-SEG-4 | `403/404` (bloqueado) | `200` (176 B — IDOR) | **FAIL** |
| `TENANT-06` | Otra empresa (`999`) | `/auditoria` | RF-6.1 / NFR-SEG-6 | `200 []` o `403` | `200` (1031 B — fuga logs) | **FAIL** |
| `ADMIN-01` | Rol `admin` (emp. 1) | `/clientes` | RF-4.2 | `200` con clientes emp. 1 | `200` (1881 B) | **PASS** |
| `ADMIN-02` | Rol `admin` (emp. 1) | `/contratos/1` | RF-5.1 | `200` detalle contrato 1 | `200` (239 B) | **PASS** |
