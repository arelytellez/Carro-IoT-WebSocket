const API_URL =
"http://192.168.137.1:5000/api/movimiento";

const socket =
//new WebSocket("ws://192.168.1.49:8765");
new WebSocket("ws://192.168.137.1:8765");
// =========================================
// WEBSOCKET OBSTACULOS
// =========================================

const socketObstaculo =
new WebSocket("ws://192.168.137.1.145:8766");

// =========================================
// MENSAJES OBSTACULOS
// =========================================

socketObstaculo.onmessage = (event) => {

const json = JSON.parse(event.data);

console.log("OBSTACULO:", json);

if(json.data){

document.getElementById(
"obstaculo"
).innerHTML =

"🚧 " +
json.data.distancia_cm +
" cm";

}

};

// =====================================================
// WS OPEN
// =====================================================

socket.onopen = () => {

document.getElementById("estadoWS")
.innerHTML = "🟢 CONECTADO";

};

// =====================================================
// WS MESSAGE
// =====================================================

socket.onmessage = (event) => {

const json =
JSON.parse(event.data);

console.log(json);

if(json.data){

const movimiento =
json.data.nombre_movimiento;

document.getElementById(
"ultimoMovimiento"
).innerHTML = movimiento;

agregarHistorial(movimiento);

}

};

// =====================================================
// WS CLOSE
// =====================================================

socket.onclose = () => {

document.getElementById("estadoWS")
.innerHTML = "🔴 DESCONECTADO";

};

// =====================================================
// HISTORIAL
// =====================================================

function agregarHistorial(nombre){

const tabla =
document.getElementById(
"tablaMovimientos"
);

// =====================================
// CREAR FILA
// =====================================

const fila =
document.createElement("tr");

const hora =
new Date().toLocaleTimeString();

fila.innerHTML = `

<td>${hora}</td>
<td>${nombre}</td>

`;

// =====================================
// AGREGAR AL INICIO
// =====================================

tabla.prepend(fila);

// =====================================
// SOLO 5 REGISTROS
// =====================================

while(tabla.rows.length > 5){

tabla.deleteRow(5);

}

}

// =====================================================
// ENVIAR MOVIMIENTO
// =====================================================

async function enviarMovimiento(idMovimiento){

    console.log("BOTON:", idMovimiento);
const body = {

id_movimiento:idMovimiento,
id_dispositivo:1,
id_telemetria:1,
origen:"WEB"

};

await fetch(API_URL,{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify(body)

});

}

// =========================================
// GUARDAR PARAMETRO
// =========================================

async function guardarParametro(){

const clave = document.getElementById(
'claveParametro'
).value;

const valor = document.getElementById(
'valorParametro'
).value;

// =====================================
// FETCH API
// =====================================

const response = await fetch(

'http://192.168.1.49:5000/api/parametro',

{

method:'PUT',

headers:{
'Content-Type':'application/json'
},

body: JSON.stringify({

clave: clave,
valor: valor

})

}

);

// =====================================
// RESPUESTA
// =====================================

const data = await response.json();

// =====================================
// MENSAJE
// =====================================

document.getElementById(
'mensajeParametro'
).innerHTML = data.message;

}

// =====================================
// DEMO SECUENCIAS
// =====================================

let secuencia = [];

// =====================================
// AGREGAR SECUENCIA
// =====================================

function agregarSecuencia(id){

secuencia.push(id);

document.getElementById(
'listaSecuencia'
).innerHTML = secuencia.join(' ➜ ');

}

// =====================================
// LIMPIAR
// =====================================

function limpiarDemo(){

secuencia = [];

document.getElementById(
'listaSecuencia'
).innerHTML = 'Sin movimientos';

}

// =====================================
// EJECUTAR DEMO
// =====================================

async function ejecutarDemo(){

const repeticiones = parseInt(

document.getElementById(
'repeticiones'
).value

);

for(let r = 0; r < repeticiones; r++){

for(let movimiento of secuencia){

await enviarMovimiento(
movimiento
);

await esperar(2000);

}

}

alert(
'DEMO FINALIZADO'
);

}

// =====================================
// ESPERAR
// =====================================

function esperar(ms){

return new Promise(resolve =>

setTimeout(resolve, ms)

);

}