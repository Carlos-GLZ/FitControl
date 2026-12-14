# FitControl

Aplicación de consola sencilla para registrar socios y entrenadores. Requiere Java 21 y no usa dependencias externas.

[Diagrama de clases](FitControl.svg)

[Guía del proyecto en PDF](output/pdf/FitControl.pdf)

## Ejecutar

Desde PowerShell, en la carpeta del proyecto:

```powershell
javac -encoding UTF-8 -d out -sourcepath src src/Main.java
java -cp out Main
```

El programa permite registrar personas y mostrar sus datos. El arreglo admite hasta 10 registros.

## Conceptos de Java

- **POO:** `Persona` es la clase base; `Socio` y `Entrenador` heredan de ella. `obtenerResumen` se implementa en cada clase y se invoca mediante referencias `Persona`.
- **`static`:** `Persona.siguienteId` comparte la numeración entre todos los objetos.
- **`final`:** los IDs y datos de cada persona no cambian; el tamaño máximo y la clase `Gimnasio` también son fijos.
- **Arreglos:** `Gimnasio` almacena personas en un arreglo de tamaño limitado y entrega una copia de los registros.
- **`String`:** nombres, correos, especialidades y mensajes.
- **Excepciones:** los datos vacíos lanzan `IllegalArgumentException`; superar el cupo lanza `CupoLlenoException`.

## Pruebas

```powershell
javac -encoding UTF-8 -Xlint:all -d out -sourcepath src src/Main.java pruebas/PruebaFitControl.java
java -ea -cp out PruebaFitControl
```
