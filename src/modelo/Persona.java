package modelo;

import utilidades.Validaciones;

public abstract class Persona {
    private static int siguienteId = 1;

    private final int id;
    private String nombre;
    private String correo;

    protected Persona(String nombre, String correo) {
        this.nombre = Validaciones.validarTexto(nombre, "nombre");
        this.correo = Validaciones.validarCorreo(correo);
        this.id = siguienteId;
        siguienteId++;
    }

    public final int getId() {
        return id;
    }

    public String getNombre() {
        return nombre;
    }

    public void setNombre(String nombre) {
        this.nombre = Validaciones.validarTexto(nombre, "nombre");
    }

    public String getCorreo() {
        return correo;
    }

    public void setCorreo(String correo) {
        this.correo = Validaciones.validarCorreo(correo);
    }

    public abstract String obtenerResumen();
}
