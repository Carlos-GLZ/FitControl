import ast,re,textwrap
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
D=Document()
D.core_properties.title="FitControl explicado paso a paso"
sec=D.sections[0]
sec.page_width=Inches(8.5);sec.page_height=Inches(11)
sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Inches(1)
for name,size in [('Normal',12),('Title',19),('Heading 1',15),('Heading 2',13),('Fuente',10.5),('Referencia',11),('Footer',10)]:
 st=D.styles[name] if name in D.styles else D.styles.add_style(name,WD_STYLE_TYPE.PARAGRAPH)
 st.font.name='Times New Roman';st.font.size=Pt(size);st.font.color.rgb=RGBColor(0,0,0)
 st.font.bold=name in ['Title','Heading 1','Heading 2']
 for k in list(st.element.rPr.rFonts.attrib):
  if 'theme' in k.lower():del st.element.rPr.rFonts.attrib[k]
 for el in st.element.xpath('./w:pPr/w:pBdr'):el.getparent().remove(el)
 f=st.paragraph_format;f.space_before=Pt(8 if name=='Heading 2' else 0);f.space_after=Pt(6);f.line_spacing=1.1
 if name=='Fuente':f.left_indent=Pt(10);f.line_spacing=1
 if name=='Referencia':st.font.italic=True
ft=sec.footer.paragraphs[0];ft.alignment=WD_ALIGN_PARAGRAPH.CENTER
field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');ft._p.append(field)
src={p.stem:p.read_text(encoding='utf8').splitlines() for p in [*Path('src').rglob('*.java'),*Path('pruebas').glob('*.java')]}
base=[list(map(ast.literal_eval,x.value.args)) for x in ast.parse(Path('tmp/pdfs/guia.py').read_text(encoding='utf-8-sig')).body if isinstance(x,ast.Expr) and getattr(x.value.func,'id','')=='page']
p=D.add_paragraph
n=0
def page(title,ref,lead):
 global n
 n+=1
 a=p(title if n==1 else f'{n}. {title}','Title' if n==1 else 'Heading 1')
 a.paragraph_format.page_break_before=n>1
 p(ref,'Referencia')
 p(lead)
def sub(title,body):
 p(title,'Heading 2');p(body)
def snippet(name,start,end):
 lines=src[name][start-1:end]
 t=textwrap.dedent('\n'.join(lines)).splitlines()
 p('\n'.join(f'{i:03}     '+l.replace('    ','    ') for i,l in enumerate(t,start)),'Fuente')
def old(i,extra):
 file,title,lead,code,parts,tip=base[i-1]
 page(title,file.replace('   /   ', ', líneas '),lead)
 if i==7:code=code.replace('this.membresiaActual = membresia;','// Dentro de asignarMembresia\nthis.membresiaActual = membresia;')
 p(code,'Fuente')
 for label,body in parts:
  sub(re.sub(r'^(\d+-?\d*)   ',r'L. \1. ',label),body)
 a=p();a.add_run('Para la defensa. ').bold=True;a.add_run(tip)
 if extra:p(extra)
page('FitControl explicado paso a paso','Guía de lectura del código Java y preparación para la defensa oral','¿Por qué el programa rechaza un pago de $100.50 y acepta el mismo importe unos segundos después? La diferencia está en una referencia que cambia de null a un objeto Membresia. Esta guía sigue ese cambio desde el teclado hasta el reporte.')
sub('Cómo reproducir el ejemplo','Ejecuta Main en una sesión nueva. Elige 1 y registra a Ana Torres con ana@example.com. Elige 3 y crea Mensual de 30 días por $350. En esta sesión el socio y el plan tienen ID 1. La opción 5 solicita el ID del socio y después el importe. Introduce 1 y 100,50. El programa avisa que falta asignar la membresía.')
sub('Cómo comprobar el resultado','Elige 4 y escribe 1 para el socio y 1 para el plan. Vuelve a la opción 5 y registra $100.50. Repite con $249.50, sin escribir el signo de pesos. En 10 verás dos movimientos y en 11 un socio con membresía, dos pagos e ingresos de $350.00. Este recorrido se verificó con la versión del proyecto que empieza vacía.')
sub('Dónde buscar cada tema','Las secciones 2 a 6 explican la sintaxis, el menú y la lectura de datos. Las secciones 7 a 11 siguen las altas, las búsquedas y las bajas. Las secciones 12 a 18 recorren el modelo y el cobro. Las secciones 19 a 23 cubren validaciones, excepciones, pruebas y ejercicios de defensa.')
sub('Cómo usar el documento con IntelliJ','Abre el archivo indicado debajo de cada título. Los números a la izquierda de los fragmentos corresponden a las líneas del archivo y se omiten al copiar el código. En Word puedes saltar entre capítulos con el panel de navegación. Los apartados de práctica proponen cambios para ensayar en una copia.')
p('Los registros se guardan en memoria mientras el programa está abierto. Cada ejecución de Main empieza vacía. Los ejemplos de PruebaFitControl se crean únicamente cuando se ejecuta esa clase.')
page('Cómo se organiza el programa','src/Main.java y los paquetes modelo, sistema, utilidades y excepciones','Una clase define qué datos puede tener un objeto y qué operaciones admite. Ana y Diana son dos objetos de la misma clase Socio. Pueden tener correos y planes distintos porque cada una conserva sus propios atributos de instancia.')
sub('Qué hace cada paquete','Main se encuentra directamente en src y atiende la consola. sistema.Gimnasio coordina las operaciones que requieren varios registros. modelo contiene Persona, Socio, Entrenador, Membresia y Pago. utilidades.Validaciones concentra las reglas compartidas. excepciones.CupoLlenoException representa la falta de espacio.')
snippet('Gimnasio',36,41)
sub('Cómo leer la primera línea','public permite llamar al método desde Main. Socio es el tipo que devuelve. registrarSocio es el nombre. Los parámetros nombre y correo son variables locales de tipo String. throws indica que el método puede terminar con una excepción de cupo. Las llaves delimitan su cuerpo.')
sub('Cómo leer las siguientes instrucciones','Primero se comprueba la capacidad. Después, new llama al constructor y devuelve una referencia si termina correctamente. El nombre socio identifica una variable local. La referencia se copia al arreglo y return entrega otra copia de esa referencia a quien llamó. Las tres expresiones se refieren al mismo socio.')
sub('Por qué hay clases separadas','Si cambia la regla del correo, basta revisar Validaciones. Si se quiere mostrar el ID en otro formato, se revisa la presentación del resumen. Para modificar el cupo se cambia una constante de Gimnasio. Separar esas responsabilidades permite probar operaciones sin pedir datos por teclado.')
old(2,'El parámetro lector se reutiliza entre operaciones. Crear un lector por cada pregunta complicaría el consumo de la misma entrada y el cierre de sus recursos.')
old(3,'Cada método que devuelve void termina sin entregar un valor. Un método como leerEntero, en cambio, debe devolver un int o interrumpirse con una excepción.')
page('De una cadena a un importe','src/Main.java, líneas 215 a 236','Scanner devuelve texto incluso si el usuario escribe números. La conversión se realiza después de leer la línea completa. Esto evita que quede un salto de línea pendiente al alternar entre números y nombres.')
snippet('Main',215,235)
sub('Del teclado a una opción','Si escribes dos espacios, 5 y otro espacio, trim deja el texto 5. parseInt lo convierte al entero 5. Un texto como cinco o un número fuera del rango de int provoca NumberFormatException. El catch genera un mensaje comprensible para el menú.')
sub('Cómo leer la expresión del importe','[+-]? permite un signo opcional. [0-9]+ exige al menos un dígito. El grupo entre paréntesis acepta un punto o una coma y uno o más dígitos. El último signo de interrogación hace opcional toda la parte decimal. matches exige que la cadena completa cumpla el patrón.')
sub('Por qué existen dos validaciones','100,50 se transforma en 100.50 antes de construir BigDecimal. La cadena 1,000.50 se rechaza porque contiene dos separadores. En cambio, -10 y 2.999 pasan el formato inicial. La regla de negocio los rechaza después por el signo o el número de decimales.')
page('Editar una persona sin perder sus datos','src/Main.java, líneas 83 a 115','La edición aprovecha que una referencia obtenida de Gimnasio permite trabajar sobre el objeto almacenado. Al terminar el método, el cambio sigue disponible para el siguiente listado.')
snippet('Main',83,102)
sub('Decisión según el tipo real','La variable persona admite las dos subclases. La primera comprobación instanceof determina qué campos se anuncian. La segunda protege contra alguien que escriba 3 aun cuando vea solo las opciones 1 y 2. El patrón crea la variable entrenador si el objeto tiene ese tipo.')
sub('Qué ocurre si se introduce un dato incorrecto','Al ejecutar persona.setCorreo, el lado derecho de la asignación dentro del setter debe producir un valor válido. Si validarCorreo lanza una excepción, el campo conserva su valor anterior y el mensaje de éxito se omite. Compruébalo con la opción 6 después de intentar guardar ana@.')
sub('Confirmación de la baja','En eliminarPersona se muestra primero el resumen. equalsIgnoreCase compara el contenido de la respuesta con s sin distinguir mayúsculas. Una entrada distinta cancela la operación. Incluso con una confirmación válida, Gimnasio debe comprobar si hay pagos vinculados.')
old(4,'Los arreglos pertenecen a cada gimnasio. Una segunda instancia tendría sus propios cuatro arreglos vacíos. Los contadores estáticos del modelo, en cambio, seguirían compartidos durante la misma ejecución.')
page('Qué cambia en memoria durante un alta','src/sistema/Gimnasio.java, líneas 30 a 49','Imagina que el arreglo socios acaba de crearse. Sus índices válidos van de 0 a 49. totalSocios vale 0 y socios[0] vale null. El valor 50 es la capacidad y nunca es un índice válido en ese arreglo.')
snippet('Gimnasio',30,41)
sub('Antes de construir el objeto','verificarCupo recibe tres valores. Con 0 y 50, la condición 0 >= 50 resulta falsa. La ejecución continúa. Si el nombre está vacío, el constructor falla y la asignación al arreglo nunca se alcanza. No se consume un lugar.')
sub('El orden de evaluación importa','En socios[totalSocios++] se utiliza el valor anterior del contador como índice. Partiendo de cero, se elige la posición 0 y el contador pasa a 1. Se guarda la referencia a Ana. En una segunda alta se usa el índice 1. Si cambiaras a ++totalSocios, saltarías la primera casilla e intentarías escribir en la posición 50 durante el último registro.')
sub('La regla que debe conservarse','Mientras el programa funciona, las posiciones desde 0 hasta totalSocios menos uno están ocupadas y las restantes quedan libres. Las búsquedas se apoyan en esa regla. Una baja deja el arreglo compacto para que la siguiente alta reutilice la primera posición libre.')
sub('Cuando el arreglo se llena','Con totalSocios igual a 50 se lanza CupoLlenoException antes de construir otro objeto. La aplicación puede volver al menú sin intentar escribir fuera del arreglo.')
old(5,'La búsqueda normaliza mayúsculas y minúsculas. Conserva los acentos. Por ejemplo, SOFÍA encuentra a Sofía y SOFIA no coincide con el mismo nombre.')
page('Cómo se construye una búsqueda parcial','src/sistema/Gimnasio.java, líneas 82 a 109','La búsqueda por ID puede detenerse en la primera coincidencia. Una búsqueda por nombre debe revisar todos los socios porque varias personas pueden compartir una parte del nombre.')
snippet('Gimnasio',99,109)
sub('Una ejecución con tres socios','Supón que el arreglo contiene Ana Torres, Luis Vega y Diana Ruiz. Al introducir ANA con espacios, validarTexto recorta los extremos y toLowerCase produce ana. El arreglo temporal comienza con tres referencias nulas y encontrados vale cero.')
sub('Recorrido de las posiciones','Con i igual a 0, ana torres contiene ana. Se copia la referencia a Ana en resultados[0] y encontrados pasa a 1. Con i igual a 1, luis vega no coincide y el contador queda intacto. Con i igual a 2, diana ruiz contiene ana. Diana ocupa resultados[1].')
sub('La diferencia entre los dos contadores','i identifica el socio que se examina. encontrados indica dónde guardar la siguiente coincidencia. Si se usara i para guardar los resultados, quedaría una casilla vacía entre Ana y Diana. Arrays.copyOf devuelve solo las dos posiciones ocupadas. Una búsqueda sin coincidencias devuelve un arreglo de longitud cero.')
sub('Por qué se devuelve una copia','Reemplazar una casilla del resultado por null no borra al socio de Gimnasio. Llamar a setNombre sobre el objeto sí cambia el nombre visible en el registro original. Se copian las referencias y se comparte cada objeto. El recorrido completo crece de forma lineal con el número de socios para nombres de tamaño comparable.')
page('Eliminar sin romper el historial','src/sistema/Gimnasio.java, líneas 135 a 164','La operación se divide en dos responsabilidades. eliminarPersona decide si la baja está permitida. quitarPersona reorganiza el arreglo que recibe.')
snippet('Gimnasio',151,164)
sub('Búsqueda por identidad','buscarPersona devuelve el objeto registrado. La condición pagos[i].getSocio() == persona compara si ambas referencias apuntan al mismo objeto. Dos personas pueden tener el mismo nombre. Por eso comprobar únicamente el texto del nombre podría bloquear la baja equivocada.')
sub('Un ejemplo de desplazamiento','Supón que los índices 0, 1 y 2 contienen a Ana, Luis y Diana. Si Luis no tiene pagos, el while localiza su referencia en 1. El for copia Diana desde 2 hasta 1. La posición 2 se limpia con null. Al regresar, el contador baja de 3 a 2. Diana conserva su propio ID.')
sub('Qué protege cada límite','El operador && detiene la evaluación si posicion ya alcanzó total. Así se evita leer una casilla inexistente. El for debe terminar antes de total - 1 porque usa i + 1. Sin la limpieza final quedarían dos referencias a Diana, una fuera del tramo ocupado.')
sub('Qué sucede con el objeto eliminado','Quitar una referencia del arreglo no ordena destruir el objeto. Mientras haya otra referencia accesible, el objeto sigue disponible. Cuando deja de ser alcanzable puede recuperarse su memoria mediante el recolector de basura de Java.')
