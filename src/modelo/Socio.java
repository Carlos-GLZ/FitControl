package modelo;

public class Socio extends Persona {
    private Membresia membresiaActual;

    public Socio(String nombre, String correo) {
        super(nombre, correo);
    }

    public Membresia getMembresiaActual() {
        return membresiaActual;
    }

    public void asignarMembresia(Membresia membresia) {
        if (membresia == null) {
            throw new IllegalArgumentException("Selecciona una membresía para el socio.");
        }
        this.membresiaActual = membresia;
    }

    @Override
    public String obtenerResumen() {
        String nombreMembresia = "Sin membresía";
        if (membresiaActual != null) {
            nombreMembresia = membresiaActual.getNombre();
        }
        return "Socio #" + getId() + " | " + getNombre() + " | " + getCorreo()
                + " | " + nombreMembresia;
    }
}
