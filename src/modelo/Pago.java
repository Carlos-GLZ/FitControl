package modelo;

import java.time.LocalDate;
import utilidades.Validaciones;

public class Pago {
    private static int siguienteId = 1;

    private final int id;
    private final Socio socio;
    private final Membresia membresia;
    private final int montoCentavos;
    private final LocalDate fecha;

    public Pago(Socio socio, int montoCentavos) {
        if (socio == null) {
            throw new IllegalArgumentException("El pago requiere un socio.");
        }
        Membresia membresiaActual = socio.getMembresiaActual();
        if (membresiaActual == null) {
            throw new IllegalArgumentException("Asigna una membresía al socio antes de registrar el pago.");
        }
        this.montoCentavos = Validaciones.validarImportePositivo(montoCentavos, "monto");
        this.socio = socio;
        this.membresia = membresiaActual;
        this.fecha = LocalDate.now();
        this.id = siguienteId;
        siguienteId++;
    }

    public int getId() {
        return id;
    }

    public Socio getSocio() {
        return socio;
    }

    public Membresia getMembresia() {
        return membresia;
    }

    public int getMontoCentavos() {
        return montoCentavos;
    }

    public LocalDate getFecha() {
        return fecha;
    }
}
