"""
Módulo para análisis estadístico de datos climáticos.
Calcula estadísticas básicas como promedio, máximo, mínimo y desviación estándar.
"""

import pandas as pd
from typing import Dict, Any


class AnalizadorClima:
    """
    Clase para realizar análisis estadístico de datos climáticos.
    """

    def __init__(self, datos: pd.DataFrame):
        """
        Inicializa el analizador con un DataFrame de datos climáticos.

        Args:
            datos: DataFrame con columnas de temperatura y precipitación
        """
        self.datos = datos
        self.resultados = {}

    def calcular_estadisticas_temperatura(self) -> Dict[str, float]:
        """
        Calcula estadísticas básicas de temperatura.

        Returns:
            Diccionario con promedio, máximo, mínimo y desviación estándar
        """
        estadisticas = {
            "promedio": round(self.datos["temperatura_media"].mean(), 2),
            "maximo": round(self.datos["temperatura_max"].max(), 2),
            "minimo": round(self.datos["temperatura_min"].min(), 2),
            "desviacion_std": round(self.datos["temperatura_media"].std(), 2),
            "mediana": round(self.datos["temperatura_media"].median(), 2),
        }

        self.resultados["temperatura"] = estadisticas
        return estadisticas

    def calcular_estadisticas_precipitacion(self) -> Dict[str, float]:
        """
        Calcula estadísticas básicas de precipitación.

        Returns:
            Diccionario con total, promedio diario, máximo y días con lluvia
        """
        estadisticas = {
            "total_mm": round(self.datos["precipitacion"].sum(), 2),
            "promedio_diario": round(self.datos["precipitacion"].mean(), 2),
            "maximo_diario": round(self.datos["precipitacion"].max(), 2),
            "dias_con_lluvia": int((self.datos["precipitacion"] > 0).sum()),
            "dias_sin_lluvia": int((self.datos["precipitacion"] == 0).sum()),
        }

        self.resultados["precipitacion"] = estadisticas
        return estadisticas

    def calcular_estadisticas_humedad(self) -> Dict[str, float]:
        """
        Calcula estadísticas básicas de humedad relativa.

        Returns:
            Diccionario con promedio, máximo, mínimo y desviación estándar
        """
        if "humedad_relativa" not in self.datos.columns:
            return {}

        estadisticas = {
            "promedio": round(self.datos["humedad_relativa"].mean(), 2),
            "maximo": round(self.datos["humedad_relativa"].max(), 2),
            "minimo": round(self.datos["humedad_relativa"].min(), 2),
            "desviacion_std": round(self.datos["humedad_relativa"].std(), 2),
        }

        self.resultados["humedad"] = estadisticas
        return estadisticas

    def calcular_estadisticas_mensuales(self) -> pd.DataFrame:
        """
        Calcula estadísticas agrupadas por mes.

        Returns:
            DataFrame con estadísticas mensuales
        """
        datos_con_mes = self.datos.copy()
        datos_con_mes["mes"] = datos_con_mes["fecha"].dt.to_period("M")

        estadisticas_mensuales = datos_con_mes.groupby("mes").agg({
            "temperatura_media": ["mean", "max", "min"],
            "precipitacion": ["sum", "mean", "max"]
        }).round(2)

        # Aplanar nombres de columnas
        estadisticas_mensuales.columns = [
            "temp_promedio", "temp_max", "temp_min",
            "precip_total", "precip_promedio", "precip_max"
        ]

        self.resultados["mensuales"] = estadisticas_mensuales
        return estadisticas_mensuales

    def generar_resumen(self) -> Dict[str, Any]:
        """
        Genera un resumen completo del análisis.

        Returns:
            Diccionario con todas las estadísticas calculadas
        """
        resumen = {
            "periodo": {
                "inicio": self.datos["fecha"].min().strftime("%Y-%m-%d"),
                "fin": self.datos["fecha"].max().strftime("%Y-%m-%d"),
                "total_dias": len(self.datos)
            },
            "temperatura": self.calcular_estadisticas_temperatura(),
            "precipitacion": self.calcular_estadisticas_precipitacion()
        }

        # Agregar humedad si está disponible
        humedad = self.calcular_estadisticas_humedad()
        if humedad:
            resumen["humedad"] = humedad

        return resumen

    def imprimir_resumen(self) -> None:
        """
        Imprime un resumen formateado del análisis.
        """
        resumen = self.generar_resumen()

        print("\n" + "=" * 50)
        print("RESUMEN DE ANÁLISIS CLIMÁTICO")
        print("Líbano, Tolima, Colombia")
        print("=" * 50)

        print(f"\n📅 Período analizado:")
        print(f"   Desde: {resumen['periodo']['inicio']}")
        print(f"   Hasta: {resumen['periodo']['fin']}")
        print(f"   Total días: {resumen['periodo']['total_dias']}")

        print(f"\n🌡️  Temperatura (°C):")
        temp = resumen['temperatura']
        print(f"   Promedio: {temp['promedio']}°C")
        print(f"   Máxima: {temp['maximo']}°C")
        print(f"   Mínima: {temp['minimo']}°C")
        print(f"   Desviación estándar: {temp['desviacion_std']}°C")

        print(f"\n🌧️  Precipitación:")
        precip = resumen['precipitacion']
        print(f"   Total: {precip['total_mm']} mm")
        print(f"   Promedio diario: {precip['promedio_diario']} mm")
        print(f"   Máximo diario: {precip['maximo_diario']} mm")
        print(f"   Días con lluvia: {precip['dias_con_lluvia']}")
        print(f"   Días sin lluvia: {precip['dias_sin_lluvia']}")

        if "humedad" in resumen:
            print(f"\n💧 Humedad Relativa (%):")
            humedad = resumen['humedad']
            print(f"   Promedio: {humedad['promedio']}%")
            print(f"   Máxima: {humedad['maximo']}%")
            print(f"   Mínima: {humedad['minimo']}%")
            print(f"   Desviación estándar: {humedad['desviacion_std']}%")

        print("\n" + "=" * 50)
