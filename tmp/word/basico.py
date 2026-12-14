from pathlib import Path
import re,textwrap
from docx import Document
D=Document('tmp/word/anterior.docx')
p=D.paragraphs
src={f.stem:f.read_text(encoding='utf8').splitlines() for f in [*Path('src').rglob('*.java'),*Path('pruebas').glob('*.java')]}
for i,name,a,b in [(17,'Gimnasio',34,40),(27,'Main',11,18),(54,'Main',239,262),(64,'Main',96,115),(88,'Gimnasio',28,40),(114,'Gimnasio',102,114),(126,'Gimnasio',163,173),(166,'Entrenador',21,25),(194,'Pago',23,28),(209,'Main',158,163),(211,'Gimnasio',60,67),(213,'Pago',19,23),(221,'Gimnasio',175,191),(231,'Validaciones',6,11),(245,'Validaciones',13,20),(250,'Validaciones',21,29),(271,'PruebaFitControl',6,12),(274,'PruebaFitControl',30,37)]:
 t=textwrap.dedent('\n'.join(src[name][a-1:b]))
 p[i].text='\n'.join(f'{j:03}     '+l for j,l in enumerate(t.splitlines(),a))
for ids,delta in [([25,38,41,43,45,62,167,169,171,181,183,185,195,197,199],1),([72,75,79,81,86,98,101,103,105,107,112,124],2)]:
 for i in ids:p[i].text=re.sub(r'\d+',lambda m:str(max(1,int(m.group())-delta)),p[i].text)
updates={
38:'src/Main.java, líneas 96 a 271',
47:'L. 209-271. Reporte y lectura segura',
48:'mostrarReporte cuenta los registros y suma los pagos. leerTexto lee una línea. leerEntero y leerImporte usan convertirEntero para reconocer números y mostrar un mensaje si falla la conversión. mostrarDinero convierte los centavos a texto para la pantalla.',
51:'5. Cómo se leen pesos y centavos',
52:'src/Main.java, líneas 221 a 271',
53:'El usuario escribe pesos. El programa guarda centavos enteros. Por ejemplo, 12.50 se guarda como 1250. Así todos los cobros se suman con el operador +.',
55:'Cómo se localiza la parte decimal',
56:'indexOf devuelve la posición del punto. Si devuelve -1, se busca una coma. Si tampoco existe, se agregan dos ceros. Al escribir 350 se forma el texto 35000 y convertirEntero llama a Integer.parseInt para obtener el número.',
57:'Qué ocurre con 12,5 y 12.05',
58:'substring corta el texto antes y después del separador. Con 12,5 la segunda parte es 5. Al agregar un cero queda 50. El signo + une los textos 12 y 50 antes de convertirlos en el entero 1250. Con 12.05 se conserva el cero y se obtiene 1205.',
59:'Qué se rechaza',
60:'Una entrada vacía, con signo o con más de dos decimales provoca un aviso. Si la conversión falla por letras o por exceder 21474836.47 pesos, se captura NumberFormatException. El modelo comprueba que el total sea positivo.',
108:'contarSociosConMembresia cuenta los socios que tienen un plan. calcularIngresosCentavos recorre los pagos y suma sus importes. El reporte muestra esa suma en pesos y centavos.',
172:'El signo + une cadenas y valores. getId, getNombre y getCorreo son heredados. toUpperCase convierte la especialidad a mayúsculas para mostrarla. El texto guardado conserva su escritura original.',
182:'siguienteId es un contador estático exclusivo de los planes. El nombre es String. El ID, la duración en días y el precio en centavos son enteros de tipo int. Los cuatro campos de instancia son privados y final.',
186:'getId permite encontrar el plan al asignarlo. getNombre se usa en las fichas y en el historial. getDuracionDias y getPrecioCentavos se usan en la opción 9. Los datos se fijan al crear el plan. Por eso solo tienen métodos de lectura.',
190:'El catálogo muestra $350.00 cuando precioCentavos vale 35000. El precio del plan y el importe de un abono pueden ser distintos.',
196:'El contador static siguienteId numera los pagos. Cada pago tiene su propio ID, referencias a un Socio y una Membresia, un montoCentavos de tipo int y la fecha local del registro. Sus campos de instancia son privados y final.',
200:'getId y getFecha identifican el pago. getSocio ofrece acceso al socio y getMembresia devuelve el plan que tenía cuando pagó. getMontoCentavos aporta el importe al historial y a la suma de ingresos.',
219:'src/sistema/Gimnasio.java, líneas 175 a 191 y src/Main.java, líneas 209 a 219 y 264 a 271',
224:'Por qué se suman enteros',
225:'Dos pagos de $100.50 y $249.50 se guardan como 10050 y 24950. El acumulador total empieza en 0, pasa a 10050 y termina en 35000. Se usa long porque la suma de hasta 200 importes puede ser mayor que el máximo de un int.',
226:'Cómo se recuperan los pesos',
227:'mostrarDinero divide entre 100 para obtener los pesos y usa % para el residuo. Por ejemplo, 1205 / 100 da 12 y 1205 % 100 da 5. Se agrega un cero delante del 5 para mostrar $12.05. El reporte suma cobros y no calcula deudas.',
232:'L. 1-4. Métodos de clase',
233:'La clase es final y el constructor es privado. Los métodos son static y se llaman directamente por su nombre de clase. Cada método devuelve el dato validado o lanza una excepción.',
234:'L. 6-11. validarTexto',
235:'Si texto es null, el operador || evita evaluar la segunda condición. trim quita espacios de los extremos e isEmpty comprueba si quedó algo escrito. Los espacios internos se conservan. El parámetro campo permite indicar qué dato falta.',
236:'L. 13-29. validarCorreo',
237:'Se normaliza el texto con toLowerCase y se comprueban las posiciones de la arroba y el último punto. Algunas comprobaciones adicionales detectan espacios y puntos consecutivos. Es una revisión básica de formato.',
238:'L. 31-36. validarImportePositivo',
239:'Este método recibe centavos enteros. Si el número es menor o igual a cero, se lanza IllegalArgumentException. El mismo método protege el precio de la membresía y el monto del pago.',
243:'src/utilidades/Validaciones.java, líneas 13 a 29',
244:'Prueba con ANA@CLUB.MX. validarTexto elimina espacios exteriores y toLowerCase devuelve ana@club.mx. La numeración de cada carácter empieza en cero.',
247:'En ana@club.mx, indexOf encuentra la arroba en la posición 3. lastIndexOf encuentra la última en la misma posición. Si ambas posiciones son distintas hay más de una arroba. Si la primera es -1, falta la arroba. Si es 0, falta el nombre.',
248:'El último punto',
249:'El punto de ana@club.mx está en la posición 8. Entre la arroba y ese punto aparece club. La condición punto <= arroba + 1 rechaza un dominio vacío. Se exigen al menos dos caracteres después del último punto.',
251:'Alcance de la comprobación',
252:'contains detecta espacios, dos puntos seguidos y combinaciones como @. o .@. startsWith detecta un punto al inicio. Estas reglas permiten explicar el uso de cadenas sin revisar todos los formatos posibles de internet. No comprueban que la cuenta exista.',
276:'Los dos pagos suman 35000 + 90000 = 125000 centavos. La búsqueda ANA encuentra dos nombres. Después de cambiar el plan de Ana, el pago anterior conserva su membresía original. La prueba comprueba que las dos referencias son distintas.'}
for i,t in updates.items():p[i].text=t
s='\n'.join(a.text for a in p)
print([line for line in s.splitlines() if re.search(r'BigDecimal|replace|matches|Locale|signum|setScale|strip\(|\.add\(|getPrecio\(|getMonto\(|split\(|calcularIngresos\b|isBlank|regular',line)])
D.save('output/FitControl-explicado.docx')
