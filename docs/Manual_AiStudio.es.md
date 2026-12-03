



# AiStudio

Módulo para trabajar con la API de Ai Studio Rocketbot

*Read this in other languages: [English](Manual_AiStudio.md), [Português](Manual_AiStudio.pr.md), [Español](Manual_AiStudio.es.md)*

![banner](imgs/Banner_AiStudio.png)
## Como instalar este módulo

Para instalar el módulo en Rocketbot Studio, se puede hacer de dos formas:
1. Manual: __Descargar__ el archivo .zip y descomprimirlo en la carpeta modules. El nombre de la carpeta debe ser el mismo al del módulo y dentro debe tener los siguientes archivos y carpetas: \__init__.py, package.json, docs, example y libs. Si tiene abierta la aplicación, refresca el navegador para poder utilizar el nuevo modulo.
2. Automática: Al ingresar a Rocketbot Studio sobre el margen derecho encontrara la sección de **Addons**, seleccionar **Install Mods**, buscar el modulo deseado y presionar install.


## Descripción de los comandos

### Iniciar Sesión

Inicia sesión en Ai Studio
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|API Key|API Key generada en Ai Studio.|eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.ey...|
|Servidor|Servidor de Ai Studio a utilizar.|PROD|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|Variable|

### Obtener tasks

Obtiene las tasks del usuario
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Asignar resultado a variable|Variable donde se almacenará el resultado.|Variable|

### Ejecutar task

Ejecuta una task del usuario
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Task ID|ID de la task a ejecutar.|d0877abb7789b897e0b0|
|Modo de ejecución|Modo de ejecución de la task. Wait for response espera a que la task termine y devuelve el resultado. Run in background ejecuta la task en segundo plano y no espera a que termine.|WAIT|
|Fecha de inicio (EMAIL task)|Fecha de inicio desde la cual se buscarán los correos electrónicos. Obligatorio en caso de que la task sea de tipo EMAIL.|30/10/2021|
|Fecha de fin (EMAIL task)|Fecha de fin hasta la cual se buscarán los correos electrónicos. Obligatorio en caso de que la task sea de tipo EMAIL.|30/10/2021|
|Texto (tareas tipo text)|Texto a enviar para procesamiento AiStudio.|Lorem ipsum dolor sit amet consectetur adipiscing elit lacinia varius, facilisi venenatis ornare mattis eget nisl curae integer montes molestie, lectus felis ultricies tempor neque mauris nam aptent.|
|Archivo de entrada|Archivo que se enviará a la task. Requerido en caso de que la task lo necesite.|Archivo|
|Tiempo para conectar (seg)|Segundos máximos para establecer la conexión con AiStudio. Por defecto 30.|30|
|Tiempo máximo de respuesta (seg)|Segundos máximos de espera de la respuesta de la task. Por defecto 300 (5 min). Si se supera, el comando lanza un error.|300|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|Variable|
|Retornar JSON detallado|Si se marca, en lugar del resultado/False se asigna a la variable un JSON con el formato {status, status_code, message, reason}.||

#### Migración: activar "Retornar JSON detallado"

Si el checkbox queda desmarcado, no cambia nada. Al marcarlo, la variable **nunca vale `False`**: siempre trae un JSON `{status, status_code, message, reason}`. Antes de marcarlo:

1. **Buscá dónde se usa la variable del resultado** (condiciones, otros comandos, logs, mails, archivos).
2. **Cambiá las condiciones que comparan con `False`/`True`**: `{resultado} == False` pasa a ser `{resultado}['status'] == False`. Si no, la condición nunca se cumple.
3. **Cambiá dónde lees los datos de la task**: ahora están dentro de `message`. `{resultado}['data']` pasa a ser `{resultado}['message']['data']`.
4. **El manejo de errores sigue igual**: si la task falla, el comando sigue lanzando el error (Try/Catch). En el Catch podés leer el motivo en `{resultado}['reason']` y el código HTTP en `{resultado}['status_code']`.
5. **Revisá dónde mostrás o guardás la variable entera** (logs, mails, Excel, base de datos): el contenido tiene otra forma.
6. **Probá el robot dos veces**: con una task que funcione y forzando un error (por ejemplo, un Task ID inválido).

Para volver atrás, desmarcá el checkbox: el comando vuelve a funcionar como antes.

### Obtener resultados

Obtiene los resultados de una task por ID
|Parámetros|Descripción|ejemplo|
| --- | --- | --- |
|Task ID|ID de la task a obtener resultados.|d0877abb7789b897e0b0|
|Asignar resultado a variable|Variable donde se almacenará el resultado.|Variable|
