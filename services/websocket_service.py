import socket
import threading
import base64
import hashlib
import json
import time

from decimal import Decimal

from models.movimiento_model import MovimientoModel


class WebSocketServer:

    GUID = '258EAFA5-E914-47DA-95CA-C5AB0DC85B11'

    # =================================================
    # INICIAR SERVIDOR
    # =================================================

    @staticmethod
    def start(host='0.0.0.0', port=8765):

        server = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        server.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1
        )

        server.bind((host, port))

        server.listen(5)

        print("================================")
        print("WEBSOCKET INICIADO")
        print(f"HOST: {host}")
        print(f"PORT: {port}")
        print("================================")

        while True:

            client, addr = server.accept()

            print(f'CLIENTE CONECTADO: {addr}')

            threading.Thread(
                target=WebSocketServer.handle_client,
                args=(client,)
            ).start()

    # =================================================
    # CLIENTE
    # =================================================

    @staticmethod
    def handle_client(client):

        try:

            request = client.recv(1024).decode()

            key = None

            for line in request.split('\r\n'):

                if 'Sec-WebSocket-Key' in line:

                    key = line.split(': ')[1]

            if not key:

                client.close()

                return

            # =========================================
            # HANDSHAKE
            # =========================================

            accept_key = base64.b64encode(

                hashlib.sha1(

                    (
                        key +
                        WebSocketServer.GUID
                    ).encode()

                ).digest()

            ).decode()

            response = (

                'HTTP/1.1 101 Switching Protocols\r\n'
                'Upgrade: websocket\r\n'
                'Connection: Upgrade\r\n'
                f'Sec-WebSocket-Accept: {accept_key}\r\n\r\n'
            )

            client.send(response.encode())

            print("HANDSHAKE EXITOSO")

            ultimo_id = -1

            # =========================================
            # LOOP
            # =========================================

            while True:

                movimiento = (
                    MovimientoModel.obtener_ultimo_movimiento()
                )

                if movimiento:

                    if (
                        movimiento['id_registro']
                        != ultimo_id
                    ):

                        ultimo_id = (
                            movimiento['id_registro']
                        )

                        # =============================
                        # CONVERTIR DATOS
                        # =============================

                        for key, value in movimiento.items():

                            # DATETIME
                            if hasattr(value, 'isoformat'):

                                movimiento[key] = (
                                    value.isoformat()
                                )

                            # DECIMAL
                            elif isinstance(value, Decimal):

                                movimiento[key] = (
                                    float(value)
                                )

                        # =============================
                        # JSON
                        # =============================

                        data = json.dumps({

                            "success": True,

                            "data": movimiento
                        })

                        # =============================
                        # ENVIAR
                        # =============================

                        WebSocketServer.send_message(
                            client,
                            data
                        )

                        print("MOVIMIENTO ENVIADO")

                time.sleep(1)

        except Exception as e:

            print(f'ERROR WEBSOCKET: {e}')

        finally:

            client.close()

            print("CLIENTE DESCONECTADO")

    # =================================================
    # ENVIAR MENSAJE
    # =================================================

    @staticmethod
    def send_message(client, message):

        encoded = message.encode()

        frame = bytearray()

        frame.append(129)

        length = len(encoded)

        if length <= 125:

            frame.append(length)

        elif length <= 65535:

            frame.append(126)

            frame.extend(
                length.to_bytes(2, 'big')
            )

        else:

            frame.append(127)

            frame.extend(
                length.to_bytes(8, 'big')
            )

        frame.extend(encoded)

        client.send(frame)