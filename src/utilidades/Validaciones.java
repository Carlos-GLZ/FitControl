package utilidades;

public final class Validaciones {
    private Validaciones() {}

    public static String validarTexto(String texto, String campo) {
        if (texto == null || texto.trim().isEmpty()) {
            throw new IllegalArgumentException("El campo " + campo + " es obligatorio.");
        }
        return texto.trim();
    }

    public static String validarCorreo(String correo) {
        correo = validarTexto(correo, "correo").toLowerCase();
        int arroba = correo.indexOf("@");
        int punto = correo.lastIndexOf(".");

        if (arroba < 1 || arroba != correo.lastIndexOf("@")) {
            throw new IllegalArgumentException("El correo necesita un nombre y una sola arroba.");
        }
        if (punto <= arroba + 1 || punto > correo.length() - 3) {
            throw new IllegalArgumentException("Escribe un dominio como ejemplo.com");
        }
        if (correo.contains(" ") || correo.contains("..") || correo.contains("@.")
                || correo.contains(".@") || correo.startsWith(".") || correo.contains("@-")) {
            throw new IllegalArgumentException("Correo inválido. Ejemplo: ana@ejemplo.com");
        }
        return correo;
    }

    public static int validarImportePositivo(int centavos, String campo) {
        if (centavos <= 0) {
            throw new IllegalArgumentException("El " + campo + " debe ser mayor que cero.");
        }
        return centavos;
    }
}
