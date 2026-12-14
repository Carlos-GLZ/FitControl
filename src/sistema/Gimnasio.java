package sistema;

import excepciones.CupoLlenoException;
import modelo.Entrenador;
import modelo.Membresia;
import modelo.Pago;
import modelo.Persona;
import modelo.Socio;
import utilidades.Validaciones;

import java.util.Arrays;

public final class Gimnasio {
    private static final int MAX_SOCIOS = 50;
    private static final int MAX_ENTRENADORES = 4;
    private static final int MAX_MEMBRESIAS = 10;
    private static final int MAX_PAGOS = 200;

    private final Socio[] socios = new Socio[MAX_SOCIOS];
    private final Entrenador[] entrenadores = new Entrenador[MAX_ENTRENADORES];
    private final Membresia[] membresias = new Membresia[MAX_MEMBRESIAS];
    private final Pago[] pagos = new Pago[MAX_PAGOS];
    private int totalSocios;
    private int totalEntrenadores;
    private int totalMembresias;
    private int totalPagos;

    private static void verificarCupo(int total, int limite, String tipo) throws CupoLlenoException {
        if (total >= limite) {
            throw new CupoLlenoException("Cupo lleno. Máximo de " + tipo + ": " + limite);
        }
    }

    public Socio registrarSocio(String nombre, String correo) throws CupoLlenoException {
        verificarCupo(totalSocios, socios.length, "socios");
        Socio socio = new Socio(nombre, correo);
        socios[totalSocios] = socio;
        totalSocios++;
        return socio;
    }

    public Entrenador registrarEntrenador(String nombre, String correo, String especialidad)
            throws CupoLlenoException {
        verificarCupo(totalEntrenadores, entrenadores.length, "entrenadores");
        Entrenador entrenador = new Entrenador(nombre, correo, especialidad);
        entrenadores[totalEntrenadores] = entrenador;
        totalEntrenadores++;
        return entrenador;
    }

    public Membresia registrarMembresia(String nombre, int dias, int precioCentavos)
            throws CupoLlenoException {
        verificarCupo(totalMembresias, membresias.length, "membresías");
        Membresia membresia = new Membresia(nombre, dias, precioCentavos);
        membresias[totalMembresias] = membresia;
        totalMembresias++;
        return membresia;
    }

    public Pago registrarPago(int idSocio, int montoCentavos) throws CupoLlenoException {
        verificarCupo(totalPagos, pagos.length, "pagos");
        Socio socio = requerirSocio(idSocio);
        Pago pago = new Pago(socio, montoCentavos);
        pagos[totalPagos] = pago;
        totalPagos++;
        return pago;
    }

    public Socio[] consultarSocios() {
        return Arrays.copyOf(socios, totalSocios);
    }

    public Entrenador[] consultarEntrenadores() {
        return Arrays.copyOf(entrenadores, totalEntrenadores);
    }

    public Membresia[] consultarMembresias() {
        return Arrays.copyOf(membresias, totalMembresias);
    }

    public Pago[] consultarPagos() {
        return Arrays.copyOf(pagos, totalPagos);
    }

    public Socio buscarSocioPorId(int id) {
        for (int i = 0; i < totalSocios; i++) {
            if (socios[i].getId() == id) {
                return socios[i];
            }
        }
        return null;
    }

    public Socio requerirSocio(int id) {
        Socio socio = buscarSocioPorId(id);
        if (socio == null) {
            throw new IllegalArgumentException("No existe el socio #" + id);
        }
        return socio;
    }

    public Socio[] buscarSociosPorNombre(String texto) {
        String clave = Validaciones.validarTexto(texto, "nombre").toLowerCase();
        Socio[] resultados = new Socio[totalSocios];
        int encontrados = 0;
        for (int i = 0; i < totalSocios; i++) {
            String nombre = socios[i].getNombre().toLowerCase();
            if (nombre.contains(clave)) {
                resultados[encontrados] = socios[i];
                encontrados++;
            }
        }
        return Arrays.copyOf(resultados, encontrados);
    }

    public void asignarMembresia(int idSocio, int idMembresia) {
        Socio socio = requerirSocio(idSocio);
        for (int i = 0; i < totalMembresias; i++) {
            if (membresias[i].getId() == idMembresia) {
                socio.asignarMembresia(membresias[i]);
                return;
            }
        }
        throw new IllegalArgumentException("No existe la membresía #" + idMembresia);
    }

    public Persona buscarPersona(int id) {
        Socio socio = buscarSocioPorId(id);
        if (socio != null) {
            return socio;
        }
        for (int i = 0; i < totalEntrenadores; i++) {
            if (entrenadores[i].getId() == id) {
                return entrenadores[i];
            }
        }
        throw new IllegalArgumentException("No existe la persona #" + id);
    }

    public void eliminarPersona(int id) {
        Persona persona = buscarPersona(id);
        if (tienePagos(persona)) {
            throw new IllegalArgumentException("No se puede eliminar un socio con pagos registrados.");
        }
        if (persona instanceof Socio) {
            quitarPersona(socios, totalSocios, persona);
            totalSocios--;
        } else {
            quitarPersona(entrenadores, totalEntrenadores, persona);
            totalEntrenadores--;
        }
    }

    private boolean tienePagos(Persona persona) {
        for (int i = 0; i < totalPagos; i++) {
            if (pagos[i].getSocio() == persona) {
                return true;
            }
        }
        return false;
    }

    private void quitarPersona(Persona[] personas, int total, Persona persona) {
        // Conservamos en orden a todos menos a la persona que se elimina.
        int destino = 0;
        for (int i = 0; i < total; i++) {
            if (personas[i] != persona) {
                personas[destino] = personas[i];
                destino++;
            }
        }
        personas[total - 1] = null;
    }

    public int contarSociosConMembresia() {
        int cantidad = 0;
        for (int i = 0; i < totalSocios; i++) {
            if (socios[i].getMembresiaActual() != null) {
                cantidad++;
            }
        }
        return cantidad;
    }

    public long calcularIngresosCentavos() {
        long total = 0;
        for (int i = 0; i < totalPagos; i++) {
            total = total + pagos[i].getMontoCentavos();
        }
        return total;
    }
}
