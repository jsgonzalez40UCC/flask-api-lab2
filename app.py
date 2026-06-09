from flask import Flask, jsonify, request, render_template
from datetime import datetime, timezone
import platform, os

app = Flask(__name__)

# ── Datos de ejemplo ─────────────────────────────────────────────────────────

estudiante = {
    "nombre": "Juan Sebastian Gonzalez Castellanos",
    "codigo": "67001040",
    "universidad": "Universidad Católica de Colombia",
    "asignatura": "Arquitectura de Software",
    "corte": "Tercer Corte 2026"
}

cursos = [
    {"id": 1, "nombre": "Arquitectura de Software",   "creditos": 3, "semestre": 8},
    {"id": 2, "nombre": "Sistemas Distribuidos",       "creditos": 3, "semestre": 8},
    {"id": 3, "nombre": "Infraestructura TI",          "creditos": 3, "semestre": 7},
    {"id": 4, "nombre": "Desarrollo Web",              "creditos": 3, "semestre": 6},
]

notas = [
    {"curso_id": 1, "corte": 1, "nota": 4.2},
    {"curso_id": 1, "corte": 2, "nota": 3.8},
    {"curso_id": 2, "corte": 1, "nota": 4.5},
    {"curso_id": 2, "corte": 2, "nota": 4.0},
]

# ── Rutas API ─────────────────────────────────────────────────────────────────

@app.route("/api/estudiante", methods=["GET"])
def get_estudiante():
    """Retorna información del estudiante."""
    return jsonify({"status": "ok", "data": estudiante})


@app.route("/api/cursos", methods=["GET"])
def get_cursos():
    """Retorna la lista de cursos."""
    return jsonify({"status": "ok", "total": len(cursos), "data": cursos})


@app.route("/api/cursos/<int:curso_id>", methods=["GET"])
def get_curso(curso_id):
    """Retorna un curso por ID."""
    curso = next((c for c in cursos if c["id"] == curso_id), None)
    if curso is None:
        return jsonify({"status": "error", "mensaje": "Curso no encontrado"}), 404
    return jsonify({"status": "ok", "data": curso})


@app.route("/api/notas", methods=["GET"])
def get_notas():
    """Retorna todas las notas. Acepta ?curso_id=N para filtrar."""
    curso_id = request.args.get("curso_id", type=int)
    resultado = notas if curso_id is None else [n for n in notas if n["curso_id"] == curso_id]
    return jsonify({"status": "ok", "total": len(resultado), "data": resultado})


@app.route("/api/servidor", methods=["GET"])
def get_servidor():
    """Retorna información del servidor donde corre la app."""
    return jsonify({
        "status": "ok",
        "data": {
            "sistema_operativo": platform.system(),
            "version_os":        platform.release(),
            "hostname":          platform.node(),
            "python":            platform.python_version(),
            "timestamp":         datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "entorno":           os.getenv("FLASK_ENV", "development")
        }
    })


# ── Interfaz web ──────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")


# ── Arranque ──────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
