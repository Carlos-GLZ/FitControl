import java.util.Scanner;
import excepciones.CupoLlenoException;
import modelo.Entrenador;
import modelo.Persona;
import modelo.Socio;
import sistema.Gimnasio;

public class Main {
    private final Scanner lector = new Scanner(System.in);
    private final Gimnasio gimnasio = new Gimnasio();

    public static void main(String[] args) {
        new Main().iniciar();
    }

    private void iniciar() {
        int opcion = 0;
        while (opcion != 4) {
            mostrarMenu();
            try {
                opcion = leerEntero("Opción: ");
                switch (opcion) {
                    case 1 -> registrarSocio();
                    case 2 -> registrarEntrenador();
                    case 3 -> mostrarPersonas();
                    case 4 -> System.out.println("Hasta luego.");
                    default -> System.out.println("Selecciona una opción del 1 al 4.");
                }
            } catch (IllegalArgumentException | CupoLlenoException error) {
                System.out.println("Error: " + error.getMessage());
            }
        }
        lector.close();
    }

    private void mostrarMenu() {
        System.out.println("""
                FITCONTROL
                1. Registrar socio
                2. Registrar entrenador
                3. Mostrar personas
                4. Salir
                """);
    }

    private void registrarSocio() throws CupoLlenoException {
        Socio socio = gimnasio.registrarSocio(
                leerTexto("Nombre: "), leerTexto("Correo: "));
        System.out.println("Socio registrado con ID " + socio.getId() + ".");
    }

    private void registrarEntrenador() throws CupoLlenoException {
        Entrenador entrenador = gimnasio.registrarEntrenador(
                leerTexto("Nombre: "), leerTexto("Correo: "), leerTexto("Especialidad: "));
        System.out.println("Entrenador registrado con ID " + entrenador.getId() + ".");
    }

    private void mostrarPersonas() {
        Persona[] personas = gimnasio.consultarPersonas();
        if (personas.length == 0) {
            System.out.println("No hay personas registradas.");
            return;
        }
        for (Persona persona : personas) {
            System.out.println(persona.obtenerResumen());
        }
    }

    private String leerTexto(String mensaje) {
        System.out.print(mensaje);
        return lector.nextLine();
    }

    private int leerEntero(String mensaje) {
        System.out.print(mensaje);
        try {
            return Integer.parseInt(lector.nextLine().trim());
        } catch (NumberFormatException error) {
            throw new IllegalArgumentException("Escribe un número válido.");
        }
    }
}
