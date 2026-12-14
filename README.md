# Web scraping de un repositorio institucional de tesis

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-HTML%20parsing-4B8BBE)

Extrae el título, los metadatos (autor y fecha) y el resumen de las tesis publicadas en la colección de Ingeniería del repositorio institucional de la Universidad Nacional Toribio Rodríguez de Mendoza (DSpace) y los exporta a Excel para análisis bibliométrico o de contenido.

## Qué demuestra

- Scraping de páginas DSpace con `requests` y `BeautifulSoup`.
- Paginación por `offset` para recorrer toda la colección.
- Extracción robusta: los campos ausentes se guardan como vacíos en lugar de romper la ejecución.
- Exportación tabular lista para análisis.

## Estructura

```
.
├── src/scraper.py                                 # scraper parametrizable por línea de comandos
├── Web Scraping Repositorio Institucional.ipynb   # versión exploratoria original
└── requirements.txt
```

## Uso

```bash
pip install -r requirements.txt
python src/scraper.py --start 0 --pages 15 --output tesis_ingenieria.xlsx
```

| Parámetro | Descripción | Valor por defecto |
|---|---|---|
| `--start` | `offset` de la primera página | `0` |
| `--pages` | número de páginas de 20 registros | `1` |
| `--output` | archivo Excel de salida | `tesis.xlsx` |

## Salida

| title | info | abstract | offset |
|---|---|---|---|
| Título de la tesis | Autor(es), fecha | Resumen | 0 |

## Buenas prácticas

El scraper hace una solicitud por página y respeta los tiempos de espera; para recorridos largos conviene añadir una pausa entre páginas y revisar el `robots.txt` del sitio.
