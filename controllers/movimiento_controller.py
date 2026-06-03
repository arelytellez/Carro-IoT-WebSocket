from flask import request, jsonify

from models.movimiento_model import MovimientoModel


class MovimientoController:

    # =============================================
    # ACTUALIZAR PARAMETRO
    # =============================================

    @staticmethod
    def actualizar_parametro():

        data = request.json

        MovimientoModel.actualizar_parametro(

            data['clave'],
            data['valor']
        )

        return jsonify({

            "success": True,

            "message": "Parametro actualizado"
        })

    # =============================================
    # OBTENER ULTIMO MOVIMIENTO
    # =============================================

    @staticmethod
    def obtener_ultimo_movimiento():

        result = MovimientoModel.obtener_ultimo_movimiento()

        return jsonify({

            "success": True,

            "data": result
        })

    # =============================================
    # REGISTRAR MOVIMIENTO
    # =============================================

    @staticmethod
    def registrar_movimiento():

        data = request.json

        MovimientoModel.registrar_movimiento(

            data['id_movimiento'],
            data['id_dispositivo'],
            data['id_telemetria'],
            data['origen']
        )

        return jsonify({

            "success": True,

            "message": "Movimiento registrado"
        })