from pathlib import Path
import re
for p in Path('src').rglob('*.java'):
 s=p.read_text(encoding='utf8')
 s=s.replace('import java.math.BigDecimal;\n','').replace('import java.util.Locale;\n','').replace('(Locale.ROOT)','()')
 s=s.replace('new BigDecimal("350")','35000').replace('new BigDecimal("0.00")','0')
 s=s.replace('BigDecimal calcularIngresos','long calcularIngresos').replace('BigDecimal total','long total').replace('BigDecimal','int')
 s=s.replace('total = total.add(pagos[i].getMonto());','total = total + pagos[i].getMonto();')
 s=s.replace('getMonto()', 'getMontoCentavos()').replace('getPrecio()', 'getPrecioCentavos()')
 if p.stem in ['Pago','Membresia','Gimnasio','Main']:
  s=re.sub(r'\bprecio\b','precioCentavos',s).replace('"precioCentavos"','"precio"')
  s=re.sub(r'\bmonto\b','montoCentavos',s).replace('"montoCentavos"','"monto"')
  s=s.replace('calcularIngresos()', 'calcularIngresosCentavos()')
 if p.stem=='Validaciones':
  s='''package utilidades;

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
'''
 if p.stem=='Main':
  s=re.sub(r'(\w+\.\w+\(\))\.toPlainString\(\)',r'mostrarDinero(\1)',s)
  s=s[:s.index('    private int leerImporte')]+'''    // 12.50 pesos se guardan como 1250 centavos.
    private int leerImporte(String mensaje) {
        String texto = leerTexto(mensaje);
        int separador = texto.indexOf(".");
        if (separador == -1) {
            separador = texto.indexOf(",");
        }

        String pesos = texto;
        String centavos = "00";
        if (separador >= 0) {
            pesos = texto.substring(0, separador);
            centavos = texto.substring(separador + 1);
            if (centavos.length() == 1) {
                centavos = centavos + "0";
            }
        }

        if (pesos.isEmpty() || centavos.length() != 2 || pesos.equals("-") || pesos.equals("+")) {
            throw new IllegalArgumentException("Escribe un importe como 350 o 350.50.");
        }
        try {
            return Integer.parseInt(pesos + centavos);
        } catch (NumberFormatException error) {
            throw new IllegalArgumentException("Importe inválido. Usa un máximo de 21474836.47.");
        }
    }

    private String mostrarDinero(long totalCentavos) {
        long pesos = totalCentavos / 100;
        long centavos = totalCentavos % 100;
        if (centavos < 10) {
            return pesos + ".0" + centavos;
        }
        return pesos + "." + centavos;
    }
}
'''
 p.write_text(s,encoding='utf8')
p=Path('pruebas/PruebaFitControl.java')
s=p.read_text(encoding='utf8').replace('import java.math.BigDecimal;\n','')
s=s.replace('.getPrecio()', '.getPrecioCentavos()').replace('.calcularIngresos()', '.calcularIngresosCentavos()').replace('.signum() == 0',' == 0').replace('BigDecimal.TEN','1000')
s=re.sub(r'\.equals\(new BigDecimal\("(\d+)\.(\d+)"\)\)',r' == \1\2',s)
s=s.replace('new BigDecimal("350")','35000').replace('new BigDecimal("900")','90000').replace('new BigDecimal("25.50")','2550').replace(' Juan   Paz ',' Juan Paz ')
p.write_text(s,encoding='utf8')
p=Path('FitControl.svg')
s=p.read_text(encoding='utf-8-sig').replace('getPrecio()', 'getPrecioCentavos()').replace('getMonto()', 'getMontoCentavos()').replace('monto : BigDecimal','montoCentavos : int').replace('precio : BigDecimal','precioCentavos : int').replace('BigDecimal','int').replace('contarSociosConMembresia(), calcularIngresos()','calcularIngresosCentavos() : long')
p.write_text(s,encoding='utf8')
