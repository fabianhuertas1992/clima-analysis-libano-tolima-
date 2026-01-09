"""Tests para el módulo de análisis."""

import pytest
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import sys

sys.path.insert(0, 'clima_analysis/src')
from analisis import AnalizadorClima


@pytest.fixture
def datos_prueba():
    """Crea un DataFrame de prueba con datos climáticos."""
    fechas = pd.date_range(start="2024-01-01", periods=30, freq="D")
    return pd.DataFrame({
        "fecha": fechas,
        "temperatura_max": [25 + i % 5 for i in range(30)],
        "temperatura_min": [15 + i % 3 for i in range(30)],
        "temperatura_media": [20 + i % 4 for i in range(30)],
        "precipitacion": [0 if i % 3 == 0 else i % 10 for i in range(30)]
    })


@pytest.fixture
def analizador(datos_prueba):
    """Crea una instancia del analizador con datos de prueba."""
    return AnalizadorClima(datos_prueba)


class TestAnalizadorClima:
    """Tests para la clase AnalizadorClima."""

    def test_inicializacion(self, analizador, datos_prueba):
        """Verifica que el analizador se inicializa correctamente."""
        assert analizador.datos is not None
        assert len(analizador.datos) == 30
        assert analizador.resultados == {}

    def test_calcular_estadisticas_temperatura(self, analizador):
        """Verifica el cálculo de estadísticas de temperatura."""
        stats = analizador.calcular_estadisticas_temperatura()

        assert "promedio" in stats
        assert "maximo" in stats
        assert "minimo" in stats
        assert "desviacion_std" in stats
        assert "mediana" in stats

        assert isinstance(stats["promedio"], float)
        assert stats["maximo"] >= stats["promedio"]
        assert stats["minimo"] <= stats["promedio"]

    def test_calcular_estadisticas_precipitacion(self, analizador):
        """Verifica el cálculo de estadísticas de precipitación."""
        stats = analizador.calcular_estadisticas_precipitacion()

        assert "total_mm" in stats
        assert "promedio_diario" in stats
        assert "maximo_diario" in stats
        assert "dias_con_lluvia" in stats
        assert "dias_sin_lluvia" in stats

        assert stats["dias_con_lluvia"] + stats["dias_sin_lluvia"] == 30
        assert stats["total_mm"] >= 0

    def test_calcular_estadisticas_mensuales(self, analizador):
        """Verifica el cálculo de estadísticas mensuales."""
        mensuales = analizador.calcular_estadisticas_mensuales()

        assert isinstance(mensuales, pd.DataFrame)
        assert "temp_promedio" in mensuales.columns
        assert "precip_total" in mensuales.columns

    def test_generar_resumen(self, analizador):
        """Verifica la generación del resumen completo."""
        resumen = analizador.generar_resumen()

        assert "periodo" in resumen
        assert "temperatura" in resumen
        assert "precipitacion" in resumen

        assert "inicio" in resumen["periodo"]
        assert "fin" in resumen["periodo"]
        assert "total_dias" in resumen["periodo"]
        assert resumen["periodo"]["total_dias"] == 30


class TestCasosEspeciales:
    """Tests para casos especiales y edge cases."""

    def test_datos_un_solo_dia(self):
        """Verifica el comportamiento con un solo día de datos."""
        datos = pd.DataFrame({
            "fecha": [datetime(2024, 1, 1)],
            "temperatura_max": [25.0],
            "temperatura_min": [15.0],
            "temperatura_media": [20.0],
            "precipitacion": [5.0]
        })

        analizador = AnalizadorClima(datos)
        resumen = analizador.generar_resumen()

        assert resumen["periodo"]["total_dias"] == 1
        assert resumen["temperatura"]["promedio"] == 20.0

    def test_sin_precipitacion(self):
        """Verifica el comportamiento cuando no hay precipitación."""
        datos = pd.DataFrame({
            "fecha": pd.date_range(start="2024-01-01", periods=10, freq="D"),
            "temperatura_max": [25.0] * 10,
            "temperatura_min": [15.0] * 10,
            "temperatura_media": [20.0] * 10,
            "precipitacion": [0.0] * 10
        })

        analizador = AnalizadorClima(datos)
        stats = analizador.calcular_estadisticas_precipitacion()

        assert stats["total_mm"] == 0
        assert stats["dias_con_lluvia"] == 0
        assert stats["dias_sin_lluvia"] == 10
