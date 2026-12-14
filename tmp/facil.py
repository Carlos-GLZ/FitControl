from pathlib import Path
def change(path, sections):
 p=Path('src/'+path+'.java')
 s=p.read_text(encoding='utf8')
 for a,b,value in sections:
  i=s.index(a)
  j=s.index(b,i)
  s=s[:i]+value+s[j:]
 p.write_text(s,encoding='utf8')
change('Main',[
('            while (true)', '        } catch (NoSuchElementException', '''            usarMenu();
'''),
('    private void mostrarMenu()', '    private void mostrarMenu()', '''    private void usarMenu() {
        int opcion = 0;
        while (opcion != 12) {
            mostrarMenu();
            try {
                opcion = leerEntero("Selecciona una opción: ");
                ejecutarOpcion(opcion);
            } catch (IllegalArgumentException | CupoLlenoException error) {
                System.out.println("Error: " + error.getMessage());
            }
        }
    }

'''),
('        System.out.println("Hasta luego.");','    }\n\n    private void elegirInicio',''),
('            case 13 ->','            case 13 ->','''            case 12 -> System.out.println("Hasta luego.");
'''),
('        String campos =','        System.out.println("Datos actualizados', '''        System.out.println("1. Nombre   2. Correo");
        if (persona instanceof Entrenador) {
            System.out.println("3. Especialidad");
        }
        int campo = leerEntero("Campo a editar: ");
        if (campo == 1) {
            persona.setNombre(leerTexto("Nuevo nombre: "));
        } else if (campo == 2) {
            persona.setCorreo(leerTexto("Nuevo correo: "));
        } else if (campo == 3 && persona instanceof Entrenador entrenador) {
            entrenador.setEspecialidad(leerTexto("Nueva especialidad: "));
        } else {
            throw new IllegalArgumentException("Campo inválido.");
        }
'''),
('            Socio socio = gimnasio.buscarSocioPorId', '        } else if (tipo == 2)', '''            Socio socio = gimnasio.requerirSocio(id);
            System.out.println(socio.obtenerResumen());
'''),
('        if (!texto.matches','        return new BigDecimal', '''        texto = texto.replace(',', '.');
        if (!texto.matches("[+-]?[0-9]+([.][0-9]+)?")) {
            throw new IllegalArgumentException("Escribe un importe como 350.00 o 350,00.");
        }
'''),
("        return new BigDecimal(texto.replace",'\n','        return new BigDecimal(texto);')])
change('sistema/Gimnasio',[
('    private Socio requerirSocio','(int id) {','    public Socio requerirSocio'),
('        if (persona instanceof Socio) {','            quitarPersona(socios', '''        if (tienePagos(persona)) {
            throw new IllegalArgumentException("No se puede eliminar un socio con pagos registrados.");
        }
        if (persona instanceof Socio) {
'''),
('    private static void quitarPersona','    public int contarSocios', '''    private boolean tienePagos(Persona persona) {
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

''')])
change('utilidades/Validaciones',[
('        // El correo','        return valor;',r'''        String[] partes = valor.split("@", -1);
        if (partes.length != 2) {
            throw new IllegalArgumentException("El correo necesita una sola arroba.");
        }

        String usuario = partes[0];
        String dominio = partes[1];
        if (!usuario.matches("[a-z0-9._%+-]+") || usuario.startsWith(".") || usuario.endsWith(".")) {
            throw new IllegalArgumentException("Revisa el nombre antes de la arroba.");
        }
        if (valor.contains("..") || !dominio.contains(".")) {
            throw new IllegalArgumentException("Correo inválido. Ejemplo: ana@ejemplo.com");
        }

        String[] palabras = dominio.split("[.]", -1);
        for (String palabra : palabras) {
            if (!palabra.matches("[a-z0-9-]+") || palabra.startsWith("-") || palabra.endsWith("-")) {
                throw new IllegalArgumentException("Revisa el dominio del correo.");
            }
        }
        String terminacion = palabras[palabras.length - 1];
        if (!terminacion.matches("[a-z]{2,}")) {
            throw new IllegalArgumentException("Falta una terminación como .com o .mx");
        }
''')])
