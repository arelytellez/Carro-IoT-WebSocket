from database.connection import Database

class ObstaculoModel:

    # ============================================
    # REGISTRAR OBSTACULO
    # ============================================

    @staticmethod
    def registrar_obstaculo(

        id_dispositivo,
        id_telemetria,
        nombre_estatus,
        distancia_cm,
        observaciones

    ):

        connection = Database.get_connection()

        try:

            with connection.cursor() as cursor:

                cursor.callproc(

                    'sp_registrar_obstaculo',

                    (
                        id_dispositivo,
                        id_telemetria,
                        nombre_estatus,
                        distancia_cm,
                        observaciones
                    )

                )

            connection.commit()

            return True

        finally:

            connection.close()

    # ============================================
    # OBTENER ULTIMO OBSTACULO
    # ============================================

    @staticmethod
    def obtener_ultimo_obstaculo():

        connection = Database.get_connection()

        try:

            with connection.cursor() as cursor:

                cursor.callproc(
                    'sp_obtener_ultimo_obstaculo'
                )

                result = cursor.fetchone()

                return result

        finally:

            connection.close()