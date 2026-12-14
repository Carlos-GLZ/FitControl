from pathlib import Path
exec(Path('tmp/word/actual.py').read_text(encoding='utf8').rsplit('exec(s)',1)[0])
for a,b in [
('12 a 93','12 a 95'),('95-248','97-244'),('95-128','97-127'),('130-165','129-164'),('167-213','166-208'),('215-247','210-243'),
('227 a 248','222 a 244'),('227,247','222,243'),('95 a 128','97 a 127'),('95,117','97,116'),('160,165','159,164'),
('87-187','87-193'),('142-169','142-175'),('171-187','177-193'),('142 a 169','142 a 175'),('158,169','165,175'),('171 a 187','177 a 193'),('215 a 225','210 a 220'),('171,187','177,193'),('16-26','16-43'),('28-33','45-50'),
('El ciclo while continúa hasta que la opción 12 ejecuta break.', 'usarMenu repite el ciclo mientras opcion sea distinta de 12. Al elegir 12 se imprime la despedida y el ciclo termina.'),
('El grupo entre paréntesis acepta un punto o una coma y uno o más dígitos.', 'replace cambia la coma por un punto. El grupo entre paréntesis acepta un punto seguido por uno o más dígitos.'),
('El primer ciclo revisa las posiciones ocupadas. El segundo termina antes de total - 1 porque lee j + 1.', 'El índice i recorre las posiciones ocupadas. destino avanza solo al conservar una persona y nunca supera a i. Por eso se puede copiar dentro del mismo arreglo sin borrar al siguiente socio antes de leerlo.'),
('Si Luis no tiene pagos, el primer for localiza su referencia en 1. El for copia Diana desde 2 hasta 1.', 'Si Luis no tiene pagos, se permite su baja. Ana queda en 0. Cuando i vale 1, se omite a Luis y destino sigue valiendo 1. Al llegar a Diana, el ciclo la copia desde 2 hasta 1.'),
('Al regresar, el contador baja de 3 a 2.', 'Al regresar, el contador baja de 3 a 2.'),
('La condición pagos[i].getSocio()', 'En tienePagos, la condición pagos[i].getSocio()'),
('los métodos de registro y ejecutarOpcion hasta el catch de Main','los métodos de registro y ejecutarOpcion hasta el catch de usarMenu'),
('matches revisa la cadena completa con una expresión regular.', 'split separa el usuario y el dominio. Las comprobaciones se aplican por partes.'),
('La salida esperada es “Pruebas completadas.”','También se comprueban las bajas y el rechazo de correos inválidos. La salida esperada es “Pruebas completadas.”')
]:s=s.replace(a,b)
s=s.replace('def old(i,extra):',"""base[4][3]=textwrap.dedent('\\n'.join(src['Gimnasio'][166:174]))
base[10][4][2]=('16-43   validarCorreo','Primero se eliminan espacios exteriores y se convierte el texto a minúsculas. split separa la dirección por la arroba. Luego se comprueban el usuario, el dominio y su terminación. Es una comprobación de formato. No verifica que la cuenta exista.')
base[2][4][2]=('166-208   Búsquedas y listados','buscarSocio llama a requerirSocio para obtener un socio por ID o usa buscarSociosPorNombre para buscar coincidencias. mostrarPersonas imprime el resumen de cada objeto. mostrarMembresias imprime duración y precio. mostrarPagos consulta fecha, socio, plan e importe.')
def old(i,extra):""")
s=s[:s.index("page('Cómo interpretar el patrón")]+"""page('Cómo revisar un correo paso a paso','src/utilidades/Validaciones.java, líneas 16 a 43','Prueba con ANA.PAZ@CLUB-FIT.COM.MX. El método primero normaliza el texto y después comprueba cada parte de la dirección. Un error interrumpe la validación antes de modificar los datos del socio.')
snippet('Validaciones',16,24)
sub('Una sola arroba','split divide el correo en un arreglo de cadenas. partes[0] contiene ana.paz y partes[1] contiene club-fit.com.mx. El argumento -1 conserva las partes vacías. Así, ana@club.mx@ produce tres partes y se rechaza antes de continuar.')
sub('El nombre del usuario','matches permite letras, números y algunos símbolos. startsWith y endsWith comprueban los extremos. El usuario no puede comenzar ni terminar con un punto. contains detecta dos puntos seguidos en cualquier lugar de la dirección.')
snippet('Validaciones',31,38)
sub('Dominio y terminación','El segundo split divide el dominio por puntos. El ciclo revisa club-fit, com y mx. Cada palabra debe tener contenido y no puede empezar ni terminar con guion. La última se obtiene con length - 1 y debe incluir al menos dos letras, sin números ni símbolos.')
p('Para demostrarlo, edita el correo de un socio con la opción 13. Prueba primero ana@club.m y después ana@club.mx. Consulta la opción 6 después de cada intento para comprobar cuándo se guarda el cambio.')
"""+s[s.index('old(12,'):]
exec(s)

