package modelo;

import utilidades.Validaciones;

public class Membresia {
    private static int siguienteId = 1;

    private final int id;
    private final String nombre;
    private final int duracionDias;
    private final int precioCentavos;

    public Membresia(String nombre, int duracionDias, int precioCentavos) {
        this.nombre = Validaciones.validarTexto(nombre, "nombre de la membresía");
        if (duracionDias <= 0) {
            throw new IllegalArgumentException("La duración debe ser de al menos un día.");
        }
        this.duracionDias = duracionDias;
        this.precioCentavos = Validaciones.validarImportePositivo(precioCentavos, "precio");
        this.id = siguienteId;
        siguienteId++;
    }

    public int getId() {
        return id;
    }

    public String getNombre() {
        return nombre;
    }

    public int getDuracionDias() {
        return duracionDias;
    }

    public int getPrecioCentavos() {
        return precioCentavos;
    }
}
