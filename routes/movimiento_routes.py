from flask import Blueprint

from controllers.movimiento_controller import MovimientoController

# ============================================
# BLUEPRINT
# ============================================

movimiento_bp = Blueprint(
    'movimiento_bp',
    __name__
)

# ============================================
# ACTUALIZAR PARAMETRO
# ============================================

@movimiento_bp.route(
    '/api/parametro',
    methods=['PUT']
)
def actualizar_parametro():

    return MovimientoController.actualizar_parametro()

# ============================================
# OBTENER ULTIMO MOVIMIENTO
# ============================================

@movimiento_bp.route(
    '/api/movimiento/ultimo',
    methods=['GET']
)
def obtener_ultimo_movimiento():

    return MovimientoController.obtener_ultimo_movimiento()

# ============================================
# REGISTRAR MOVIMIENTO
# ============================================

@movimiento_bp.route(
    '/api/movimiento',
    methods=['POST']
)
def registrar_movimiento():

    return MovimientoController.registrar_movimiento()