# Clima Analysis - Libano, Tolima, Colombia

Proyecto en Python para descargar, analizar y visualizar datos climaticos historicos de **Libano, Tolima, Colombia**.

## Ubicacion

- **Ciudad:** Libano, Tolima, Colombia
- **Latitud:** 4.92
- **Longitud:** -75.06

## Descripcion

Este proyecto utiliza la API gratuita de [Open-Meteo](https://open-meteo.com/) para obtener datos meteorologicos historicos. **No requiere API key.**

### Datos que descarga:
- Temperatura (maxima, minima, media)
- Precipitacion
- Humedad relativa
- Datos historicos de los ultimos 30 dias

### API utilizada:
```
https://archive-api.open-meteo.com/v1/archive
```

## Requisitos

- Python 3.7 o superior
- Conexion a internet (para descargar datos)

## Instalacion

1. Clona el repositorio:
```bash
git clone <url-del-repositorio>
cd aprendizaje-claude-code
```

2. Crea un entorno virtual (recomendado):
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso Rapido

Ejecuta el script principal para obtener datos de Libano, Tolima:

```bash
python main.py
```

Esto descargara automaticamente los datos de los ultimos 30 dias para Libano, Tolima y generara:
- Analisis estadistico completo
- Graficos de temperatura y precipitacion
- Archivos CSV con los resultados

## Uso como Libreria

```python
from clima_analysis.src.descargador import DescargadorClima, LIBANO_TOLIMA
from clima_analysis.src.analisis import AnalizadorClima
from clima_analysis.src.visualizacion import VisualizadorClima
from clima_analysis.src.exportador import ExportadorCSV

# 1. Descargar datos de Libano, Tolima (por defecto)
descargador = DescargadorClima()
datos = descargador.descargar_libano_tolima()

# O especificar fechas
datos = descargador.descargar_datos(
    latitud=LIBANO_TOLIMA["latitud"],
    longitud=LIBANO_TOLIMA["longitud"],
    fecha_inicio="2024-01-01",
    fecha_fin="2024-01-31"
)

# 2. Analizar (incluye temperatura, precipitacion y humedad)
analizador = AnalizadorClima(datos)
analizador.imprimir_resumen()

# 3. Visualizar
visualizador = VisualizadorClima(datos)
visualizador.generar_todos_graficos()

# 4. Exportar
exportador = ExportadorCSV()
exportador.exportar_datos_crudos(datos)
```

## Estructura del Proyecto

```
aprendizaje-claude-code/
├── clima_analysis/
│   ├── src/
│   │   ├── __init__.py        # Exporta clases principales
│   │   ├── descargador.py     # Descarga datos de Open-Meteo
│   │   ├── analisis.py        # Analisis estadistico
│   │   ├── visualizacion.py   # Genera graficos
│   │   └── exportador.py      # Exporta a CSV
│   ├── data/                  # Datos descargados
│   └── output/                # Graficos y CSV generados
├── tests/                     # Tests unitarios
├── main.py                    # Script principal
├── requirements.txt           # Dependencias
└── README.md                  # Este archivo
```

## Modulos

### DescargadorClima

Descarga datos climaticos de la API Open-Meteo. Configurado por defecto para Libano, Tolima.

```python
descargador = DescargadorClima()

# Descargar datos de Libano, Tolima (metodo directo)
datos = descargador.descargar_libano_tolima()

# Descargar ultimo mes (usa Libano, Tolima por defecto)
datos = descargador.descargar_ultimo_mes()

# Descargar ultimo año
datos = descargador.descargar_ultimo_anio()

# Descargar con fechas especificas
datos = descargador.descargar_datos(
    fecha_inicio="2024-01-01",
    fecha_fin="2024-01-31"
)
```

**Columnas del DataFrame:**
- `fecha`: Fecha del registro
- `temperatura_max`: Temperatura maxima (°C)
- `temperatura_min`: Temperatura minima (°C)
- `temperatura_media`: Temperatura media (°C)
- `precipitacion`: Precipitacion (mm)
- `humedad_relativa`: Humedad relativa media (%)

### AnalizadorClima

Calcula estadisticas de los datos climaticos.

```python
analizador = AnalizadorClima(datos)

# Estadisticas de temperatura
temp_stats = analizador.calcular_estadisticas_temperatura()

# Estadisticas de precipitacion
precip_stats = analizador.calcular_estadisticas_precipitacion()

# Estadisticas de humedad
humedad_stats = analizador.calcular_estadisticas_humedad()

# Resumen completo con formato
analizador.imprimir_resumen()
```

### VisualizadorClima

Genera graficos con matplotlib.

```python
visualizador = VisualizadorClima(datos, directorio_salida="output")

visualizador.grafico_temperatura_linea()
visualizador.grafico_precipitacion_barras()
visualizador.grafico_estadisticas_mensuales()

# O todos a la vez
visualizador.generar_todos_graficos()
```

### ExportadorCSV

Exporta resultados a archivos CSV.

```python
exportador = ExportadorCSV(directorio_salida="output")

exportador.exportar_datos_crudos(datos)
exportador.exportar_estadisticas(resumen)
exportador.exportar_todo(datos, resumen, estadisticas_mensuales)
```

## Otras Ubicaciones

Aunque el proyecto esta configurado para Libano, Tolima, tambien incluye otras ubicaciones predefinidas:

```python
from clima_analysis.src.descargador import UBICACIONES

# Ubicaciones disponibles
print(UBICACIONES)
# {
#     "libano_tolima": (4.92, -75.06),    # Principal
#     "madrid": (40.4168, -3.7038),
#     "bogota": (4.7110, -74.0721),
#     "mexico_city": (19.4326, -99.1332),
#     "buenos_aires": (-34.6037, -58.3816),
#     "santiago": (-33.4489, -70.6693),
#     "lima": (-12.0464, -77.0428),
# }

# Usar otra ubicacion
lat, lon = UBICACIONES["bogota"]
datos = descargador.descargar_ultimo_mes(lat, lon)
```

## Tests

Ejecutar los tests:

```bash
pytest tests/ -v
```

## Licencia

Proyecto educativo de uso libre.
