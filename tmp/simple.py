from pathlib import Path
import re
p=Path('src/Main.java')
s=p.read_text(encoding='utf8')
tail=s[s.index('    private static void editarPersona'):]
tail=tail.replace('private static ', 'private ').replace('Scanner lector, Gimnasio gimnasio','').replace('Scanner lector, ','').replace('(lector, ','(').replace('mostrarReporte(Gimnasio gimnasio)','mostrarReporte()')
tail=tail.replace('Persona persona = gimnasio.buscarPersona(leerEntero("ID del socio o entrenador: "));','int id = leerEntero("ID del socio o entrenador: ");\n        Persona persona = gimnasio.buscarPersona(id);')
tail=tail.replace('if (!(persona instanceof Entrenador entrenador)) {\n                    throw new IllegalArgumentException("Solo los entrenadores tienen especialidad.");\n                }\n                entrenador.setEspecialidad(leerTexto("Nueva especialidad: "));','if (persona instanceof Entrenador entrenador) {\n                    entrenador.setEspecialidad(leerTexto("Nueva especialidad: "));\n                } else {\n                    throw new IllegalArgumentException("Solo los entrenadores tienen especialidad.");\n                }')
tail=tail[:tail.index('        switch (tipo)')]+'''        if (tipo == 1) {
            int id = leerEntero("ID del socio: ");
            Socio socio = gimnasio.buscarSocioPorId(id);
            if (socio == null) {
                System.out.println("No se encontró el socio.");
            } else {
                System.out.println(socio.obtenerResumen());
            }
        } else if (tipo == 2) {
            String nombre = leerTexto("Nombre o parte del nombre: ");
            mostrarPersonas(gimnasio.buscarSociosPorNombre(nombre));
        } else {
            System.out.println("Selecciona 1 o 2.");
        }
    }

'''+tail[tail.index('    private void mostrarPersonas'):]
tail=tail.replace('Persona[] personas, String mensajeVacio','Persona[] personas').replace('System.out.println(mensajeVacio);','System.out.println("No hay resultados.");')
head=s[:s.index('    private static final')].replace('import java.nio.charset.StandardCharsets;\n','')
head+='''    private final Scanner lector = new Scanner(System.in);
    private final Gimnasio gimnasio = new Gimnasio();

    public static void main(String[] args) {
        Main programa = new Main();
        programa.iniciar();
    }

    private void iniciar() {
        try {
            elegirInicio();
            while (true) {
                mostrarMenu();
                try {
                    int opcion = leerEntero("Selecciona una opción: ");
                    if (opcion == 12) {
                        break;
                    }
                    ejecutarOpcion(opcion);
                } catch (IllegalArgumentException | CupoLlenoException error) {
                    System.out.println("Error: " + error.getMessage());
                }
            }
        } catch (NoSuchElementException fin) {
            System.out.println("Fin de la entrada.");
        } catch (CupoLlenoException error) {
            System.out.println(error.getMessage());
        } finally {
            lector.close();
        }
        System.out.println("Hasta luego.");
    }

    private void elegirInicio() throws CupoLlenoException {
        System.out.println("FITCONTROL   1. Demostración (Enter)   2. Empezar vacío");
        String opcion = leerTexto("Elige cómo iniciar: ");
        while (!opcion.isEmpty() && !opcion.equals("1") && !opcion.equals("2")) {
            opcion = leerTexto("Escribe 1 o 2: ");
        }
        if (!opcion.equals("2")) {
            gimnasio.cargarEjemplos();
        }
    }

    private void mostrarMenu() {
        System.out.println("""
                
                FITCONTROL - GIMNASIO
                 1. Registrar socio             6. Mostrar socios
                 2. Registrar entrenador        7. Mostrar entrenadores
                 3. Registrar membresía         8. Buscar socio
                 4. Asignar membresía           9. Mostrar membresías
                 5. Registrar pago             10. Historial de pagos

                11. Reporte general            13. Editar persona
                12. Salir                      14. Eliminar persona
                """);
    }

    private void ejecutarOpcion(int opcion) throws CupoLlenoException {
        switch (opcion) {
            case 1 -> registrarSocio();
            case 2 -> registrarEntrenador();
            case 3 -> registrarMembresia();
            case 4 -> asignarMembresia();
            case 5 -> registrarPago();
            case 6 -> mostrarPersonas(gimnasio.consultarSocios());
            case 7 -> mostrarPersonas(gimnasio.consultarEntrenadores());
            case 8 -> buscarSocio();
            case 9 -> mostrarMembresias(gimnasio.consultarMembresias());
            case 10 -> mostrarPagos(gimnasio.consultarPagos());
            case 11 -> mostrarReporte();
            case 13 -> editarPersona();
            case 14 -> eliminarPersona();
            default -> System.out.println("Selecciona una opción del 1 al 14.");
        }
    }

'''
p.write_text((head+tail).replace('\n                \n','\n\n'),encoding='utf8')
p=Path('src/sistema/Gimnasio.java')
s=p.read_text(encoding='utf8')
s=re.sub(r'(\w+)\[(\w+)\+\+\] = (\w+);',r'\1[\2] = \3;\n        \2++;',s)
s=s.replace('resultados[encontrados] = socios[i];','resultados[encontrados] = socios[i];').replace('resultados[encontrados++] = socios[i];','resultados[encontrados] = socios[i];\n                encontrados++;')
s=s.replace('Pago pago = new Pago(requerirSocio(idSocio), monto);','Socio socio = requerirSocio(idSocio);\n        Pago pago = new Pago(socio, monto);')
s=s[:s.index('        int posicion = 0;')]+'''        for (int i = 0; i < total; i++) {
            if (personas[i] == persona) {
                // Los siguientes ocupan el lugar que dejó libre la persona.
                for (int j = i; j < total - 1; j++) {
                    personas[j] = personas[j + 1];
                }
                personas[total - 1] = null;
                return;
            }
        }
    }

'''+s[s.index('    public int contarSocios'):]
s=s.rstrip()[:-1]+'''
    // Solo se llama al iniciar en modo demostración.
    public void cargarEjemplos() throws CupoLlenoException {
        Membresia plan = registrarMembresia("Mensual", 30, new BigDecimal("350"));
        Socio ana = registrarSocio("Ana Torres", "ana@example.com");
        registrarSocio("Luis Vega", "luis@example.com");
        registrarSocio("Diana Ruiz", "diana@example.com");
        registrarSocio("Carlos Luna", "carlos@example.com");
        registrarSocio("Sofía López", "sofia@example.com");
        registrarEntrenador("Marco Gil", "marco@example.com", "Fuerza");
        ana.asignarMembresia(plan);
        registrarPago(ana.getId(), plan.getPrecio());
    }
}
'''
p.write_text(s,encoding='utf8')
for name in ['Persona','Membresia','Pago','Socio']:
 p=Path('src/modelo/'+name+'.java')
 s=p.read_text(encoding='utf8').replace('this.id = siguienteId++;','this.id = siguienteId;\n        siguienteId++;')
 s=s.replace('''String nombreMembresia = membresiaActual == null
                ? "Sin membresía"
                : membresiaActual.getNombre();''','''String nombreMembresia = "Sin membresía";
        if (membresiaActual != null) {
            nombreMembresia = membresiaActual.getNombre();
        }''')
 p.write_text(s,encoding='utf8')
p=Path('src/utilidades/Validaciones.java')
s=p.read_text(encoding='utf8')
s=s[:s.index('        if (!valor.matches')]+r'''        // El correo tiene un usuario, una arroba y un dominio.
        String usuario = "[a-z0-9_%+-]+";
        String nombre = usuario + "(\\." + usuario + ")*";
        String dominio = "([a-z0-9]+(-[a-z0-9]+)*\\.)+[a-z]{2,}";
        if (!valor.matches(nombre + "@" + dominio)) {
'''+s[s.index('            throw new IllegalArgumentException("Correo'):]
p.write_text(s,encoding='utf8')
