import json
import os
import time
from datetime import datetime, timezone
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = os.environ.get("ATLAS_URL", "http://localhost:3350")
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOTS_DIR = os.path.join(OUT_DIR, "screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)


def create_driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1440,900")
    return webdriver.Chrome(options=options)


def login(driver, wait, username, password):
    driver.get(f"{BASE_URL}/login")
    user_input = wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid='input-nombre-usuario']"))
    )
    pass_input = driver.find_element(By.CSS_SELECTOR, "[data-testid='input-password']")
    user_input.clear()
    user_input.send_keys(username)
    pass_input.clear()
    pass_input.send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "[data-testid='button-login']").click()
    wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid='link-nav-inicio']"))
    )


def logout(driver, wait):
    btn = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='button-layout-logout']"))
    )
    btn.click()
    wait.until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid='button-login']"))
    )


def run_suite():
    results = []
    driver = create_driver()
    wait = WebDriverWait(driver, 20)

    try:
        # ------------------------------------------------------------------
        # Flujo 1: Login valido (admin), carga de Dashboard y Logout
        # ------------------------------------------------------------------
        t0 = time.time()
        try:
            driver.get(f"{BASE_URL}/login")
            wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid='button-login']"))
            )
            driver.save_screenshot(os.path.join(SCREENSHOTS_DIR, "01_login.png"))

            login(driver, wait, "admin", "admin")
            welcome = wait.until(
                EC.visibility_of_element_located((By.XPATH, "//h4[contains(., 'Bienvenido')]"))
            )
            assert "admin" in welcome.text, f"Texto inesperado: {welcome.text}"
            # Verificar tarjetas de metricas
            for label in ["Usuarios de la Empresa", "Clientes Creados", "Vencen en 15 días", "Vencen en 30 días"]:
                wait.until(EC.visibility_of_element_located((By.XPATH, f"//*[contains(text(), '{label}')]")))

            driver.save_screenshot(os.path.join(SCREENSHOTS_DIR, "02_dashboard_home.png"))
            logout(driver, wait)

            results.append({
                "id": "Flujo 1",
                "nombre": "Login válido (admin), Dashboard (/home) y cierre de sesión",
                "estado": "PASS",
                "duracion_s": round(time.time() - t0, 2),
                "detalle": "Login exitoso, métricas renderizadas y logout correcto."
            })
        except Exception as exc:
            driver.save_screenshot(os.path.join(SCREENSHOTS_DIR, "02_flujo1_error.png"))
            results.append({
                "id": "Flujo 1",
                "nombre": "Login válido (admin), Dashboard (/home) y cierre de sesión",
                "estado": "FAIL",
                "duracion_s": round(time.time() - t0, 2),
                "detalle": str(exc)
            })

        # ------------------------------------------------------------------
        # Flujo 2: Navegacion por Clientes, Contratos, Auditoria y Usuarios
        # ------------------------------------------------------------------
        t0 = time.time()
        try:
            login(driver, wait, "admin", "admin")

            modulos = [
                ("link-nav-clientes", "Gestión de Clientes", "03_clientes.png"),
                ("link-nav-contratos", "Gestión de Contratos", "04_contratos.png"),
                ("link-nav-auditoría", "Auditoría", "05_auditoria.png"),
                ("link-nav-usuarios", "Gestión de Usuarios", "06_usuarios.png"),
            ]
            for testid, heading, shot in modulos:
                nav_link = wait.until(
                    EC.element_to_be_clickable((By.CSS_SELECTOR, f"[data-testid='{testid}']"))
                )
                nav_link.click()
                wait.until(
                    EC.visibility_of_element_located((By.XPATH, f"//h5[contains(., '{heading}')]"))
                )
                # Esperar a que exista tabla de material-react-table
                wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table")))
                driver.save_screenshot(os.path.join(SCREENSHOTS_DIR, shot))

            logout(driver, wait)
            results.append({
                "id": "Flujo 2",
                "nombre": "Navegación por Clientes, Contratos, Auditoría y Usuarios (solo lectura)",
                "estado": "PASS",
                "duracion_s": round(time.time() - t0, 2),
                "detalle": "Los 4 módulos renderizan encabezados y tablas sin errores."
            })
        except Exception as exc:
            driver.save_screenshot(os.path.join(SCREENSHOTS_DIR, "06_flujo2_error.png"))
            results.append({
                "id": "Flujo 2",
                "nombre": "Navegación por Clientes, Contratos, Auditoría y Usuarios (solo lectura)",
                "estado": "FAIL",
                "duracion_s": round(time.time() - t0, 2),
                "detalle": str(exc)
            })

        # ------------------------------------------------------------------
        # Flujo 3: Validacion de rol 'editor' y enlace 'Editar cuenta' (ERS RF-04)
        # ------------------------------------------------------------------
        t0 = time.time()
        step = "inicio"
        try:
            step = "clear localStorage & login editor"
            driver.get(f"{BASE_URL}/login")
            driver.execute_script("localStorage.clear();")
            login(driver, wait, "editor", "editor")
            step = "wait Bienvenido"
            wait.until(
                EC.visibility_of_element_located((By.XPATH, "//h4[contains(., 'Bienvenido')]"))
            )
            step = "check admin menu & role"
            admin_links = driver.find_elements(By.CSS_SELECTOR, "[data-testid='link-nav-usuarios']")
            role_in_storage = driver.execute_script("return localStorage.getItem('role');")

            step = "click editar cuenta"
            edit_btn = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "[data-testid='button-layout-editar-cuenta']"))
            )
            driver.execute_script("arguments[0].click();", edit_btn)
            step = "wait /editar URL"
            wait.until(EC.url_contains("/editar"))
            edit_url = driver.current_url
            driver.save_screenshot(os.path.join(SCREENSHOTS_DIR, "07_editor_defecto_rbac.png"))

            failures = []
            if len(admin_links) > 0 or role_in_storage == "administrador":
                failures.append(
                    f"Usuario 'editor' recibió rol '{role_in_storage}' y acceso al menú 'Usuarios'."
                )
            if "/usuarios/1/editar" in edit_url:
                failures.append(
                    f"'Editar cuenta' redirigió a '{edit_url}' (ID 1 = admin) en lugar del usuario autenticado (ID 2)."
                )

            if failures:
                raise AssertionError(" | ".join(failures))

            step = "logout"
            logout_btn = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "[data-testid='button-layout-logout']"))
            )
            driver.execute_script("arguments[0].click();", logout_btn)
            wait.until(
                EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-testid='button-login']"))
            )

            results.append({
                "id": "Flujo 3",
                "nombre": "Aislamiento de rol 'editor' y enlace 'Editar cuenta' (ERS RF-04)",
                "estado": "PASS",
                "duracion_s": round(time.time() - t0, 2),
                "detalle": "Rol editor restringido correctamente."
            })
        except Exception as exc:
            driver.save_screenshot(os.path.join(SCREENSHOTS_DIR, "07_flujo3_error.png"))
            results.append({
                "id": "Flujo 3",
                "nombre": "Aislamiento de rol 'editor' y enlace 'Editar cuenta' (ERS RF-04)",
                "estado": "FAIL",
                "duracion_s": round(time.time() - t0, 2),
                "detalle": f"[step={step}] {type(exc).__name__}: {exc} (url={driver.current_url})"
            })
    finally:
        driver.quit()

    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "base_url": BASE_URL,
        "total": len(results),
        "passed": sum(1 for r in results if r["estado"] == "PASS"),
        "failed": sum(1 for r in results if r["estado"] == "FAIL"),
        "resultados": results,
    }
    with open(os.path.join(OUT_DIR, "resultados_webdriver.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run_suite()
