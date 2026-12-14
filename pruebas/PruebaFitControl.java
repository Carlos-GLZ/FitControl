import excepciones.CupoLlenoException;
import modelo.*;
import sistema.Gimnasio;

public class PruebaFitControl {
    public static void main(String[] args) throws CupoLlenoException {
        Gimnasio gym = new Gimnasio();
        assert gym.consultarSocios().length == 0;
        assert gym.consultarEntrenadores().length == 0;
        assert gym.consultarMembresias().length == 0;
        assert gym.consultarPagos().length == 0;
        assert gym.calcularIngresosCentavos() == 0;

        // Estos datos solo existen durante la ejecución de esta prueba.
        Membresia mensual = gym.registrarMembresia("Mensual", 30, 35000);
        Membresia trimestral = gym.registrarMembresia("Trimestral", 90, 90000);
        Socio ana = gym.registrarSocio("Ana Torres", "ana@example.com");
        Socio luis = gym.registrarSocio("Luis Vega", "luis@example.com");
        Socio diana = gym.registrarSocio("Diana Ruiz", "diana@example.com");
        gym.registrarSocio("Carlos Luna", "carlos@example.com");
        gym.registrarSocio("Sofía López", "sofia@example.com");
        gym.registrarEntrenador("Marco Gil", "marco@example.com", "Fuerza");
        gym.registrarEntrenador("Elena Soto", "elena@example.com", "Yoga");
        ana.asignarMembresia(mensual);
        luis.asignarMembresia(trimestral);
        diana.asignarMembresia(mensual);
        gym.registrarPago(ana.getId(), mensual.getPrecioCentavos());
        gym.registrarPago(luis.getId(), trimestral.getPrecioCentavos());

        assert gym.consultarSocios().length == 5;
        assert gym.contarSociosConMembresia() == 3;
        assert gym.calcularIngresosCentavos() == 125000;
        assert gym.buscarSociosPorNombre(" ANA ").length == 2;
        assert gym.consultarSocios()[0] == ana;
        Pago anterior = gym.consultarPagos()[0];
        gym.asignarMembresia(ana.getId(), gym.consultarMembresias()[1].getId());
        assert anterior.getMembresia() != ana.getMembresiaActual();
        try {
            gym.eliminarPersona(ana.getId());
            throw new AssertionError("Se permitió borrar un socio con pagos");
        } catch (IllegalArgumentException esperado) {
            assert gym.buscarSocioPorId(ana.getId()) == ana;
        }

        Socio nuevo = gym.registrarSocio(" Juan Paz ", "JUAN@EXAMPLE.COM");
        assert nuevo.getNombre().equals("Juan Paz");
        assert nuevo.getCorreo().equals("juan@example.com");
        nuevo.setNombre("Juan Pérez");
        assert gym.buscarSociosPorNombre("PÉR")[0] == nuevo;
        try {
            gym.registrarPago(nuevo.getId(), 1000);
            throw new AssertionError("Pago sin membresía");
        } catch (IllegalArgumentException esperado) {
            assert gym.consultarPagos().length == 2;
        }
        gym.eliminarPersona(gym.consultarSocios()[2].getId());
        assert gym.consultarSocios()[4] == nuevo;
        gym.asignarMembresia(nuevo.getId(), anterior.getMembresia().getId());
        gym.registrarPago(nuevo.getId(), 2550);
        assert gym.calcularIngresosCentavos() == 127550;

        gym.registrarEntrenador("Luz", "luz@example.com", "Yoga");
        gym.registrarEntrenador("Raúl", "raul@example.com", "Box");
        try {
            gym.registrarEntrenador("Eva", "eva@example.com", "Baile");
            throw new AssertionError("Se excedió el cupo");
        } catch (CupoLlenoException esperado) {
            assert gym.consultarEntrenadores().length == 4;
        }
        gym.eliminarPersona(gym.consultarEntrenadores()[0].getId());
        gym.registrarEntrenador("Eva", "eva@example.com", "Baile");
        assert gym.consultarEntrenadores().length == 4;
        probarCorreos();
        probarBajas();
        System.out.println("Pruebas completadas.");
    }

    private static void probarCorreos() {
        Socio socio = new Socio("Ana", " ANA.PAZ@CLUB-FIT.COM.MX ");
        String[] invalidos = {"ana", "ana@", "@club.mx", "a@@club.mx", "a@club.mx@",
                "ana..paz@club.mx", "a@-club.mx", "a@club.", "a@club.m", "a@club..mx"};
        for (String correo : invalidos) {
            try {
                socio.setCorreo(correo);
                throw new AssertionError("Correo aceptado por error: " + correo);
            } catch (IllegalArgumentException esperado) {
                assert socio.getCorreo().equals("ana.paz@club-fit.com.mx");
            }
        }
    }

    private static void probarBajas() throws CupoLlenoException {
        Gimnasio gym = new Gimnasio();
        Socio ana = gym.registrarSocio("Ana", "ana@example.com");
        Socio luis = gym.registrarSocio("Luis", "luis@example.com");
        Socio eva = gym.registrarSocio("Eva", "eva@example.com");
        gym.eliminarPersona(ana.getId());
        assert gym.consultarSocios()[0] == luis;
        assert gym.consultarSocios()[1] == eva;
        gym.eliminarPersona(eva.getId());
        assert gym.consultarSocios().length == 1;
        gym.eliminarPersona(luis.getId());
        assert gym.consultarSocios().length == 0;
    }
}
