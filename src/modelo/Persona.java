package modelo;

public abstract class Persona {
    private static int siguienteId = 1;

    private final int id;
    private final String nombre;
    private final String correo;

    protected Persona(String nombre, String correo) {
        this.nombre = validarTexto(nombre, "nombre");
        this.correo = validarTexto(correo, "correo");
        this.id = siguienteId++;
    }

    protected static String validarTexto(String texto, String campo) {
        if (texto == null || texto.trim().isEmpty()) {
            throw new IllegalArgumentException("El " + campo + " es obligatorio.");
        }
        return texto.trim();
    }

    public final int getId() {
        return id;
    }

    public String getNombre() {
        return nombre;
    }

    public String getCorreo() {
        return correo;
    }

    public abstract String obtenerResumen();
}
