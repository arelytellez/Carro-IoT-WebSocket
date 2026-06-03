# 🚗 Sistema de Control para Carro IoT basado en ESP8266, Flask y WebSocket

## 📖 Descripción General

Este proyecto consiste en el desarrollo de un sistema IoT para el control de un carro robótico utilizando una placa ESP8266 (Wemos D1 R1), comunicación en tiempo real mediante WebSocket, una API REST desarrollada en Python con Flask y una base de datos MySQL para el almacenamiento y consulta de movimientos, parámetros y eventos de detección de obstáculos.

El sistema permite registrar movimientos desde una aplicación cliente, almacenarlos en una base de datos y transmitirlos en tiempo real hacia el vehículo mediante WebSocket. Adicionalmente, el vehículo cuenta con un sensor ultrasónico que le permite detectar obstáculos y ejecutar acciones de seguridad para evitar colisiones.

---

# 👩‍💻 Autora

**Arely Téllez Salas**

Proyecto académico desarrollado como parte de las asignaturas relacionadas con:

* Internet de las Cosas (IoT)
* Sistemas Distribuidos
* Desarrollo de APIs
* Bases de Datos
* Redes de Computadoras

---

# 🎯 Objetivos del Proyecto

* Implementar comunicación en tiempo real entre un servidor y un dispositivo IoT.
* Utilizar procedimientos almacenados para la gestión de movimientos y parámetros.
* Controlar un vehículo robótico mediante comandos enviados desde una base de datos.
* Implementar detección de obstáculos utilizando sensores ultrasónicos.
* Aplicar arquitectura Modelo-Controlador (MVC).
* Integrar tecnologías de software y hardware en un entorno IoT.

---

# 🏗 Arquitectura General

```text
                 ┌────────────────────┐
                 │     Cliente Web     │
                 │ Thunder / FrontEnd  │
                 └─────────┬───────────┘
                           │
                           │ HTTP REST
                           ▼
                 ┌────────────────────┐
                 │     Flask API      │
                 │       Python       │
                 └─────────┬───────────┘
                           │
                           │ MySQL
                           ▼
                 ┌────────────────────┐
                 │    Base de Datos   │
                 │       MySQL        │
                 └─────────┬───────────┘
                           │
                           │ WebSocket
                           ▼
                 ┌────────────────────┐
                 │      ESP8266       │
                 │   Wemos D1 R1      │
                 └─────────┬───────────┘
                           │
           ┌───────────────┴───────────────┐
           ▼                               ▼
   Driver L9110S                    HC-SR04
     Motores                    Sensor Ultrasónico
```

---

# ⚙️ Tecnologías Utilizadas

## Backend

* Python 3.11
* Flask
* PyMySQL
* WebSocket (implementación propia mediante sockets)
* Arquitectura MVC

## Base de Datos

* MySQL
* Procedimientos Almacenados

## Hardware

* ESP8266 Wemos D1 R1
* Driver L9110S
* Sensor Ultrasónico HC-SR04
* Motores DC

## Herramientas

* Visual Studio Code
* Arduino IDE
* Thunder Client
* GitHub

---

# 📂 Estructura del Proyecto

```text
api_carro_iot/
│
├── app.py
├── config.py
│
├── controllers/
│   ├── movimiento_controller.py
│   └── obstaculo_controller.py
│
├── models/
│   ├── movimiento_model.py
│   └── obstaculo_model.py
│
├── routes/
│   ├── movimiento_routes.py
│   └── obstaculo_routes.py
│
├── services/
│   ├── websocket_service.py
│   └── websocket_obstaculo_service.py
│
├── database/
│   └── connection.py
│
└── requirements.txt
```

---

# 🗄 Base de Datos

El sistema utiliza procedimientos almacenados para encapsular la lógica de acceso a datos.


# 🌐 API REST

## Registrar Movimiento

### Endpoint

```http
POST /api/movimiento
```

### Ejemplo

```json
{
  "id_movimiento": 1,
  "id_dispositivo": 1,
  "id_telemetria": 1,
  "origen": "WEB"
}
```

---

## Actualizar Parámetro

### Endpoint

```http
PUT /api/parametro
```

### Ejemplo

```json
{
  "clave": "VELOCIDAD",
  "valor": 200
}
```

---

## Registrar Obstáculo

### Endpoint

```http
POST /api/obstaculo
```

### Ejemplo

```json
{
  "id_dispositivo": 1,
  "distancia": 15
}
```

---

# 📡 Comunicación WebSocket

## Movimientos

```text
ws://IP_SERVIDOR:8765
```

Ejemplo:

```text
ws://192.168.137.251:8765
```

Permite enviar movimientos en tiempo real al vehículo.

---

## Obstáculos

```text
ws://IP_SERVIDOR:8766
```

Permite recibir información sobre obstáculos detectados.

---

# 🤖 Funcionamiento del Carro IoT

1. El ESP8266 se conecta a la red WiFi configurada.
2. Se establece conexión con el servidor WebSocket.
3. El servidor consulta constantemente el último movimiento registrado.
4. Cuando se detecta un nuevo movimiento:

   * Se envía al ESP8266.
   * El ESP8266 interpreta los parámetros recibidos.
   * Los motores ejecutan la acción correspondiente.
5. Si el sensor ultrasónico detecta un obstáculo:

   * El vehículo se detiene inmediatamente.
   * Realiza un giro de aproximadamente 90°.
   * Verifica nuevamente la existencia de obstáculos.
   * Registra el evento en la base de datos.
6. El vehículo permanece detenido hasta recibir un nuevo movimiento.

---

# 🔌 Conexiones de Hardware

## Driver L9110S

| ESP8266 | Función |
| ------- | ------- |
| D5      | IN_1    |
| D4      | IN_2    |
| D7      | IN_3    |
| D6      | IN_4    |

---

## Sensor HC-SR04

| ESP8266 | Función |
| ------- | ------- |
| D1      | TRIG    |
| D0      | ECHO    |

---

# 🚨 Consideraciones Importantes

## Funcionamiento Local

Actualmente el sistema funciona únicamente dentro de una red local (LAN).

Por lo tanto:

* El servidor Flask debe estar encendido.
* El servidor WebSocket debe estar ejecutándose.
* El ESP8266 y la computadora deben estar conectados a la misma red.

---

## Cambio de Red

Cada vez que se cambie de red WiFi será necesario actualizar las direcciones IP utilizadas en el proyecto.

### Arduino

Modificar:

```cpp
const char* WS_HOST = "IP_DEL_SERVIDOR";
```

Ejemplo:

```cpp
const char* WS_HOST = "192.168.137.251";
```

---

### FrontEnd o Archivos JavaScript

Actualizar las rutas:

```javascript
http://IP_SERVIDOR:5000
```

y

```javascript
ws://IP_SERVIDOR:8765
```

---

### API Flask

Verificar la nueva IP mediante:

```bash
ipconfig
```

Utilizar la dirección IPv4 correspondiente a la red activa.

---

# 🚀 Ejecución

## Instalar dependencias

```bash
pip install -r requirements.txt
```

## Ejecutar API

```bash
python app.py
```

Salida esperada:

```text
WEBSOCKET INICIADO
HOST: 0.0.0.0
PORT: 8765

Running on http://0.0.0.0:5000
```

---

# 📚 Aprendizajes Obtenidos

Durante el desarrollo de este proyecto se aplicaron conocimientos relacionados con:

* Desarrollo Backend con Python.
* Arquitectura MVC.
* Comunicación Cliente-Servidor.
* WebSockets.
* Programación de Microcontroladores.
* Sensores Ultrasónicos.
* Redes Locales.
* Internet de las Cosas.
* Bases de Datos Relacionales.
* Procedimientos Almacenados.


# 👩‍💻 Desarrollado por

**Arely Téllez Salas**

Ingeniería en Tecnologías de la Información y Comunicaciones (ITIC)


