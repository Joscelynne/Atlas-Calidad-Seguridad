# Estado de Pruebas Funcionales con Selenium IDE

## 1. Estado de la herramienta
* **Selenium IDE** requiere instalar la **extensión de navegador** en Google Chrome / Microsoft Edge / Firefox (o instalar `selenium-side-runner` + `chromedriver` para ejecución por línea de comandos).
* En este entorno local:
  * `Google Chrome.app` está instalado, pero **no está instalado `selenium-side-runner` ni `chromedriver`**, y no es posible interactuar con extensiones de navegador desde la CLI.
  * Por lo tanto, **la ejecución automática dentro de Selenium IDE queda pendiente** hasta que instales la extensión de Selenium IDE en Chrome o instales `selenium-side-runner`.

## 2. Suite funcional generada (lista para ejecutar)
Archivo: `atlas_flujos.side` (formato Selenium IDE v2.0, `baseUrl`: `http://localhost:3350`).

Incluye **2 recorridos funcionales de solo lectura** (no crean, editan ni eliminan registros):
1. **`Flujo 1 - Login, Dashboard y Cierre de Sesion`**:
   * Abre `/login`, ingresa credenciales `admin` / `admin` usando `[data-testid='input-nombre-usuario']`, `[data-testid='input-password']` y `[data-testid='button-login']`.
   * Espera la carga del dashboard (`/home`) considerando el retardo de 4 segundos del backend y valida el saludo `Bienvenido`.
   * Ejecuta cierre de sesión (`[data-testid='button-layout-logout']`) y valida retorno a `/login`.
2. **`Flujo 2 - Navegacion por Clientes, Contratos, Auditoria y Usuarios`**:
   * Inicia sesión como `admin`, navega por cada módulo del menú lateral (`link-nav-clientes`, `link-nav-contratos`, `link-nav-auditoría`, `link-nav-usuarios`), valida el renderizado de cada vista y cierra sesión.

## 3. Cómo ejecutarlo y registrar si pasa o falla
1. Instala la extensión **Selenium IDE** en Google Chrome.
2. Abre Selenium IDE → **Open an existing project** → selecciona `evidencias_pruebas/selenium_ide/atlas_flujos.side`.
3. Verifica que Atlas esté corriendo en `http://localhost:3350` y haz clic en **Run all tests**.
4. Exporta o guarda el resultado/captura de ejecución en esta misma carpeta (`evidencias_pruebas/selenium_ide/`).

> Nota: Si posteriormente agregas pruebas de edición de perfil desde el menú lateral o actualización parcial de usuario, se espera que **fallen** debido a dos defectos reales detectados en el código:
> - [Layout.jsx](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/FRONTEND/src/components/Layout.jsx#L44) usa `user?.id || 1` en lugar de `user?.usuarioId`.
> - [UsuarioForm.jsx](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/FRONTEND/src/pages/usuarios/UsuarioForm.jsx#L57-L83) envía `PUT` parcial a [users.js](file:///Users/joscelynne/Documents/github/Atlas/CodigoFuenteAtlas/BACKEND/src/routes/users.js#L97) que espera todos los campos obligatorios.
