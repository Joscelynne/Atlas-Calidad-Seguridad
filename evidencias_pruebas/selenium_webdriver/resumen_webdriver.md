# Reporte de Pruebas Funcionales Automatizadas — Selenium WebDriver

- **Herramienta:** Selenium WebDriver `4.54.0` (Python) + Google Chrome `158.0.8127.108` (`--headless=new`), sin necesidad de extensión de navegador.
- **Script:** [test_atlas_webdriver.py](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/selenium_webdriver/test_atlas_webdriver.py)
- **Resultados JSON:** [resultados_webdriver.json](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/selenium_webdriver/resultados_webdriver.json)
- **Dependencias:** [requirements.txt](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/selenium_webdriver/requirements.txt)

## Resumen de Ejecución (Desktop `1440x900`)

| Flujo | Descripción | ERS | Esperado | Real | Estado | Duración |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **Flujo 1** | Login válido (`admin`), Dashboard (`/home`) y cierre de sesión | RF-1.1, RF-1.2, RF-5.4 | Login exitoso, 4 tarjetas métricas visibles y retorno a `/login` tras logout | Cumplió (`01_login.png`, `02_dashboard_home.png`) | **PASS** | 8.92 s |
| **Flujo 2** | Navegación por Clientes, Contratos, Auditoría y Usuarios (solo lectura) | RF-3, RF-4.2, RF-5, RF-6.1 | Renderizado correcto de los 4 módulos con sus tablas | Cumplió (`03_clientes.png`, `04_contratos.png`, `05_auditoria.png`, `06_usuarios.png`) | **PASS** | 13.43 s |
| **Flujo 3** | Aislamiento de rol `editor` y enlace "Editar cuenta" | RF-3.2, RF-3.3, NFR-SEG-4 | `editor` sin acceso a menú `Usuarios` y redirigido a `/usuarios/2/editar` | `editor` aparece como `Administrador`, ve `Usuarios` y abre `/usuarios/1/editar` (`admin`) (`07_editor_defecto_rbac.png`) | **FAIL** | 8.54 s |

**Totales:** 3 recorridos ejecutados · **2 PASS** · **1 FAIL**

## Verificación Visual Responsiva (`375x812` móvil — NFR-COMPAT-2 / NFR-USAB-1)
- [08_mobile_login_375x812.png](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/selenium_webdriver/screenshots/08_mobile_login_375x812.png): el formulario usa `w-6/12` fijo, ocupando solo la mitad izquierda de la pantalla móvil.
- [09_mobile_home_375x812.png](file:///Users/joscelynne/Documents/github/Atlas/evidencias_pruebas/selenium_webdriver/screenshots/09_mobile_home_375x812.png): el `Drawer` permanente de `240px` ocupa ~64% del ancho móvil y recorta horizontalmente las 4 tarjetas métricas y los botones de acción rápida.

## Cómo re-ejecutarlo localmente
```bash
cd evidencias_pruebas/selenium_webdriver
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python test_atlas_webdriver.py
```
