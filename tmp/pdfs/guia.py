from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from pathlib import Path
from pypdf import PdfReader
for name,font in [('R','segoeui'),('B','segoeuib'),('M','consola')]:
 fm.registerFont(TTFont(name,'C:/Windows/Fonts/'+font+'.ttf'))
out='output/pdf/FitControl.pdf'
c=Canvas(out,pagesize=(612,792))
c.setTitle('FitControl | Guía del código y defensa oral')
navy='#123251'
green='#006D65'
def txt(x,y,s,f='R',size=12,color=navy):
 assert x+fm.stringWidth(s,f,size)<603,(s,x)
 c.setFillColor(color);c.setFont(f,size);c.drawString(x,792-y,s)
def box(x,y,w,h,color):
 c.setFillColor(color);c.rect(x,792-y-h,w,h,fill=1,stroke=0)
def para(y,s,w=512,x=50,size=12):
 for l in simpleSplit(s,'R',size,w):
  txt(x,y,l,'R',size);y+=17
 return y
def page(file,title,lead,code,sections,tip):
 n=c.getPageNumber()
 c.bookmarkPage(str(n));c.addOutlineEntry(title,str(n))
 box(0,0,612,7,green)
 txt(48,43,'FITCONTROL     /     JAVA 21','B',11,green)
 txt(352,43,file,'M',10)
 txt(48,92,title,'B',26)
 para(122,lead)
 lines=code.splitlines()
 h=26+len(lines)*15
 box(48,158,516,h,navy)
 for i,l in enumerate(lines):txt(62,180+i*15,l,'M',10.6,'#E2FFFA')
 y=158+h+31
 for label,body in sections:
  txt(50,y,label,'B',14,green)
  y=para(y+20,body)+17
 print(n,y)
 assert y<697,(title,y)
 box(48,680,516,65,'#E3F3F0')
 box(48,680,4,65,green)
 txt(63,699,'PARA EXPLICARLO EN CLASE','B',9,green)
 assert para(717,tip,482,63,11)<=753
 txt(49,771,'Programación orientada a objetos     /     Guía de estudio','R',9)
 txt(525,771,f'{n:02}  /  12','B',10,green)
 c.showPage()

page('src/Main.java','FitControl desde cero','El programa administra un gimnasio en memoria. Para entender cómo funciona, sigue el recorrido de un pago desde el teclado hasta el reporte.',"""1   Registrar socio       >   3   Crear membresía
4   Asignar el plan       >   5   Registrar pago
10  Consultar historial   >   11  Ver ingresos""",[
('01   El punto de partida','Ejecuta Main y elige 11. Los cuatro arreglos están vacíos y los ingresos son $0.00. Puedes ingresar tus datos en cualquier orden, siempre que exista un socio con un plan asignado antes de cobrar.'),
('02   Un ejemplo para practicar','Registra a Ana con ana@example.com y crea el plan Mensual de 30 días y $350. Si son los primeros registros, ambos tienen ID 1 porque pertenecen a contadores distintos. En la opción 4 escribe primero el ID del socio y luego el del plan.'),
('03   Del cobro al reporte','En la opción 5 indica el socio 1 y escribe 100,50. La opción 10 muestra el pago de $100.50. La 11 suma el mismo importe. El sistema acepta abonos y no calcula automáticamente el saldo pendiente ni el vencimiento.'),
('04   Cómo leer esta guía','Las páginas 2 y 3 explican Main. Las páginas 4 y 5 recorren Gimnasio. Las páginas 6 a 10 cubren los cinco modelos. Las páginas 11 y 12 explican validación, errores y pruebas. Los números de línea corresponden a los archivos Java.')],
'Los ejemplos se capturan a mano. Al salir con la opción 12 se pierde la sesión. La rúbrica original exige datos precargados y esta versión empieza vacía.')

page('src/Main.java   /   1-81','Main y el ciclo del menú','Main coordina la conversación con el usuario. Crea el gimnasio una sola vez para que todas las opciones compartan los mismos registros.',"""Gimnasio gimnasio = new Gimnasio();
while (true) {
    mostrarMenu();
    // Leer la opción y ejecutar la operación elegida.
}""",[
('1-16   Importaciones y entrada al programa','import permite usar clases de otros paquetes por su nombre corto. Java inicia en public static void main(String[] args). Es público, se ejecuta sin crear un Main y no devuelve un valor. args recibe argumentos de arranque. OPCION_SALIR es una constante privada con valor 12.'),
('17-20   Entrada de texto','new crea un objeto y la variable guarda su referencia. Scanner lee System.in. El operador ? : selecciona UTF-8 si no hay consola disponible o la codificación de la consola cuando existe. Así se pueden leer nombres con acentos.'),
('21-40   Repetición y recuperación','while (true) repite el menú. Si se elige 12, break termina el ciclo. El catch interno muestra entradas inválidas o falta de cupo y permite continuar. Si se agota la entrada, el catch externo maneja NoSuchElementException. finally cierra el lector al salir.'),
('42-81   Selección de una operación','mostrarMenu imprime las 14 opciones. ejecutarOpcion usa switch para llamar al método correspondiente. Cada case con flecha ejecuta su propia rama. default informa que la opción está fuera del rango. Los métodos auxiliares son privados y estáticos.')],
'Si creara un Gimnasio dentro del while, cada vuelta empezaría con arreglos nuevos. Al crearlo antes del ciclo conservo lo capturado durante toda la sesión.')

page('src/Main.java   /   83-236','Main y la captura de datos','Cada operación reúne los datos necesarios, llama al objeto que conoce las reglas y presenta el resultado en consola.',"""for (Persona persona : personas) {
    System.out.println(persona.obtenerResumen());
}""",[
('83-115   Editar o eliminar','editarPersona busca por ID y permite cambiar nombre o correo con setters. instanceof reconoce a un Entrenador y permite editar su especialidad. eliminarPersona muestra el resumen y solo llama a la baja si se confirma con s o S.'),
('116-152   Altas, asignación y pago','registrarSocio y registrarEntrenador leen datos personales. registrarMembresia pide nombre, días y precio. asignarMembresia solicita dos IDs. registrarPago pide ID de socio y monto. Gimnasio devuelve el objeto creado y Main imprime su ID.'),
('153-202   Búsquedas y listados','buscarSocio separa la búsqueda por ID de la búsqueda por nombre. mostrarPersonas recorre una referencia de tipo Persona y Java ejecuta el resumen del tipo real. mostrarMembresias imprime duración y precio. mostrarPagos consulta fecha, socio, plan e importe. Si no hay elementos se imprime un aviso.'),
('203-236   Reporte y lectura segura','mostrarReporte resta los socios con plan del total para hallar los que no tienen. leerTexto usa nextLine y trim. leerEntero convierte con parseInt y traduce NumberFormatException en un mensaje. leerImporte comprueba el formato, cambia la coma por punto y construye un BigDecimal.')],
'Para demostrar polimorfismo, registra un socio y un entrenador. Las opciones 6 y 7 llaman al mismo método, pero una imprime el plan y la otra la especialidad.')

page('src/sistema/Gimnasio.java   /   1-81','Gimnasio y los arreglos','Gimnasio reúne los registros de una sesión y protege los límites de almacenamiento. La clase es final, por lo que no admite subclases.',"""verificarCupo(totalSocios, socios.length, "socios");
Socio socio = new Socio(nombre, correo);
socios[totalSocios++] = socio;
return socio;""",[
('15-28   Capacidad y ocupación','Las constantes static final fijan 50 socios, 4 entrenadores, 10 membresías y 200 pagos. Cada arreglo es private final. Sus posiciones pueden cambiar, aunque la variable siempre apunta al mismo arreglo. Los contadores totalSocios, totalEntrenadores, totalMembresias y totalPagos indican cuántas posiciones se usan.'),
('Inicio sin registros','Al no declarar un constructor, Java proporciona uno sin argumentos. Los inicializadores crean los cuatro arreglos. Sus casillas contienen null y los campos int empiezan en cero. Tener 50 espacios disponibles no crea 50 personas.'),
('30-65   Las cuatro altas','verificarCupo compara el total con el límite. registrarSocio, registrarEntrenador, registrarMembresia y registrarPago crean el objeto antes de insertarlo. Si falla la validación, la ejecución se interrumpe antes de ocupar una casilla. Para cobrar también se exige un socio existente.'),
('66-81   Consultas','consultarSocios, consultarEntrenadores, consultarMembresias y consultarPagos usan Arrays.copyOf para devolver solo las posiciones ocupadas. La copia tiene sus propias casillas, pero comparte los objetos. Un setter cambia el mismo objeto que conserva el gimnasio.')],
'Con totalSocios igual a 0, el operador ++ colocado después usa el índice 0 y aumenta el contador a 1. El siguiente socio ocupará el índice 1.')

page('src/sistema/Gimnasio.java   /   82-183','Búsquedas, bajas y reportes','El ID identifica un registro aunque cambie su posición dentro del arreglo. Por eso las operaciones buscan el objeto antes de modificarlo.',"""for (int i = posicion; i < total - 1; i++) {
    personas[i] = personas[i + 1];
}
personas[total - 1] = null;""",[
('82-110   Encontrar socios','buscarSocioPorId recorre las posiciones ocupadas y devuelve el socio o null. requerirSocio convierte la ausencia en un error cuando la operación exige un socio. buscarSociosPorNombre pasa ambos textos a minúsculas, aplica contains y recorta el arreglo de coincidencias. ANA encuentra a Ana y Diana.'),
('111-134   Relacionar objetos','asignarMembresia verifica al socio, recorre los planes y entrega el objeto encontrado al socio. Si falta el plan, lanza un error. buscarPersona busca primero entre socios y después entre entrenadores porque comparten la numeración.'),
('135-165   Conservar un arreglo compacto','eliminarPersona revisa si algún pago apunta al mismo socio mediante ==. Si lo encuentra, bloquea la baja. quitarPersona localiza la referencia, desplaza las siguientes una posición y limpia la última. Después se reduce el contador. El límite total - 1 evita leer fuera del arreglo.'),
('166-183   Calcular resultados','contarSociosConMembresia cuenta referencias de plan distintas de null. calcularIngresos empieza en 0.00 y acumula cada monto. BigDecimal es inmutable, por eso se guarda el resultado de add en total en cada vuelta.')],
'Si elimino al segundo de tres socios, el tercero pasa a la segunda casilla y conserva su ID. La última queda libre para la siguiente alta.')
page('src/modelo/Persona.java','Persona y la herencia','Persona concentra lo que comparten socios y entrenadores. Es abstracta porque el programa necesita saber qué tipo de persona está registrando.',"""protected Persona(String nombre, String correo) {
    this.nombre = Validaciones.validarTexto(nombre, "nombre");
    this.correo = Validaciones.validarCorreo(correo);
    this.id = siguienteId++;
}""",[
('1-11   Estado compartido e individual','package modelo agrupa las clases del dominio. El campo static siguienteId empieza en 1 y pertenece a Persona. En cambio, cada objeto tiene su propio id, nombre y correo. private impide que otras clases escriban directamente en esos campos.'),
('12-16   Constructor protegido','Las subclases llaman a este constructor con super. this.nombre distingue el atributo del parámetro nombre. Primero se validan los datos comunes. Después el valor actual de siguienteId se asigna al ID y se incrementa para la siguiente persona.'),
('18-36   Lectura y escritura controladas','getId, getNombre y getCorreo devuelven datos. setNombre y setCorreo validan antes de guardar el cambio. Si falla una validación, se conserva el valor anterior. El campo id es final y carece de setter. El método final getId tampoco puede redefinirse.'),
('38   Un método que cada subtipo completa','obtenerResumen declara que el resultado debe ser String, pero deja la implementación a cada clase concreta. Esto permite que Main trabaje con una variable Persona sin conocer de antemano el formato de la ficha.')],
'Si registro primero un entrenador y luego un socio, tendrán IDs 1 y 2. Si siguienteId perteneciera a cada objeto, ambos comenzarían en 1.')

page('src/modelo/Socio.java','Socio y su membresía','Un socio hereda su identidad de Persona y puede tener un plan actual. El programa admite registrarlo antes de elegir el plan.',"""public Socio(String nombre, String correo) {
    super(nombre, correo);
}

this.membresiaActual = membresia;""",[
('1-8   Crear un socio','extends Persona establece la herencia. Al construir un Socio, super recibe el nombre y el correo e inicializa la parte heredada del mismo objeto. La referencia privada membresiaActual empieza en null, que aqué significa que aún no se ha elegido un plan.'),
('10-19   Leer y asignar el plan','getMembresiaActual devuelve la referencia o null. asignarMembresia es el método de escritura. Si el argumento es null, lanza IllegalArgumentException. La última línea del ejemplo pertenece a ese método y guarda el plan una vez validado.'),
('21-28   Construir el resumen','@Override indica que Socio implementa obtenerResumen. El operador condicional evalúa si falta la membresía. En ese caso elige el texto Sin membresía. En caso contrario llama a getNombre sobre el plan. Así evita invocar un método sobre null.'),
('Qué ocurre al cambiar de plan','Si dos socios usan Mensual, ambos pueden apuntar al mismo objeto Membresia. Cuando uno cambia a Trimestral, solo cambia su referencia. El otro socio y los pagos anteriores conservan el plan Mensual.')],
'Puedo registrar al socio sin plan porque el alta y la asignación son operaciones distintas. El constructor de Pago exige que ya tenga uno antes de cobrar.')

page('src/modelo/Entrenador.java','Entrenador y polimorfismo','Entrenador comparte la identidad de Persona y añade una especialidad. Su ficha tiene un formato propio que el menú puede mostrar junto con los datos heredados.',"""@Override
public String obtenerResumen() {
    return "Entrenador #" + getId() + " | " + getNombre() + " | " + getCorreo()
            + " | Especialidad: " + getEspecialidad().toUpperCase(Locale.ROOT);
}""",[
('1-12   Datos del entrenador','La clase declara especialidad como String privado. El constructor llama a super para inicializar nombre, correo e ID. Después valida la especialidad. Si queda vacía, el alta se interrumpe. El ID ya generado puede quedar sin usar y el arreglo conserva su tamaño ocupado.'),
('14-20   Consultar y editar','getEspecialidad permite leer el texto y setEspecialidad aplica validarTexto antes de sustituirlo. La opción 13 permite cambiarlo ónicamente cuando la persona encontrada es un Entrenador.'),
('22-26   Formato de la ficha','El signo + une cadenas y valores. getId, getNombre y getCorreo son heredados. toUpperCase(Locale.ROOT) genera un texto en mayúsculas con reglas independientes de la región del equipo. El valor almacenado no cambia.'),
('Dónde interviene Java','En mostrarPersonas, la referencia se declara como Persona. Al llamar a obtenerResumen, Java consulta el tipo real del objeto en ejecución y selecciona esta implementación o la de Socio. Ese mecanismo es el polimorfismo.')],
'Si quito @Override y conservo la firma, el método sigue funcionando. La anotación permite detectar errores al intentar sobrescribir un método que no coincide.')

page('src/modelo/Membresia.java','Membresia y sus reglas','Una membresía representa un plan del catálogo. Sus datos se fijan al registrarla y pueden ser consultados por varios socios y pagos.',"""if (duracionDias <= 0) {
    throw new IllegalArgumentException("La duración debe ser de al menos un día.");
}
this.duracionDias = duracionDias;""",[
('1-13   Atributos del catálogo','siguienteId es un contador estático exclusivo de los planes. Los campos privados id y duracionDias usan int para representar enteros. nombre es String y precio es BigDecimal para trabajar con importes decimales. Los cuatro campos de instancia son final.'),
('14-22   Crear un plan válido','El constructor valida el nombre, rechaza duraciones menores a un día y pide a validarImportePositivo que compruebe el precio. Finalmente asigna el ID. Si algo falla, la excepción vuelve al menú y Gimnasio no inserta el objeto.'),
('24-38   Consultar datos','getId permite encontrar el plan en la opción 4. getNombre alimenta los resúmenes y el historial. getDuracionDias y getPrecio se usan en el catálogo de la opción 9. Los campos se establecen en el constructor y no hay setters que modifiquen un plan ya usado.'),
('Qué representa la duración','Los días describen el plan. El sistema no guarda una fecha de inicio para la asignación, así que no puede deducir si el plan sigue vigente. El reporte cuenta socios con un plan asignado.')],
'Un plan de 30 días y $350 se puede asignar a varias personas. Crear o asignar el plan no modifica los ingresos. Solo un pago registrado cambia el total.')

page('src/modelo/Pago.java','Pago y el historial','Pago conserva los datos de un cobro. La operación une a un socio, el plan que tenía en ese momento, un importe y una fecha.',"""this.socio = socio;
this.membresia = membresiaActual;
this.fecha = LocalDate.now();
this.id = siguienteId++;""",[
('1-15   Datos de cada movimiento','El campo static siguienteId numera los pagos de forma independiente. Cada pago guarda un id entero, dos referencias de tipo Socio y Membresia, un monto BigDecimal y una fecha LocalDate. Los campos de instancia son privados y final.'),
('16-29   Comprobar y registrar','El constructor rechaza un socio nulo antes de consultar su plan. Si getMembresiaActual devuelve null, pide asignar uno. Después valida el monto y guarda las referencias. LocalDate.now toma la fecha local del equipo. El ID se genera al final.'),
('31-49   Mostrar y sumar','getId y getFecha identifican el movimiento. getSocio obtiene la persona cuyo nombre se muestra. getMembresia devuelve el plan guardado en el pago. getMonto aporta el importe al historial y a calcularIngresos. No hay métodos para modificar un cobro.'),
('Qué se conserva y qué puede cambiar','Si Ana cambia de Mensual a Trimestral, el pago anterior conserva Mensual porque guarda la referencia original. Si corriges el nombre de Ana, el historial mostrará el nuevo nombre porque consulta el mismo objeto Socio. El sistema bloquea la baja de socios con pagos.')],
'El monto se captura por separado del precio. Dos abonos de $100.50 y $249.50 producen ingresos de $350.00. La aplicación no lleva un saldo por persona.')

page('src/utilidades/Validaciones.java','Validaciones reutilizables','La clase reúne las reglas que se aplican en los constructores y al editar. Así el mismo dato recibe el mismo tratamiento en distintos puntos del programa.',r"""return texto.strip().replaceAll("\\s+", " ");

String valor = validarTexto(correo, "correo").toLowerCase(Locale.ROOT);
return valor.setScale(2);""",[
('1-8   Métodos de clase','La clase es final y su constructor es privado. Sus métodos static se invocan directamente con el nombre de la clase. Cada uno devuelve el dato ya revisado o lanza IllegalArgumentException. Los tres fragmentos superiores pertenecen a métodos distintos.'),
('9-14   validarTexto','La condición usa || para rechazar null o una cadena vacía o compuesta solo de espacios. Si el texto es null, Java omite evaluar isBlank. strip quita espacios en los extremos y replaceAll sustituye grupos de espacios en blanco por uno solo. El parámetro campo identifica qué dato falta.'),
('16-22   validarCorreo','Primero limpia el texto y lo convierte a minúsculas. matches revisa la cadena completa con una expresión regular. Exige una parte local, una arroba, un dominio y una terminación de al menos dos letras. Es una comprobación de formato y no verifica la existencia de la cuenta.'),
('24-29   validarImportePositivo','Para un BigDecimal, signum indica si el valor es negativo, cero o positivo. scale indica las posiciones decimales en los importes capturados. Se rechazan null, valores de cero o menos y más de dos decimales. setScale(2) devuelve el valor con dos posiciones.')],
'Prueba con un correo sin arroba o un precio de 15.999. El programa explica el error y vuelve al menú. Un importe como 15,5 termina representado como 15.50.')

page('excepciones/ y pruebas/','Errores y pruebas en vivo','CupoLlenoException representa un límite del gimnasio. PruebaFitControl comprueba el comportamiento del programa en una ejecución independiente.',"""if (total >= limite) {
    throw new CupoLlenoException("Cupo lleno. Máximo de " + tipo + ": " + limite);
}""",[
('CupoLlenoException.java   /   1-9','extends Exception crea una excepción comprobada. El constructor recibe un mensaje y super(mensaje) lo entrega a Exception para recuperarlo con getMessage. serialVersionUID identifica la versión de la clase al serializarla. No guarda los registros del gimnasio.'),
('Desde verificarCupo hasta el menú','El fragmento pertenece a Gimnasio. throw lanza el objeto cuando se alcanza el límite. throws declara que un método puede propagarlo. La excepción vuelve por los métodos de registro y ejecutarOpcion hasta el catch de Main. El ciclo sigue funcionando y el arreglo queda intacto.'),
('Cómo provocar la excepción','Registra cuatro entrenadores con la opción 2. Intenta agregar un quinto y completa los datos. Verás el aviso de cupo lleno. Consulta la opción 7, elimina uno con la 14 y vuelve a intentar el alta. La casilla liberada permite registrar a otra persona.'),
('PruebaFitControl.java   /   ejecución independiente','Su main crea otro gimnasio, comprueba que empieza vacío y genera ejemplos locales. Con -ea se activan los assert de búsqueda, cobros, bajas y cupo. Si una operación prohibida llega a ejecutarse, la prueba lanza AssertionError. Los comandos completos están en README.md.')],
'Para practicar un cambio en vivo, sustituye contains por startsWith en buscarSociosPorNombre. Al buscar ANA aparecerá Ana y dejará de aparecer Diana.')
c.save()
r=PdfReader(out)
assert len(r.pages)==12
for p in r.pages:
 assert len(p.extract_text())>900

