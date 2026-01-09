#!/usr/bin/env python3
"""
Script principal para análisis climático de Líbano, Tolima, Colombia.

Este script descarga datos climáticos de los últimos 30 días,
realiza análisis estadístico, genera visualizaciones y exporta los resultados.

Datos obtenidos de la API gratuita Open-Meteo (no requiere API key).
"""

import sys
sys.path.insert(0, 'clima_analysis/src')

from descargador import DescargadorClima, UBICACIONES, LIBANO_TOLIMA
from analisis import AnalizadorClima
from visualizacion import VisualizadorClima
from exportador import ExportadorCSV


def main():
    """Función principal que ejecuta el flujo completo de análisis para Líbano, Tolima."""

    print("=" * 60)
    print("ANÁLISIS CLIMÁTICO - Líbano, Tolima, Colombia")
    print("=" * 60)

    # Mostrar información de la ubicación
    print(f"\n📍 Ubicación: {LIBANO_TOLIMA['nombre']}")
    print(f"   Latitud: {LIBANO_TOLIMA['latitud']}")
    print(f"   Longitud: {LIBANO_TOLIMA['longitud']}")

    # 1. Descargar datos (usa Líbano, Tolima por defecto)
    print("\n" + "-" * 40)
    print("PASO 1: Descargando datos climáticos...")
    print("-" * 40)

    descargador = DescargadorClima()
    datos = descargador.descargar_libano_tolima()

    print(f"\nPrimeros registros:")
    print(datos.head())

    # 2. Analizar datos
    print("\n" + "-" * 40)
    print("PASO 2: Analizando datos...")
    print("-" * 40)

    analizador = AnalizadorClima(datos)
    analizador.imprimir_resumen()

    # Obtener estadísticas mensuales
    estadisticas_mensuales = analizador.calcular_estadisticas_mensuales()
    print("\nEstadísticas mensuales:")
    print(estadisticas_mensuales)

    # 3. Generar visualizaciones
    print("\n" + "-" * 40)
    print("PASO 3: Generando visualizaciones...")
    print("-" * 40)

    visualizador = VisualizadorClima(datos, directorio_salida="clima_analysis/output")
    visualizador.generar_todos_graficos()

    # 4. Exportar resultados
    print("\n" + "-" * 40)
    print("PASO 4: Exportando resultados...")
    print("-" * 40)

    exportador = ExportadorCSV(directorio_salida="clima_analysis/output")
    resumen = analizador.generar_resumen()
    rutas = exportador.exportar_todo(datos, resumen, estadisticas_mensuales)

    # Resumen final
    print("\n" + "=" * 60)
    print("PROCESO COMPLETADO")
    print("=" * 60)
    print("\nArchivos generados:")
    for tipo, ruta in rutas.items():
        print(f"  - {tipo}: {ruta}")
    print("\nGráficos generados en: clima_analysis/output/")
    print("  - temperatura_linea.png")
    print("  - precipitacion_barras.png")
    print("  - estadisticas_mensuales.png")


def mostrar_ubicaciones():
    """Muestra todas las ubicaciones disponibles."""
    print("\nUbicaciones disponibles:")
    for i, (nombre, coords) in enumerate(UBICACIONES.items(), 1):
        marcador = " (Principal)" if nombre == "libano_tolima" else ""
        print(f"  {i}. {nombre.replace('_', ' ').title()}{marcador} ({coords[0]}, {coords[1]})")


if __name__ == "__main__":
    main()
