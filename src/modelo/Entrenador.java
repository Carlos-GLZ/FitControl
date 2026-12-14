package modelo;

import utilidades.Validaciones;

public class Entrenador extends Persona {
    private String especialidad;

    public Entrenador(String nombre, String correo, String especialidad) {
        super(nombre, correo);
        this.especialidad = Validaciones.validarTexto(especialidad, "especialidad");
    }

    public String getEspecialidad() {
        return especialidad;
    }

    public void setEspecialidad(String especialidad) {
        this.especialidad = Validaciones.validarTexto(especialidad, "especialidad");
    }

    @Override
    public String obtenerResumen() {
        return "Entrenador #" + getId() + " | " + getNombre() + " | " + getCorreo()
                + " | Especialidad: " + getEspecialidad().toUpperCase();
    }
}
