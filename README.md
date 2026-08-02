# Python & SQL Exercises

Ejercicios y prácticas realizados durante la especialización **Python for Everybody** (Universidad de Michigan / Coursera) y mi formación complementaria en bases de datos.

## Contenido

### `p4e-basicos/`
- **Analizador_Registros_Actividad.py**: analiza un fichero de registros (logs) y cuenta la frecuencia de correos remitentes.
- **P4e.py**: consume la API de geocoding de py4e-data para obtener el "plus code" de una dirección.

### `bases-de-datos/`
- **roster.py**: crea una base de datos SQLite (Usuarios, Cursos, Matrículas) a partir de un JSON de entrada.
- **tracks.py**: crea una base de datos SQLite de música (Artistas, Álbumes, Pistas, Géneros) a partir de un CSV.

  > Ambos scripts necesitan su fichero de datos de entrada (`roster_data.json` / `tracks.csv`) en la misma carpeta para ejecutarse.

### `web-scraping/`
- **Contar_bs4.py**: recorre una página HTML con BeautifulSoup y suma los números encontrados en etiquetas `<span>`.
- **Encuntra_nombre.py**: sigue enlaces en una página HTML con BeautifulSoup, siguiendo un número de posición dado.
- **Vuelta_1.py**: ejercicio de bucles y estadística básica.

### `sql-practica/`
- **DDL.sql**: definición de la tabla `Productos`.
- **DML.sql**: inserción de datos de ejemplo en `Productos`.

## Cómo ejecutar los scripts Python

```bash
python nombre_del_script.py
```

Requiere Python 3.8+. Los scripts de scraping necesitan la librería `beautifulsoup4`:

```bash
pip install beautifulsoup4
```

## Autor

César Lahera Prados — [Verificación Python for Everybody](https://coursera.org/verify/specialization/0A84KQ0MH1AT)
