from pathlib import Path
import re
w=Path('tmp/word')
s=(w/'build.py').read_text(encoding='utf8')+'\n'+(w/'end.py').read_text(encoding='utf8')
s=s[:s.index('old(2,')]+"""page('Main y los dos modos de inicio','src/Main.java, líneas 12 a 93','Java entra en el método estático main. La instrucción new Main() crea un objeto que tiene su propio lector de teclado y su propio gimnasio. programa.iniciar() pone en marcha la sesión.')
snippet('Main',12,19)
sub('Por qué los métodos usan el mismo gimnasio','lector y gimnasio son campos privados. Los métodos de Main pueden utilizarlos directamente. final impide que se sustituyan estas referencias. El contenido del gimnasio puede cambiar en cada operación.')
sub('Cómo se cargan los ejemplos','elegirInicio lee una línea. Con 2 termina mediante return y deja vacíos los arreglos. Con 1 o Enter llama a cargarEjemplos. Ese método utiliza las altas normales para registrar cinco socios, un entrenador, una membresía y un pago. Al asociar el plan a Ana se reutiliza el mismo plan del catálogo.')
sub('Cómo se repite el menú','mostrarMenu imprime las opciones. El ciclo while continúa hasta que la opción 12 ejecuta break. ejecutarOpcion usa switch para seleccionar un método. Por ejemplo, la opción 6 entrega los socios a mostrarPersonas. Una opción fuera del rango llega a default.')
sub('Qué pasa cuando algo falla','El catch dentro del ciclo muestra errores de captura o de cupo y permite continuar. El bloque externo se ocupa del fin de la entrada y de un posible error de cupo al cargar ejemplos. finally cierra el lector al terminar.')
p('Para la defensa, abre la opción 11 en ambos modos. Con ejemplos hay ingresos de $350.00 y en la sesión vacía aparecen $0.00.')
"""+s[s.index('old(3,'):]
changes={'Ejecuta Main en una sesión nueva.':'Ejecuta Main y elige 2 para empezar vacío.','Cada ejecución de Main empieza vacía.':'Con Enter se cargan ocho registros de demostración.','La versión actual empieza vacía por elección, aunque la rúbrica original pide registros precargados.':'El inicio con Enter cumple la rúbrica de datos precargados. La opción 2 permite practicar desde cero.','En una sesión nueva registra':'En el modo vacío registra','Elige 1 y registra':'En el menú elige 1 y registra','Registra un entrenador con nombre':'Empieza vacío y registra un entrenador con nombre','Cambia MAX_ENTRENADORES de 4 a 2.':'En modo vacío, cambia MAX_ENTRENADORES de 4 a 2 antes de ejecutar.','Registra a Ana y Diana.':'En modo vacío registra a Ana y Diana.','El segundo':'El segundo','Si Luis no tiene pagos, el while':'Si Luis no tiene pagos, el primer for','El operador && detiene la evaluación si posicion ya alcanzó total. Así se evita leer una casilla inexistente. El for debe terminar antes de total - 1 porque usa i + 1.':'El primer ciclo revisa las posiciones ocupadas. El segundo termina antes de total - 1 porque lee j + 1. return finaliza la operación tras quitar a la persona.','En socios[totalSocios++] se utiliza el valor anterior del contador como índice. Partiendo de cero, se elige la posición 0 y el contador pasa a 1. Se guarda la referencia a Ana.':'socios[totalSocios] = socio guarda la referencia de Ana en el índice 0. La línea siguiente, totalSocios++, aumenta el contador a 1.','Si cambiaras a ++totalSocios,':'Si aumentaras el contador antes de guardar,','215 a 236':'227 a 248','83 a 115':'95 a 128','30 a 49':'30 a 51','82 a 109':'87 a 116','135 a 164':'142 a 169','166 a 182':'171 a 187','203 a 213':'215 a 225','16 a 29':'16 a 33','La primera clase de caracteres':'La variable usuario representa un segmento. La primera clase de caracteres'}
for a,b in changes.items():s=s.replace(a,b)
for a,b in [('36,41','36,42'),('30,41','30,42'),('215,235','227,247'),('83,102','95,117'),('99,109','104,116'),('151,164','158,169'),('146,151','160,165'),('59,64','62,69'),('16,29','16,30'),('166,182','171,187')]:s=s.replace(','+a+')',','+b+')')
s=s.replace("'Validaciones',16,30","'Validaciones',16,33")
s=s.replace(' if i==7:code=', ''' if i==7:code=''')
s=s.replace(" p(code,'Fuente')", """ p(code,'Fuente')""")
insert="""
for entry in base:
 for j in [0,2,3,5]:
  entry[j]=entry[j].replace('this.id = siguienteId++;','this.id = siguienteId;\\n    siguienteId++;').replace('socios[totalSocios++] = socio;', 'socios[totalSocios] = socio;\\ntotalSocios++;')
base[2][0]='src/Main.java, líneas 95-248'
base[3][0]='src/sistema/Gimnasio.java, líneas 1-85'
base[4][0]='src/sistema/Gimnasio.java, líneas 87-187'
base[4][3]='\\n'.join(src['Gimnasio'][160:164])
base[3][5]='Con totalSocios igual a 0, se guarda el primer socio en la casilla 0. En la siguiente línea se suma uno al contador. El siguiente socio ocupará el índice 1.'
base[11][4][2]=('Cómo provocar la excepción','Elige 2 al iniciar. Registra cuatro entrenadores con la opción 2 del menú. Intenta añadir un quinto. Consulta la opción 7, elimina uno con la 14 y repite el alta. En el modo de demostración ya hay un entrenador, por lo que solo caben tres más.')
for i,ranges in {3:['95-128','130-165','167-213','215-247'],4:['15-28','','30-69','71-85'],5:['87-116','118-140','142-169','171-187'],6:['1-11','12-17','19-37','39'],7:['1-8','10-19','21-29'],9:['1-13','14-23','25-39',''],10:['1-15','16-30','32-50',''],11:['1-8','9-14','16-26','28-33']}.items():
 for k,r in enumerate(ranges):
  label,body=base[i-1][4][k]
  if r:label=re.sub(r'^[0-9-]+',r,label)
  body=body.replace('El operador condicional evalúa si falta la membresía. En ese caso elige el texto Sin membresía. En caso contrario llama a getNombre sobre el plan.', 'El texto inicial es Sin membresía. El if solo sustituye ese texto por el nombre del plan si la referencia es distinta de null.')
  base[i-1][4][k]=(label,body)
"""
s=s.replace('def old(i,extra):',insert+'\ndef old(i,extra):')
s=s.replace("D.save('output/FitControl-explicado.docx')","D.save('output/FitControl-explicado.docx')")
s=s.replace("snippet('Pago',16,30)","snippet('Pago',20,24)").replace('con la versión del proyecto que empieza vacía','en el modo vacío').replace("base[4][3]='\\n'.join(src['Gimnasio'][160:164])","base[4][3]=textwrap.dedent('\\n'.join(src['Gimnasio'][161:165]))")
exec(s)
