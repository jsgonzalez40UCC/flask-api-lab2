# API REST — Laboratorio 2 · Arquitectura de Software

API REST construida con Flask (Python 3) y desplegada en AWS EC2.  
Laboratorio 2 — Tercer Corte 2026 · Universidad Católica de Colombia.

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Interfaz web con explorador de endpoints |
| GET | `/api/estudiante` | Información del estudiante |
| GET | `/api/cursos` | Lista de cursos |
| GET | `/api/cursos/<id>` | Curso por ID |
| GET | `/api/notas` | Notas (acepta `?curso_id=N`) |
| GET | `/api/servidor` | Info del servidor donde corre la app |

## Correr localmente

```bash
pip3 install -r requirements.txt
python3 app.py
# http://localhost:5000
```

## Despliegue en AWS EC2

```bash
pip3 install -r requirements.txt
nohup python3 app.py > app.log 2>&1 &
```

La app escucha en `0.0.0.0:5000`.  
Asegurarse de tener el puerto 5000 abierto en el Security Group de la instancia.
