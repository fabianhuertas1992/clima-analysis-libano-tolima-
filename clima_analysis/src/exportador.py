"""
Módulo para exportar resultados a formato CSV.
"""

import pandas as pd
from pathlib import Path
from typing import Dict, Any
from datetime import datetime


class ExportadorCSV:
    """
    Clase para exportar datos y resultados a archivos CSV.
    """

    def __init__(self, directorio_salida: str = "output"):
        """
        Inicializa el exportador.

        Args:
            directorio_salida: Carpeta donde guardar los archivos CSV
        """
        self.directorio_salida = Path(directorio_salida)
        self.directorio_salida.mkdir(parents=True, exist_ok=True)

    def exportar_datos_crudos(self, datos: pd.DataFrame, nombre: str = None) -> str:
        """
        Exporta los datos crudos a un archivo CSV.

        Args:
            datos: DataFrame con los datos a exportar
            nombre: Nombre del archivo (sin extensión)

        Returns:
            Ruta del archivo generado
        """
        if nombre is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre = f"datos_climaticos_{timestamp}"

        ruta = self.directorio_salida / f"{nombre}.csv"
        datos.to_csv(ruta, index=False, encoding="utf-8")
        print(f"✓ Datos exportados: {ruta}")
        return str(ruta)

    def exportar_estadisticas(self, estadisticas: Dict[str, Any], nombre: str = None) -> str:
        """
        Exporta las estadísticas a un archivo CSV.

        Args:
            estadisticas: Diccionario con estadísticas calculadas
            nombre: Nombre del archivo (sin extensión)

        Returns:
            Ruta del archivo generado
        """
        if nombre is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre = f"estadisticas_{timestamp}"

        # Convertir diccionario anidado a formato tabular
        filas = []

        if "periodo" in estadisticas:
            for clave, valor in estadisticas["periodo"].items():
                filas.append({
                    "categoria": "Período",
                    "metrica": clave,
                    "valor": valor,
                    "unidad": "días" if clave == "total_dias" else "fecha"
                })

        if "temperatura" in estadisticas:
            for clave, valor in estadisticas["temperatura"].items():
                filas.append({
                    "categoria": "Temperatura",
                    "metrica": clave,
                    "valor": valor,
                    "unidad": "°C"
                })

        if "precipitacion" in estadisticas:
            for clave, valor in estadisticas["precipitacion"].items():
                unidad = "días" if "dias" in clave else "mm"
                filas.append({
                    "categoria": "Precipitación",
                    "metrica": clave,
                    "valor": valor,
                    "unidad": unidad
                })

        df = pd.DataFrame(filas)
        ruta = self.directorio_salida / f"{nombre}.csv"
        df.to_csv(ruta, index=False, encoding="utf-8")
        print(f"✓ Estadísticas exportadas: {ruta}")
        return str(ruta)

    def exportar_estadisticas_mensuales(self, datos_mensuales: pd.DataFrame, nombre: str = None) -> str:
        """
        Exporta las estadísticas mensuales a un archivo CSV.

        Args:
            datos_mensuales: DataFrame con estadísticas por mes
            nombre: Nombre del archivo (sin extensión)

        Returns:
            Ruta del archivo generado
        """
        if nombre is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre = f"estadisticas_mensuales_{timestamp}"

        ruta = self.directorio_salida / f"{nombre}.csv"

        # Resetear índice para incluir el mes como columna
        datos_export = datos_mensuales.reset_index()
        datos_export["mes"] = datos_export["mes"].astype(str)
        datos_export.to_csv(ruta, index=False, encoding="utf-8")
        print(f"✓ Estadísticas mensuales exportadas: {ruta}")
        return str(ruta)

    def exportar_todo(
        self,
        datos: pd.DataFrame,
        estadisticas: Dict[str, Any],
        datos_mensuales: pd.DataFrame = None
    ) -> Dict[str, str]:
        """
        Exporta todos los datos y resultados.

        Args:
            datos: DataFrame con datos crudos
            estadisticas: Diccionario con estadísticas
            datos_mensuales: DataFrame con estadísticas mensuales (opcional)

        Returns:
            Diccionario con las rutas de los archivos generados
        """
        print("\nExportando resultados...")

        rutas = {
            "datos_crudos": self.exportar_datos_crudos(datos),
            "estadisticas": self.exportar_estadisticas(estadisticas)
        }

        if datos_mensuales is not None:
            rutas["estadisticas_mensuales"] = self.exportar_estadisticas_mensuales(datos_mensuales)

        print("✓ Todos los archivos exportados")
        return rutas
