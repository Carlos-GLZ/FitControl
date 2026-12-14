import java.util.NoSuchElementException;
import java.util.Scanner;
import excepciones.CupoLlenoException;
import modelo.Entrenador;
import modelo.Membresia;
import modelo.Pago;
import modelo.Persona;
import modelo.Socio;
import sistema.Gimnasio;

public class Main {
    private final Scanner lector = new Scanner(System.in);
    private final Gimnasio gimnasio = new Gimnasio();

    public static void main(String[] args) {
        Main programa = new Main();
        programa.iniciar();
    }

    private void iniciar() {
        try {
            usarMenu();
        } catch (NoSuchElementException fin) {
            System.out.println("Fin de la entrada.");
        } finally {
            lector.close();
        }
    }

    private void usarMenu() {
        int opcion = 0;
        while (opcion != 12) {
            mostrarMenu();
            try {
                opcion = leerEntero("Selecciona una opción: ");
                ejecutarOpcion(opcion);
            } catch (IllegalArgumentException | CupoLlenoException error) {
                System.out.println("Error: " + error.getMessage());
            }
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
            case 12 -> System.out.println("Hasta luego.");
            case 13 -> editarPersona();
            case 14 -> eliminarPersona();
            default -> System.out.println("Selecciona una opción del 1 al 14.");
        }
    }

    private void editarPersona() {
        int id = leerEntero("ID del socio o entrenador: ");
        Persona persona = gimnasio.buscarPersona(id);
        System.out.println(persona.obtenerResumen());
        System.out.println("1. Nombre   2. Correo");
        if (persona instanceof Entrenador) {
            System.out.println("3. Especialidad");
        }
        int campo = leerEntero("Campo a editar: ");
        if (campo == 1) {
            persona.setNombre(leerTexto("Nuevo nombre: "));
        } else if (campo == 2) {
            persona.setCorreo(leerTexto("Nuevo correo: "));
        } else if (campo == 3 && persona instanceof Entrenador entrenador) {
            entrenador.setEspecialidad(leerTexto("Nueva especialidad: "));
        } else {
            throw new IllegalArgumentException("Campo inválido.");
        }
        System.out.println("Datos actualizados: " + persona.obtenerResumen());
    }

    private void eliminarPersona() {
        int id = leerEntero("ID del socio o entrenador: ");
        System.out.println(gimnasio.buscarPersona(id).obtenerResumen());
        if (leerTexto("¿Confirmas la baja? (s/n): ").equalsIgnoreCase("s")) {
            gimnasio.eliminarPersona(id);
            System.out.println("Baja realizada.");
        } else {
            System.out.println("Baja cancelada.");
        }
    }

    private void registrarSocio() throws CupoLlenoException {
        String nombre = leerTexto("Nombre del socio: ");
        String correo = leerTexto("Correo: ");
        Socio socio = gimnasio.registrarSocio(nombre, correo);
        System.out.println("Socio registrado con ID " + socio.getId() + ".");
    }

    private void registrarEntrenador() throws CupoLlenoException {
        String nombre = leerTexto("Nombre del entrenador: ");
        String correo = leerTexto("Correo: ");
        String especialidad = leerTexto("Especialidad: ");
        Entrenador entrenador = gimnasio.registrarEntrenador(nombre, correo, especialidad);
        System.out.println("Entrenador registrado con ID " + entrenador.getId() + ".");
    }

    private void registrarMembresia() throws CupoLlenoException {
        String nombre = leerTexto("Nombre de la membresía: ");
        int dias = leerEntero("Duración en días: ");
        int precioCentavos = leerImporte("Precio: ");
        Membresia membresia = gimnasio.registrarMembresia(nombre, dias, precioCentavos);
        System.out.println("Membresía registrada con ID " + membresia.getId() + ".");
    }

    private void asignarMembresia() {
        int idSocio = leerEntero("ID del socio: ");
        int idMembresia = leerEntero("ID de la membresía: ");
        gimnasio.asignarMembresia(idSocio, idMembresia);
        System.out.println("Membresía asignada.");
    }

    private void registrarPago() throws CupoLlenoException {
        int idSocio = leerEntero("ID del socio: ");
        int montoCentavos = leerImporte("Monto del pago: ");
        Pago pago = gimnasio.registrarPago(idSocio, montoCentavos);
        System.out.println("Pago registrado con ID " + pago.getId() + ".");
    }

    private void buscarSocio() {
        int tipo = leerEntero("Buscar por 1. ID o 2. Nombre: ");
        if (tipo == 1) {
            int id = leerEntero("ID del socio: ");
            Socio socio = gimnasio.requerirSocio(id);
            System.out.println(socio.obtenerResumen());
        } else if (tipo == 2) {
            String nombre = leerTexto("Nombre o parte del nombre: ");
            mostrarPersonas(gimnasio.buscarSociosPorNombre(nombre));
        } else {
            System.out.println("Selecciona 1 o 2.");
        }
    }

    private void mostrarPersonas(Persona[] personas) {
        if (personas.length == 0) {
            System.out.println("No hay resultados.");
        }
        for (Persona persona : personas) {
            System.out.println(persona.obtenerResumen());
        }
    }

    private void mostrarMembresias(Membresia[] membresias) {
        if (membresias.length == 0) {
            System.out.println("No hay membresías registradas.");
        }
        for (Membresia membresia : membresias) {
            System.out.println("Membresía #" + membresia.getId() + " | " + membresia.getNombre()
                    + " | " + membresia.getDuracionDias() + " días | $" + mostrarDinero(membresia.getPrecioCentavos()));
        }
    }

    private void mostrarPagos(Pago[] pagos) {
        if (pagos.length == 0) {
            System.out.println("No hay pagos registrados.");
        }
        for (Pago pago : pagos) {
            System.out.println("Pago #" + pago.getId() + " | " + pago.getFecha()
                    + " | Socio #" + pago.getSocio().getId() + " " + pago.getSocio().getNombre()
                    + " | " + pago.getMembresia().getNombre() + " | $" + mostrarDinero(pago.getMontoCentavos()));
        }
    }

    private void mostrarReporte() {
        int totalSocios = gimnasio.consultarSocios().length;
        int sociosConMembresia = gimnasio.contarSociosConMembresia();
        System.out.println("Socios: " + totalSocios);
        System.out.println("Socios con membresía: " + sociosConMembresia);
        System.out.println("Socios sin membresía: " + (totalSocios - sociosConMembresia));
        System.out.println("Entrenadores: " + gimnasio.consultarEntrenadores().length);
        System.out.println("Membresías: " + gimnasio.consultarMembresias().length);
        System.out.println("Pagos: " + gimnasio.consultarPagos().length);
        System.out.println("Ingresos: $" + mostrarDinero(gimnasio.calcularIngresosCentavos()));
    }

    private String leerTexto(String mensaje) {
        System.out.print(mensaje);
        return lector.nextLine().trim();
    }

    private int leerEntero(String mensaje) {
        return convertirEntero(leerTexto(mensaje));
    }

    private int convertirEntero(String texto) {
        try {
            return Integer.parseInt(texto);
        } catch (NumberFormatException error) {
            throw new IllegalArgumentException("Número inválido o demasiado grande.");
        }
    }

    // 12.50 pesos se guardan como 1250 centavos.
    private int leerImporte(String mensaje) {
        String texto = leerTexto(mensaje);
        if (texto.isEmpty() || texto.startsWith("-") || texto.startsWith("+")) {
            throw new IllegalArgumentException("Escribe un importe positivo sin signo.");
        }
        int separador = texto.indexOf(".");
        if (separador == -1) {
            separador = texto.indexOf(",");
        }

        if (separador == -1) {
            return convertirEntero(texto + "00");
        }

        String pesos = texto.substring(0, separador);
        String centavos = texto.substring(separador + 1);
        if (centavos.length() == 1) {
            centavos = centavos + "0";
        }
        if (pesos.isEmpty() || centavos.length() != 2) {
            throw new IllegalArgumentException("Escribe un importe como 350 o 350.50.");
        }
        return convertirEntero(pesos + centavos);
    }

    private String mostrarDinero(long totalCentavos) {
        long pesos = totalCentavos / 100;
        long centavos = totalCentavos % 100;
        if (centavos < 10) {
            return pesos + ".0" + centavos;
        }
        return pesos + "." + centavos;
    }
}
