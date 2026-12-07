import json
import os
import subprocess
import urllib.error
import urllib.request
from datetime import datetime, timezone

BASE_API = "http://localhost:4450"
OUT_DIR = os.path.dirname(os.path.abspath(__file__))


def sign_token(payload: dict) -> str:
    js = (
        "const jwt=require('jsonwebtoken');"
        f"console.log(jwt.sign({json.dumps(payload)}, process.env.JWT_SECRET, {{expiresIn:'15m'}}));"
    )
    out = subprocess.check_output(
        ["docker", "exec", "atlas-backend", "node", "-e", js],
        text=True,
    )
    return out.strip()


def http_get(path: str, token: str | None = None):
    req = urllib.request.Request(f"{BASE_API}{path}", method="GET")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = resp.read()
            return resp.status, len(body), body[:200].decode("utf-8", errors="replace")
    except urllib.error.HTTPError as err:
        body = err.read()
        return err.code, len(body), body[:200].decode("utf-8", errors="replace")


def main():
    token_admin = sign_token(
        {"usuarioId": 1, "nombreUsuario": "admin", "empresaUsuarioId": 1, "empresaId": 1}
    )
    token_editor = sign_token(
        {"usuarioId": 2, "nombreUsuario": "editor", "empresaUsuarioId": 2, "empresaId": 1}
    )
    token_otra_empresa = sign_token(
        {"usuarioId": 999, "nombreUsuario": "externo", "empresaUsuarioId": 999, "empresaId": 999}
    )

    casos = [
        # 1. Sin autenticacion
        ("AUTH-01", "Sin token", "/clientes", None, "401 (No autorizado)", "RF-4 / NFR-SEG-9"),
        ("AUTH-02", "Sin token", "/contratos", None, "401 (No autorizado)", "RF-5 / NFR-SEG-9"),
        ("AUTH-03", "Sin token", "/usuarios", None, "401 (No autorizado)", "RF-3 / NFR-SEG-9"),
        ("AUTH-04", "Sin token", "/usuarios/1", None, "401 (No autorizado)", "RF-3 / NFR-SEG-4"),
        ("AUTH-05", "Sin token", "/contratos/1", None, "401 (No autorizado)", "RF-5 / NFR-SEG-4"),
        ("AUTH-06", "Sin token", "/contratos/1/file", None, "401 (No autorizado)", "RF-5.3 / NFR-SEG-4"),
        ("AUTH-07", "Sin token", "/empresas", None, "401 (No autorizado)", "RF-2 / NFR-SEG-9"),
        ("AUTH-08", "Sin token", "/empresas/1", None, "401 (No autorizado)", "RF-2 / NFR-SEG-4"),
        ("AUTH-09", "Sin token", "/roles", None, "401 (No autorizado)", "RF-3 / NFR-SEG-9"),
        ("AUTH-10", "Sin token", "/empresa-usuarios/1", None, "401 (No autorizado)", "RF-3 / NFR-SEG-4"),
        ("AUTH-11", "Sin token", "/auditoria", None, "401 (Logs protegidos)", "RF-6.1 / NFR-SEG-6"),
        # 2. Con token invalido
        ("AUTH-12", "Token inválido", "/clientes", "token.invalido.123", "401 (Token inválido)", "NFR-SEG-9"),
        # 3. Rol editor (solo lectura segun RF-3.2 / NFR-SEG-4)
        ("RBAC-01", "Rol editor (empresa 1)", "/usuarios", token_editor, "403 (Gestión usuarios solo admin)", "RF-3.2 / NFR-SEG-4"),
        ("RBAC-02", "Rol editor (empresa 1)", "/usuarios/1", token_editor, "403 (No debe leer cuenta admin)", "RF-3.2 / NFR-SEG-4"),
        ("RBAC-03", "Rol editor (empresa 1)", "/auditoria", token_editor, "403 (Auditoría restringida o filtrada)", "RF-6.1 / NFR-SEG-6"),
        # 4. Aislamiento multi-empresa (cross-tenant)
        ("TENANT-01", "Otra empresa (empresaId=999)", "/clientes", token_otra_empresa, "200 [] (sin datos de empresa 1)", "RF-4.2 / NFR-SEG-8"),
        ("TENANT-02", "Otra empresa (empresaId=999)", "/contratos", token_otra_empresa, "200 [] (sin datos de empresa 1)", "RF-5.1 / NFR-SEG-8"),
        ("TENANT-03", "Otra empresa (empresaId=999)", "/usuarios/1", token_otra_empresa, "403/404 (bloqueado por empresa)", "RF-3.3 / NFR-SEG-4"),
        ("TENANT-04", "Otra empresa (empresaId=999)", "/contratos/1", token_otra_empresa, "403/404 (bloqueado por empresa)", "RF-5 / NFR-SEG-4"),
        ("TENANT-05", "Otra empresa (empresaId=999)", "/empresas/1", token_otra_empresa, "403/404 (bloqueado por empresa)", "RF-2 / NFR-SEG-4"),
        ("TENANT-06", "Otra empresa (empresaId=999)", "/auditoria", token_otra_empresa, "200 [] o 403 (aislado por empresa)", "RF-6.1 / NFR-SEG-6"),
        # 5. Baseline admin legitimo
        ("ADMIN-01", "Rol admin (empresa 1)", "/clientes", token_admin, "200 con clientes de empresa 1", "RF-4.2"),
        ("ADMIN-02", "Rol admin (empresa 1)", "/contratos/1", token_admin, "200 con detalle contrato 1", "RF-5.1"),
    ]

    resultados = []
    for cid, contexto, path, tok, esperado, ers in casos:
        status, size, preview = http_get(path, tok)
        # Evaluar cumplimiento respecto al esperado
        cumple = True
        if esperado.startswith("401") and status != 401:
            cumple = False
        elif esperado.startswith("403/404") and status not in (403, 404):
            cumple = False
        elif esperado.startswith("403") and status != 403:
            cumple = False
        elif esperado.startswith("200 [] o 403") and not (status == 403 or preview.strip() == "[]"):
            cumple = False
        elif esperado.startswith("200 []") and not (status == 200 and preview.strip() == "[]"):
            cumple = False
        elif esperado.startswith("200 con") and status != 200:
            cumple = False

        resultados.append({
            "id": cid,
            "contexto": contexto,
            "metodo": "GET",
            "ruta": path,
            "ers": ers,
            "esperado": esperado,
            "real_status": status,
            "bytes": size,
            "cumple": cumple,
            "muestra_respuesta": preview.replace("\n", " "),
        })

    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "base_api": BASE_API,
        "total": len(resultados),
        "cumplen": sum(1 for r in resultados if r["cumple"]),
        "fallan": sum(1 for r in resultados if not r["cumple"]),
        "resultados": resultados,
    }
    out_json = os.path.join(OUT_DIR, "resultados_get_autorizacion.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print(json.dumps({"total": report["total"], "cumplen": report["cumplen"], "fallan": report["fallan"]}, indent=2))


if __name__ == "__main__":
    main()
