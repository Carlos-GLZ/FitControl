import excepciones.CupoLlenoException;
import modelo.Entrenador;
import modelo.Persona;
import modelo.Socio;
import sistema.Gimnasio;

public class PruebaFitControl {
    public static void main(String[] args) throws CupoLlenoException {
        Gimnasio gimnasio = new Gimnasio();
        Socio socio = gimnasio.registrarSocio("Ana Torres", "ana@example.com");
        Entrenador entrenador = gimnasio.registrarEntrenador(
                "Luis Vega", "luis@example.com", "Fuerza");

        assert socio.getId() != entrenador.getId();
        Persona[] personas = gimnasio.consultarPersonas();
        assert personas.length == 2;
        assert personas[0].obtenerResumen().startsWith("Socio #");
        assert personas[1].obtenerResumen().contains("Especialidad: Fuerza");

        personas[0] = entrenador;
        assert gimnasio.consultarPersonas()[0] == socio;

        try {
            gimnasio.registrarSocio(" ", "ana@example.com");
            throw new AssertionError("Se aceptó un nombre vacío.");
        } catch (IllegalArgumentException esperado) {
            assert gimnasio.consultarPersonas().length == 2;
        }

        for (int i = 0; i < 8; i++) {
            gimnasio.registrarSocio("Socio " + i, "socio" + i + "@example.com");
        }
        try {
            gimnasio.registrarEntrenador("Eva", "eva@example.com", "Yoga");
            throw new AssertionError("Se excedió el cupo.");
        } catch (CupoLlenoException esperado) {
            assert gimnasio.consultarPersonas().length == 10;
        }

        System.out.println("Pruebas completadas.");
    }
}
