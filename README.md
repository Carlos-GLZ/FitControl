# FitControl · Gestión de gimnasio

Aplicación de consola para Java 21, sin dependencias externas. En IntelliJ abre la carpeta, selecciona el JDK 21 y ejecuta Main. Desde PowerShell, en la raíz del proyecto, usa estos comandos.

```powershell
javac -encoding UTF-8 -d out -sourcepath src src/Main.java
java -cp out Main
```

## Cómo iniciar

Al ejecutar Main aparece el menú con todos los registros en cero. Usa la opción 1 para agregar tu primer socio. La opción 12 cierra la sesión. Los registros solo se conservan en memoria mientras el programa está abierto.

## Precios y pagos

Escribe el importe en pesos sin signo ni separador de miles. Puedes usar `350`, `12.50` o `12,5`. Se admiten hasta dos decimales y un máximo de $21,474,836.47 por operación. El programa guarda los centavos en un entero. Por ejemplo, $12.50 son 1250 centavos. La suma usa un entero de mayor capacidad para poder acumular los 200 pagos.

[Diagrama de clases](FitControl.svg) · [Guía del código](output/pdf/FitControl.pdf)

## Práctica desde cero

1. Elige **11** y verifica que los totales están en cero.
2. Registra dos socios con **1**. Para practicar la búsqueda con **8** y **2** puedes usar Ana y Diana y buscar ANA.
3. Crea un plan con **3**. Usa **4** para asignarlo al primer socio mediante los IDs que muestra el programa. Registra un abono con **5** y revisa **10** y **11**.
4. Edita el segundo socio con **13** y elimínalo con **14**. El primero conserva su historial y no se puede borrar mientras tenga pagos.
5. Registra cuatro entrenadores con **2**. El quinto intento lanza CupoLlenoException. Consulta **7** y sal con **12**.

## Preguntas para la defensa

- **¿Dónde ocurre el polimorfismo?** En Main.mostrarPersonas, la variable de tipo Persona puede referirse a un Socio o Entrenador. Java elige obtenerResumen según el objeto en ejecución. Quitar @Override conserva el comportamiento si la firma coincide. La anotación ayuda a detectar errores de firma. Como el método es abstracto, ambas clases concretas deben implementarlo.
- **¿Qué hace super?** Los constructores de Socio y Entrenador llaman al constructor de Persona para validar nombre y correo y asignar el ID al mismo objeto.
- **¿Por qué static?** Persona.siguienteId se comparte entre socios y entrenadores. Si fuera un campo de instancia inicializado en 1, cada persona empezaría con el mismo ID. Pago y Membresia tienen contadores independientes.
- **¿Qué protege final?** Persona.getId no se puede sobrescribir. Los IDs son de solo lectura. Los campos editables tienen setters validados. El método asignarMembresia valida el cambio de plan. Pago conserva la referencia al plan que se pagó y Membresia es inmutable. El nombre mostrado del socio refleja futuras ediciones porque Pago guarda una referencia al socio.
- **¿Cómo se evita salir del arreglo?** Gimnasio.verificarCupo compara el contador con length antes de insertar. Primero se guarda el objeto en socios[totalSocios]. Después totalSocios++ aumenta el contador. Al eliminar se desplazan las referencias y se limpia el último lugar con null. Arrays.copyOf copia las referencias ocupadas. Los objetos siguen siendo los mismos.
- **¿Cómo se maneja un error?** throw lanza la excepción y throws declara que puede propagarse. Main captura el error y vuelve al menú. El bloque finally cierra el lector al terminar. Una entrada como abc en el menú provoca NumberFormatException, que convertirEntero traduce en un mensaje.
- **¿Qué puedo modificar en vivo?** En Gimnasio.buscarSociosPorNombre cambia contains por startsWith y repite la búsqueda ANA. Solo aparecerá Ana. Restablece contains para recuperar la búsqueda parcial. Para cambiar el cupo modifica MAX_ENTRENADORES y vuelve a compilar.

## Pruebas automáticas

Ejecuta con -ea para activar las comprobaciones assert.

```powershell
javac -encoding UTF-8 -Xlint:all -d out -sourcepath src src/Main.java pruebas/PruebaFitControl.java
java -ea -cp out PruebaFitControl
```
