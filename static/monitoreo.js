const socket =
new WebSocket("ws://192.168.1.49:8765");

// =====================================
// OPEN
// =====================================

socket.onopen = () => {

document.getElementById(
'estadoWS'
).innerHTML = '🟢 CONECTADO';

};

// =====================================
// MESSAGE
// =====================================

socket.onmessage = (event) => {

const json =
JSON.parse(event.data);

if(json.data){

const movimiento =
json.data.nombre_movimiento;

document.getElementById(
'ultimoMovimiento'
).innerHTML = movimiento;

agregarHistorial(movimiento);

}

};

// =====================================
// CLOSE
// =====================================

socket.onclose = () => {

document.getElementById(
'estadoWS'
).innerHTML = '🔴 DESCONECTADO';

};

// =====================================
// HISTORIAL
// =====================================

function agregarHistorial(nombre){

const tabla =
document.getElementById(
'tablaMovimientos'
);

const fila =
document.createElement('tr');

const hora =
new Date().toLocaleTimeString();

fila.innerHTML = `

<td>${hora}</td>
<td>${nombre}</td>

`;

tabla.prepend(fila);

// SOLO 5

while(tabla.rows.length > 5){

tabla.deleteRow(5);

}

}