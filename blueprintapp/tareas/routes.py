from flask import Blueprint
from flask import render_template_string
from flask import request
from flask import redirect

bp_tarea = Blueprint(
    'bp_tarea',
    __name__
)

tareas = []

@bp_tarea.route('/')
def index():

    html = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Gestión de Tareas</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" rel="stylesheet">
    
    <style>
        body {
            background-color: #f8f9fa;
        }
        .table-light-custom {
            background-color: #fdfdfd;
            border-bottom: 2px solid #f1f1f4;
        }
        .table-light-custom th {
            font-weight: 600;
            color: #6c757d !important;
            font-size: 0.8rem;
        }
        .header-badge {
            font-size: 0.78rem;
            font-weight: 600;
        }
        .bg-light-focus:focus {
            background-color: #fff !important;
            border-color: #86b7fe !important;
            box-shadow: 0 0 0 0.25rem rgba(13, 110, 253, 0.25) !important;
        }
        .input-group:focus-within .input-group-text {
            border-color: #86b7fe !important;
            background-color: #fff !important;
        }
        .table-hover tbody tr:hover {
            background-color: rgba(248, 249, 250, 0.75);
        }
    </style>
</head>
<body class="py-5">

<div class="container">
    <div class="row justify-content-center">
        <div class="col-lg-10">
            
            <div class="card border-0 shadow-sm rounded-3 bg-white p-4 p-md-5">
                
                <div class="d-flex align-items-center mb-4">
                    <div class="bg-success-subtle text-success p-3 rounded-3 me-3 d-flex align-items-center justify-content-center" style="width: 50px; height: 50px;">
                        <i class="fa-solid fa-list-check fa-lg"></i>
                    </div>
                    <div>
                        <h2 class="fw-bold text-dark mb-0">GESTIÓN DE TAREAS</h2>
                        <p class="text-muted small mb-0">Monitorea y organiza el flujo de trabajo activo.</p>
                    </div>
                </div>

                <hr class="text-muted opacity-25 mb-4">

                <form action="/tareas/agregar" method="POST" class="mb-5">
                    <div class="row g-3 align-items-center">
                        <div class="col-md-7 col-lg-8">
                            <div class="input-group">
                                <span class="input-group-text bg-light border-end-0 text-muted">
                                    <i class="fa-solid fa-pen-to-square"></i>
                                </span>
                                <input 
                                    type="text"
                                    name="tarea"
                                    placeholder="Escribe una nueva tarea..."
                                    class="form-control border-start-0 ps-0 bg-light-focus"
                                    required
                                >
                            </div>
                        </div>
                        <div class="col-md-5 col-lg-4 d-flex gap-2">
                            <button class="btn btn-success w-100 fw-semibold d-inline-flex align-items-center justify-content-center gap-2 shadow-sm">
                                <i class="fa-solid fa-plus"></i> Nueva Tarea
                            </button>
                            <a href="/" class="btn btn-outline-secondary px-3 d-inline-flex align-items-center justify-content-center" title="Volver al Menú">
                                <i class="fa-solid fa-arrow-left"></i>
                            </a>
                        </div>
                    </div>
                </form>

                <div class="table-responsive">
                    <table class="table table-hover align-middle mb-0">
                        <thead class="table-light-custom text-secondary small text-uppercase tracking-wider">
                            <tr>
                                <th scope="col" class="ps-3" style="width: 100px;">ID</th>
                                <th scope="col">Tarea / Descripción</th>
                                <th scope="col" style="width: 160px;">Estado</th>
                            </tr>
                        </thead>
                        <tbody class="border-top-0">
"""

    if not tareas:
        html += """
                            <tr>
                                <td colspan="3" class="text-center py-5 text-muted">
                                    <i class="fa-solid fa-folder-open fa-2x mb-3 text-opacity-25 text-secondary"></i>
                                    <p class="mb-0 fw-medium">No hay tareas pendientes registradas.</p>
                                </td>
                            </tr>
        """
    else:
        for i, tarea in enumerate(tareas, start=1):
            html += f"""
                            <tr>
                                <td class="ps-3 text-muted fw-medium">#{i}</td>
                                <td class="text-dark fw-medium">{tarea}</td>
                                <td>
                                    <span class="badge bg-warning-subtle text-warning-emphasis border border-warning-subtle px-2.5 py-2 rounded-2 d-inline-flex align-items-center gap-1.5 header-badge">
                                        <i class="fa-solid fa-circle-dot fs-6"></i> Pendiente
                                    </span>
                                </td>
                            </tr>
            """

    html += """
                        </tbody>
                    </table>
                </div>

            </div> </div>
    </div>
</div>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""

    return render_template_string(html)


@bp_tarea.route('/agregar', methods=['POST'])
def agregar():

    tarea = request.form['tarea']

    tareas.append(tarea)

    return redirect('/tareas')