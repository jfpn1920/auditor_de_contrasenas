<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:007ACC,100:5DADE2&height=260&section=header&text=Auditor%20de%20contrase%C3%B1as&desc=Bienvenidos%20usuarios%20a%20mi%20proyecto&fontSize=43&fontColor=ffffff&descSize=18&fontAlignY=38&descAlignY=58&animation=fadeIn"/>

<p align="justify">Este proyecto, llamado <b>auditor de contraseñas</b>, fue desarrollado en <b>python</b> como un ejercicio práctico para fortalecer la lógica de programación mediante la creación de un sistema de auditoría y gestión de contraseñas desde la consola. El programa cuenta con un menú principal de seis opciones que permite <b>registrar, editar, eliminar, buscar y listar</b> las contraseñas registradas, además de consultar estadísticas y realizar la auditoría de una contraseña específica. Cada registro almacena datos como el servicio, el usuario, la contraseña, su longitud, su nivel de seguridad, su estado, la fecha de auditoría y una observación, utilizando <b>listas paralelas</b> que guardan la información durante la ejecución del programa. Durante su desarrollo se aplicaron conceptos fundamentales de programación, como variables, listas, estructuras condicionales, ciclos repetitivos y manejo de texto, además de procesos para evaluar, buscar, modificar, eliminar y contar registros. Este proyecto permite poner en práctica los conocimientos adquiridos en python y sirve como base para desarrollar sistemas de gestión más avanzados utilizando otros lenguajes y tecnologías.</p>

<h2 align="center">⚙️ Funcionamiento del menú principal</h2>

### ➕ Registrar contraseña

<p align="justify">La opción <b>1) registrar contraseña</b> permite agregar un nuevo registro al sistema. Primero, el programa genera la <b>id</b> de forma automática: si la lista <b>ids</b> está vacía, la id es <b>1</b>; en caso contrario, toma la última id registrada y le suma uno. Después, solicita el <b>servicio, el usuario, la contraseña, la fecha de auditoría y una observación</b>. Con la contraseña ingresada, el programa calcula su <b>longitud</b> con <b>len()</b> y recorre cada carácter con un ciclo <b>for</b> para comprobar si contiene <b>mayúsculas, minúsculas, números y caracteres especiales</b>. Luego cuenta los <b>criterios</b> cumplidos, que son cinco: longitud de al menos 8 caracteres, mayúsculas, minúsculas, números y caracteres especiales. Según esa cantidad, asigna el nivel y el estado: con <b>2 criterios o menos</b>, el nivel es <b>débil</b> y el estado <b>requiere revisión</b>; con <b>3 o 4 criterios</b>, el nivel es <b>media</b> y el estado <b>pendiente</b>; y con <b>5 criterios</b>, el nivel es <b>fuerte</b> y el estado <b>aprobada</b>. Finalmente, guarda cada dato en su respectiva lista y muestra los mensajes <b>"contraseña registrada correctamente."</b>, la id asignada, la longitud, el nivel de seguridad y el estado.</p>

### ✏️ Editar contraseña

<p align="justify">La opción <b>2) editar contraseña</b> permite modificar la información de un registro. Primero, el programa comprueba si existen contraseñas almacenadas. Si no hay registros, muestra el mensaje <b>"no existen contraseñas registradas."</b>. En caso contrario, presenta una lista con la id, el servicio, el usuario, la longitud, el nivel y el estado de cada registro, y solicita la id que se desea editar. Si la id existe en la lista <b>ids</b>, el programa obtiene su posición con <b>ids.index()</b> y muestra los datos actuales, ocultando la contraseña con asteriscos (<b>********</b>). Después, solicita el nuevo servicio, usuario, contraseña, fecha de auditoría y observación, y actualiza directamente los valores de las listas. A continuación, vuelve a evaluar la nueva contraseña con los mismos cinco criterios, actualiza la longitud, el nivel y el estado, y muestra los mensajes <b>"contraseña actualizada correctamente."</b>, el nuevo nivel y el nuevo estado. Si la id no existe, informa <b>"id no encontrada."</b>.</p>

### 🗑️ Eliminar contraseña

<p align="justify">La opción <b>3) eliminar contraseña</b> permite quitar un registro mediante su id. Antes de comenzar, el programa comprueba que existan registros almacenados. Si la lista está vacía, muestra el mensaje <b>"no existen contraseñas registradas."</b>. Si hay registros disponibles, presenta una lista con la id, el servicio, el usuario y el nivel de cada uno, y solicita la id del registro que se desea eliminar. Si la id existe, muestra su id, servicio, usuario y nivel, y pide una <b>confirmación (s/n)</b>. Cuando la respuesta es <b>S</b> (sin importar si se escribe en mayúscula o minúscula), utiliza el método <b>pop()</b> en las nueve listas para eliminar la información de esa posición y muestra el mensaje <b>"registro eliminado correctamente."</b>. Si la respuesta es diferente, muestra <b>"el registro no fue eliminado."</b>. Si la id no existe, informa <b>"id no encontrada."</b>.</p>

### 🔎 Buscar contraseña

<p align="justify">La opción <b>4) buscar contraseña</b> permite localizar un registro mediante su id. Primero, el programa comprueba si existen registros. Si la lista está vacía, muestra el mensaje <b>"no existen contraseñas registradas."</b>. En caso contrario, solicita la id y verifica si se encuentra en la lista <b>ids</b>. Si existe, obtiene su posición con <b>ids.index()</b> y muestra todos sus datos: <b>id, servicio, usuario, contraseña oculta, longitud, nivel de seguridad, estado, fecha de auditoría y observación</b>. Si la id no se encuentra, presenta el mensaje <b>"id no encontrada."</b>.</p>

### 📋 Lista de datos

<p align="justify">La opción <b>5) lista de datos</b> permite visualizar todos los registros y consultar sus estadísticas. Antes de mostrar la información, el programa comprueba si existen registros. Si no los hay, presenta el mensaje <b>"no existen contraseñas registradas."</b>. Si hay registros disponibles, utiliza un ciclo <b>for</b> para recorrer las listas y mostrar la id, el servicio, el usuario, la longitud, el nivel y el estado de cada uno. Durante el recorrido, el programa cuenta cuántas contraseñas son <b>fuertes, medias y débiles</b>, y cuántas están <b>aprobadas, pendientes y requieren revisión</b>. Al finalizar, muestra las estadísticas del auditor: cantidad de registros, conteo por nivel y conteo por estado.</p>

#### 🧾 Auditoría de contraseña

<p align="justify">Después de mostrar las estadísticas, la misma opción permite <b>auditar una contraseña específica</b>. El programa solicita la id y, si existe, obtiene la contraseña almacenada y revisa los cinco criterios: <b>longitud suficiente, mayúsculas, minúsculas, números y caracteres especiales</b>. Cada criterio cumplido se muestra con ✓ y cada criterio no cumplido con ✗, y el programa cuenta los criterios cumplidos. Con ese resultado actualiza el nivel, el estado y la longitud del registro, y muestra el <b>nivel de seguridad</b> y el <b>estado</b> final. Si la id no existe, muestra el mensaje <b>"id no encontrada."</b>.</p>

### 🚪 Salir del menú principal

<p align="justify">La opción <b>6) salir</b> finaliza la ejecución del programa y muestra el mensaje <b>"gracias por utilizar el auditor de contraseñas."</b>. El menú principal se encuentra dentro de un ciclo <b>while True</b>, que mantiene el programa en funcionamiento mientras se realizan las operaciones disponibles. Al seleccionar la opción 6, se utiliza la instrucción <b>break</b> para romper el ciclo y terminar el programa.</p>

<h2 align="center">🧠 Temas aplicados en el proyecto</h2>

### 📦 Variables

<p align="justify">En este proyecto se utilizan variables para guardar la opción seleccionada en el menú, capturar los datos de cada registro, comprobar qué tipos de caracteres tiene una contraseña, contar los criterios de seguridad cumplidos, controlar la posición de un registro dentro de las listas, confirmar la eliminación y acumular las estadísticas. Cada variable cumple una función específica dentro de las operaciones del sistema.</p>

🔢 **opcion:** Almacena la opción seleccionada por el usuario en el menú principal.

🆔 **id_contrasena:** Almacena la id generada automáticamente para un nuevo registro.

📝 **servicio, usuario, contrasena, fecha y observacion:** Almacenan temporalmente los datos que el usuario ingresa al registrar una contraseña.

📏 **longitud:** Almacena la cantidad de caracteres de la contraseña.

🔤 **tiene_mayuscula, tiene_minuscula, tiene_numero y tiene_especial:** Variables lógicas (`True` o `False`) que indican si la contraseña contiene cada tipo de carácter.

🔣 **caracteres_especiales:** Almacena los caracteres que el programa reconoce como especiales.

✅ **criterios:** Cuenta cuántos de los cinco criterios de seguridad cumple la contraseña.

🛡️ **nivel y estado:** Almacenan el nivel de seguridad (débil, media o fuerte) y el estado (requiere revisión, pendiente o aprobada) asignados.

🔎 **id_buscar:** Almacena la id que el usuario ingresa para editar, eliminar o buscar un registro.

📍 **posicion:** Almacena la posición del registro dentro de las listas, obtenida con `ids.index()`.

❓ **confirmacion:** Almacena la respuesta (s/n) para confirmar la eliminación de un registro.

📊 **fuertes, medias y debiles:** Contadores de contraseñas según su nivel.

📈 **aprobadas, pendientes y requieren_revision:** Contadores de registros según su estado.

🧾 **id_auditoria:** Almacena la id de la contraseña que se desea auditar.

🔄 **i y caracter:** Funcionan como contadores en los ciclos `for` que recorren las listas y los caracteres de la contraseña.

### 🗃️ Listas

<p align="justify">En este proyecto se utilizan nueve listas relacionadas con los datos de cada registro. Todas utilizan el mismo índice para representar la información correspondiente a una misma contraseña. Por ejemplo, los datos de un registro almacenado en la posición <b>0</b> se encuentran distribuidos entre <b>ids[0], servicios[0], usuarios[0]</b> y el resto de las listas. Esta organización permite recorrer, buscar, modificar, mostrar y eliminar los registros de manera ordenada.</p>

🆔 **ids:** Almacena la id única de cada registro.

🌐 **servicios:** Almacena el servicio al que pertenece cada contraseña.

👤 **usuarios:** Almacena el usuario asociado a cada contraseña.

🔑 **contrasenas:** Almacena las contraseñas registradas.

📏 **longitudes:** Almacena la longitud de cada contraseña.

🛡️ **niveles:** Almacena el nivel de seguridad de cada contraseña.

🏷️ **estados:** Almacena el estado de cada registro.

📅 **fechas:** Almacena la fecha de auditoría de cada registro.

🗒️ **observaciones:** Almacena la observación registrada para cada contraseña.

### 🔀 Estructuras condicionales

<p align="justify">En este proyecto se utilizan las estructuras <b>if</b>, <b>elif</b> y <b>else</b> para ejecutar la opción elegida en el menú, comprobar si existen registros antes de realizar determinadas operaciones, verificar si una id existe, contar los criterios de seguridad cumplidos, asignar el nivel y el estado según esa cantidad, confirmar la eliminación y clasificar los registros por nivel y estado. Estas condiciones permiten que el programa responda de manera diferente según los datos ingresados y el estado del registro.</p>

### 🔄 Estructuras repetitivas

<p align="justify">En este proyecto se utilizan los ciclos <b>while</b> y <b>for</b>. El ciclo <b>while True</b> mantiene activo el menú principal para que el usuario pueda ejecutar diferentes operaciones hasta elegir la opción de salida. Por otro lado, el ciclo <b>for</b> con <b>range(len(ids))</b> permite recorrer las listas para mostrar los registros y contar los niveles y los estados, mientras que el ciclo <b>for caracter in contrasena</b> recorre cada carácter de la contraseña para evaluar sus criterios de seguridad.</p>

### 🔡 Manejo de texto

<p align="justify">El programa utiliza métodos de texto para analizar las contraseñas. Los métodos <b>isupper()</b>, <b>islower()</b> e <b>isdigit()</b> permiten identificar si un carácter es mayúscula, minúscula o número, y el operador <b>in</b> comprueba si un carácter se encuentra entre los caracteres especiales definidos. También se utilizan <b>upper()</b> y <b>lower()</b> para comparar textos sin importar si se escriben en mayúsculas o minúsculas, <b>len()</b> para calcular la longitud de la contraseña y los <b>f-strings</b> para mostrar de forma ordenada la información de cada registro en una sola línea.</p>

### 🧰 Métodos de listas

<p align="justify">El programa utiliza métodos propios de las listas de python para administrar los registros. El método <b>append()</b> agrega los datos de un nuevo registro al final de cada lista; el método <b>index()</b> obtiene la posición de una id dentro de la lista <b>ids</b>; y el método <b>pop()</b> elimina la información de una posición en las nueve listas al eliminar un registro.</p>

### 🔁 Evaluación por criterios

<p align="justify">Cada vez que se registra o se edita una contraseña, el programa evalúa cinco criterios de seguridad y cuenta cuántos se cumplen. Con ese resultado asigna automáticamente el nivel y el estado del registro. La auditoría repite esta evaluación mostrando cada criterio con ✓ o ✗, lo que permite saber exactamente qué le falta a una contraseña para ser más segura.</p>

<h2 align="center">¿Cómo se implementaron las operaciones crud en el proyecto?</h2>

<p align="justify">Las operaciones <b>crud</b> se implementaron mediante las opciones del menú principal, permitiendo administrar los registros de contraseñas. La operación <b>crear</b> corresponde a <b>registrar contraseña</b>, donde se introducen los datos de un nuevo registro; <b>leer</b> se realiza mediante las opciones <b>buscar contraseña y lista de datos</b>; <b>actualizar</b> corresponde a <b>editar contraseña</b>, donde se modifican los datos de un registro; y <b>eliminar</b> se realiza mediante la opción <b>eliminar contraseña</b>. Estas operaciones utilizan variables, listas, condicionales y ciclos para gestionar la información almacenada temporalmente durante la ejecución del programa.</p>

<h2 align="center">Diagrama de flujo del proyecto</h2>

<img src="./auditor_de_contrasenas.png" alt="diagrama de flujo de auditor de contraseñas" width="100%">

<h2 align="center">🛡️ Validaciones del programa</h2>

### 📭 No existen contraseñas registradas

<p align="justify">Esta validación se utiliza en las opciones de <b>editar, eliminar, buscar y lista de datos</b>. El programa comprueba si la lista <b>ids</b> tiene cero elementos y, si no existen registros, muestra el mensaje <b>"no existen contraseñas registradas."</b>. Esta comprobación evita continuar con las operaciones que necesitan información almacenada cuando el registro está vacío.</p>

### ❌ Id no encontrada

<p align="justify">Esta validación se utiliza al editar, eliminar, buscar y auditar contraseñas. El programa comprueba si la id ingresada se encuentra en la lista <b>ids</b> mediante la condición <b>id_buscar in ids</b>. Si la id existe, obtiene su posición y continúa con la operación. En caso contrario, muestra el mensaje <b>"id no encontrada."</b>, evitando modificar, eliminar o consultar un registro que no existe.</p>

### ✅ Confirmación de eliminación

<p align="justify">Antes de eliminar un registro, el programa muestra sus datos principales y solicita una confirmación. Solo si el usuario responde <b>s</b> o <b>S</b> se eliminan los datos de las listas. Con cualquier otra respuesta, el registro se conserva y se muestra el mensaje <b>"el registro no fue eliminado."</b>.</p>

### 🔐 Criterios de seguridad

<p align="justify">Al registrar o editar una contraseña, el programa valida cinco criterios: longitud de al menos <b>8</b> caracteres, presencia de mayúsculas, minúsculas, números y caracteres especiales. Según la cantidad de criterios cumplidos, asigna el nivel <b>débil, media o fuerte</b> y el estado <b>requiere revisión, pendiente o aprobada</b>. En la auditoría, el programa muestra cada criterio con ✓ o ✗ y vuelve a calcular el nivel y el estado.</p>

### 🙈 Contraseña oculta

<p align="justify">Al mostrar los datos de un registro en las opciones de editar y buscar, el programa no muestra la contraseña guardada, sino asteriscos (<b>********</b>). En la lista de datos y en la auditoría tampoco se imprime la contraseña. Esto evita que quede visible en pantalla cuando se consultan los registros.</p>

### ⚠️ Opción inválida

<p align="justify">La estructura condicional del menú incluye un bloque <b>else</b> que muestra el mensaje <b>"opción no válida."</b> cuando el usuario introduce un valor que no corresponde a ninguna de las opciones definidas en el menú.</p>

### 📝 Aspectos por mejorar

<p align="justify">El programa no valida que la id se ingrese como número, por lo que escribir letras en ese campo produce un error; esto puede corregirse con <b>try/except</b>. Tampoco valida que el servicio, el usuario o la fecha de auditoría estén completos o tengan un formato correcto. Además, la contraseña se muestra en pantalla mientras se escribe y se guarda como texto en la lista; el módulo <b>getpass</b> permitiría ocultarla al escribirla y, en un sistema real, las contraseñas se guardarían cifradas. Por último, el cálculo de criterios, nivel y estado se repite en el registro, la edición y la auditoría, por lo que podría reunirse en una función.</p>

<h2 align="center">🎯 Objetivo del proyecto</h2>

<p align="justify">El objetivo principal de este proyecto es fortalecer la <b>lógica de programación</b> mediante el desarrollo de un sistema de auditoría de contraseñas en <b>python</b>. A través de su construcción se busca aplicar los conocimientos adquiridos sobre variables, listas, estructuras condicionales, ciclos repetitivos y manejo de texto, integrándolos para resolver un problema de manera organizada. Además, el proyecto permite comprender cómo registrar, evaluar, consultar, modificar y eliminar información en una aplicación de consola, estableciendo una base para desarrollar sistemas de gestión más completos con otros lenguajes y tecnologías.</p>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:007ACC,100:5DADE2&height=110&section=footer&text=%C2%A9%202026%20%7C%20L%C3%B3gica%20de%20programaci%C3%B3n%20hecha%20en%20python%20%7C%20auditor%20de%20contrase%C3%B1as&fontSize=14&fontColor=FFFFFF&fontAlignY=87.5"/>