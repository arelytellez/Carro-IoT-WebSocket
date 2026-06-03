import socket
import threading
import base64
import hashlib
import json
import time

from decimal import Decimal

from models.obstaculo_model import ObstaculoModel


class WebSocketObstaculoServer:

    GUID = '258EAFA5-E914-47DA-95CA-C5AB0DC85B11'

    @staticmethod
    def start(host='0.0.0.0', port=8766):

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

        print("===================================")
        print("WEBSOCKET OBSTACULOS")
        print(f"HOST: {host}")
        print(f"PORT: {port}")
        print("===================================")

        while True:

            client, addr = server.accept()

            print(f'CLIENTE WS OBSTACULO: {addr}')

            threading.Thread(
                target=WebSocketObstaculoServer.handle_client,
                args=(client,)
            ).start()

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

            accept_key = base64.b64encode(

                hashlib.sha1(
                    (key + WebSocketObstaculoServer.GUID).encode()
                ).digest()

            ).decode()

            response = (

                'HTTP/1.1 101 Switching Protocols\r\n'
                'Upgrade: websocket\r\n'
                'Connection: Upgrade\r\n'
                f'Sec-WebSocket-Accept: {accept_key}\r\n\r\n'
            )

            client.send(response.encode())

            print("HANDSHAKE WS OBSTACULO")

            ultimo_id = -1

            while True:

                obstaculo = (
                    ObstaculoModel.obtener_ultimo_obstaculo()
                )

                if obstaculo:

                    if (
                        obstaculo['id_obstaculo']
                        != ultimo_id
                    ):

                        ultimo_id = (
                            obstaculo['id_obstaculo']
                        )

                        for key, value in obstaculo.items():

                            if hasattr(value, 'isoformat'):

                                obstaculo[key] = (
                                    value.isoformat()
                                )

                            elif isinstance(value, Decimal):

                                obstaculo[key] = (
                                    float(value)
                                )

                        data = json.dumps({

                            "success": True,
                            "data": obstaculo

                        })

                        WebSocketObstaculoServer.send_message(
                            client,
                            data
                        )

                        print(
                            "OBSTACULO ENVIADO"
                        )

                time.sleep(1)

        except Exception as e:

            print(f'ERROR WS OBSTACULO: {e}')

        finally:

            client.close()

            print("CLIENTE WS DESCONECTADO")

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