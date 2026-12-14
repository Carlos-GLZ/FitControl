package sistema;

import java.util.Arrays;
import excepciones.CupoLlenoException;
import modelo.Entrenador;
import modelo.Persona;
import modelo.Socio;

public final class Gimnasio {
    private static final int MAX_PERSONAS = 10;

    private final Persona[] personas = new Persona[MAX_PERSONAS];
    private int totalPersonas;

    public Socio registrarSocio(String nombre, String correo) throws CupoLlenoException {
        verificarCupo();
        Socio socio = new Socio(nombre, correo);
        agregarPersona(socio);
        return socio;
    }

    public Entrenador registrarEntrenador(String nombre, String correo, String especialidad)
            throws CupoLlenoException {
        verificarCupo();
        Entrenador entrenador = new Entrenador(nombre, correo, especialidad);
        agregarPersona(entrenador);
        return entrenador;
    }

    public Persona[] consultarPersonas() {
        return Arrays.copyOf(personas, totalPersonas);
    }

    private void verificarCupo() throws CupoLlenoException {
        if (totalPersonas == personas.length) {
            throw new CupoLlenoException("Se alcanzó el máximo de " + personas.length + " personas.");
        }
    }

    private void agregarPersona(Persona persona) {
        personas[totalPersonas] = persona;
        totalPersonas++;
    }
}
