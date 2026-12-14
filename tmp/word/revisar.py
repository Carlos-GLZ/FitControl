from pathlib import Path
p=Path('README.md')
s=p.read_text(encoding='utf8')
s=s[:s.index('Cada ejecución')]+'''## Cómo iniciar

- **Enter o 1** carga ocho registros de demostración. Hay cinco socios, un entrenador, un plan y un pago de $350. Prueba las opciones 6, 7, 9, 10 y 11. Con 8 y luego 2 busca ANA para encontrar a Ana y Diana.
- **2** inicia con todos los arreglos vacíos. Puedes capturar tus propios registros.
- La opción 12 cierra la sesión. Los datos solo se conservan en memoria.

'''+s[s.index('[Diagrama'):]
s=s.replace('1. Elige **11**','1. Elige **2** al iniciar y luego **11**').replace('En socios[totalSocios++] se usa el índice anterior al incremento.','Primero se guarda el objeto en socios[totalSocios]. Después totalSocios++ aumenta el contador.')
p.write_text(s,encoding='utf8')
p=Path('FitControl.svg')
s=p.read_text(encoding='utf-8-sig').replace('− $ OPCION_SALIR : int','− lector : Scanner').replace('height="122"','height="168"',1).replace('<path d="M0 76h320"', '<text x="14" y="86">− gimnasio : Gimnasio</text>\n<path d="M0 98h320"',1).replace('y="98">+ $ main(args : String[])</text>','y="120">+ $ main(args : String[])</text>\n<text x="14" y="142">− iniciar(), elegirInicio(), mostrarMenu()</text>').replace('height="320" fill="white" stroke="#006956"','height="334" fill="white" stroke="#006956"',1).replace('calcularIngresos()</text>','calcularIngresos()</text>\n<text x="14" y="318">+ cargarEjemplos()</text>')
p.write_text(s,encoding='utf8')
