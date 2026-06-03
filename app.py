from flask import Flask
from flask import render_template

from flask_cors import CORS

from routes.movimiento_routes import movimiento_bp
from routes.obstaculo_routes import obstaculo_bp

from services.websocket_service import WebSocketServer
from services.websocket_obstaculo_service import WebSocketObstaculoServer

import threading

app = Flask(__name__)

CORS(app)

# =====================================================
# BLUEPRINTS
# =====================================================

app.register_blueprint(movimiento_bp)
app.register_blueprint(obstaculo_bp)

# =====================================================
# HOME WEB
# =====================================================

@app.route('/')
def home():

    return render_template('index.html')

# =====================================================
# MONITOREO
# =====================================================

@app.route('/monitoreo')
def monitoreo():

    return render_template('monitoreo.html')

# =====================================================
# MAIN
# =====================================================

if __name__ == '__main__':

    # =========================
    # WEBSOCKET MOVIMIENTOS
    # =========================

    websocket_thread = threading.Thread(
        target=WebSocketServer.start
    )

    websocket_thread.daemon = True
    websocket_thread.start()

    # =========================
    # WEBSOCKET OBSTACULOS
    # =========================

    websocket_obstaculo_thread = threading.Thread(
        target=WebSocketObstaculoServer.start
    )

    websocket_obstaculo_thread.daemon = True
    websocket_obstaculo_thread.start()

    # =========================
    # FLASK
    # =========================

    app.run(
        host='0.0.0.0',
        port=5000,
        debug=False
    )
