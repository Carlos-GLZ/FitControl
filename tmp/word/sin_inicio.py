from pathlib import Path
import re
from docx import Document
def read(file):return Path(file).read_text(encoding='utf-8-sig')
def save(file,s):Path(file).write_text(s,encoding='utf8')
m='src/Main.java'
s=read(m)
if 'elegirInicio' in s:
 s=s.replace('            elegirInicio();\n','').replace('        } catch (CupoLlenoException error) {\n            System.out.println(error.getMessage());\n','')
 s=s[:s.index('    private void elegirInicio')]+s[s.index('    private void usarMenu'):]
 save(m,s)
g='src/sistema/Gimnasio.java'
s=read(g)
if 'cargarEjemplos' in s:save(g,s[:s.index('    // Solo se llama al iniciar')].rstrip()+'\n}\n')
t='pruebas/PruebaFitControl.java'
s=read(t)
if 'Gimnasio demo' in s:save(t,s[:s.index('        Gimnasio demo')]+s[s.index('        probarCorreos();'):])
save('FitControl.svg',read('FitControl.svg').replace('iniciar(), elegirInicio(), usarMenu()','iniciar(), usarMenu(), mostrarMenu()').replace('+ cargarEjemplos()', '+ contarSociosConMembresia() : int'))
r=read('README.md')
r=r[:r.index('## Cómo iniciar')]+'''## Cómo iniciar

Al ejecutar Main aparece el menú con todos los registros en cero. Usa la opción 1 para agregar tu primer socio. La opción 12 cierra la sesión. Los registros solo se conservan en memoria mientras el programa está abierto.

'''+r[r.index('## Precios'):]
save('README.md',r.replace('Demostración desde cero','Práctica desde cero').replace('Elige **2** al iniciar y luego **11**','Elige **11**'))
D=Document('tmp/word/antesInicio.docx')
p=D.paragraphs
delta=48-next(i for i,l in enumerate(read(m).splitlines(),1) if 'private void usarMenu' in l)
for i in [25,38,41,43,45,47,52,62,54,64,209]:
 if i in [54,64,209]:
  p[i].text=re.sub(r'(?m)^\d{3}',lambda m:f'{int(m[0])-delta:03}',p[i].text)
 else:p[i].text=re.sub(r'\d+',lambda m:str(int(m[0])-delta) if int(m[0])>=48 else m[0],p[i].text)
p[219].text=re.sub(r'\d+',lambda m:str(int(m[0])-delta) if int(m[0])>=209 else m[0],p[219].text)
p[4].text=p[4].text.replace('Ejecuta Main y elige 2 para empezar vacío.', 'Ejecuta Main.')
p[6].text=p[6].text.split(' Este recorrido')[0]
p[11].text='Cada sesión comienza con los arreglos vacíos. Los registros se guardan en memoria y se pierden al cerrar el programa. Los ejemplos de PruebaFitControl solo existen durante la ejecución de esa clase.'
p[24].text='3. Main y el inicio del programa'
p[30].text='Por qué el menú aparece de inmediato'
p[31].text='iniciar llama directamente a usarMenu. La clase Gimnasio crea los cuatro arreglos vacíos. Los contadores empiezan en cero. Los primeros registros se crean al elegir las opciones del menú y completar los datos.'
p[35].text='El catch dentro del ciclo muestra errores de captura o de cupo y permite continuar. Si se termina la entrada, iniciar captura NoSuchElementException. El bloque finally cierra el lector al terminar.'
p[36].text='Para practicar, elige 11 y comprueba los totales iniciales. Registra un socio con la opción 1 y repite el reporte. Verás un socio sin membresía e ingresos de $0.00.'
p[263].text='Registra cuatro entrenadores con la opción 2. Intenta añadir un quinto. Consulta la opción 7, elimina uno con la 14 y repite el alta.'
for i in [207,285,287]:p[i].text=p[i].text.replace('En el modo vacío registra','Registra').replace('En modo vacío registra','Registra').replace('En modo vacío, cambia','Cambia')
p[293].text=p[293].text.replace('El inicio con Enter cumple la rúbrica de datos precargados. La opción 2 permite practicar desde cero.', 'El programa inicia vacío. Esta versión omite los datos precargados que pide la rúbrica original.')
D.save('output/FitControl-explicado.docx')
print(delta)
