package modelo;

public class Entrenador extends Persona {
    private final String especialidad;

    public Entrenador(String nombre, String correo, String especialidad) {
        super(nombre, correo);
        this.especialidad = validarTexto(especialidad, "especialidad");
    }

    @Override
    public String obtenerResumen() {
        return "Entrenador #" + getId() + " | " + getNombre() + " | " + getCorreo()
                + " | Especialidad: " + especialidad;
    }
}
