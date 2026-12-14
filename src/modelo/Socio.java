package modelo;

public class Socio extends Persona {
    public Socio(String nombre, String correo) {
        super(nombre, correo);
    }

    @Override
    public String obtenerResumen() {
        return "Socio #" + getId() + " | " + getNombre() + " | " + getCorreo();
    }
}
