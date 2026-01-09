"""Tests para el módulo de visualización."""

import pytest
import pandas as pd
import matplotlib.pyplot as plt
import tempfile
import shutil
import os
import sys

sys.path.insert(0, 'clima_analysis/src')
from visualizacion import VisualizadorClima


@pytest.fixture
def directorio_temporal():
    """Crea un directorio temporal para los tests."""
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    shutil.rmtree(temp_dir)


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
def visualizador(datos_prueba, directorio_temporal):
    """Crea una instancia del visualizador."""
    return VisualizadorClima(datos_prueba, directorio_salida=directorio_temporal)


class TestVisualizadorClima:
    """Tests para la clase VisualizadorClima."""

    def test_inicializacion(self, datos_prueba, directorio_temporal):
        """Verifica la inicialización del visualizador."""
        viz = VisualizadorClima(datos_prueba, directorio_salida=directorio_temporal)

        assert viz.datos is not None
        assert len(viz.datos) == 30
        assert os.path.exists(viz.directorio_salida)

    def test_grafico_temperatura_linea(self, visualizador, directorio_temporal):
        """Verifica la generación del gráfico de temperatura."""
        fig = visualizador.grafico_temperatura_linea(guardar=True)

        assert isinstance(fig, plt.Figure)
        assert os.path.exists(os.path.join(directorio_temporal, "temperatura_linea.png"))

        plt.close(fig)

    def test_grafico_temperatura_sin_guardar(self, visualizador):
        """Verifica la generación sin guardar archivo."""
        fig = visualizador.grafico_temperatura_linea(guardar=False)

        assert isinstance(fig, plt.Figure)
        plt.close(fig)

    def test_grafico_precipitacion_barras(self, visualizador, directorio_temporal):
        """Verifica la generación del gráfico de precipitación."""
        fig = visualizador.grafico_precipitacion_barras(guardar=True)

        assert isinstance(fig, plt.Figure)
        assert os.path.exists(os.path.join(directorio_temporal, "precipitacion_barras.png"))

        plt.close(fig)

    def test_grafico_estadisticas_mensuales(self, visualizador, directorio_temporal):
        """Verifica la generación del gráfico de estadísticas mensuales."""
        fig = visualizador.grafico_estadisticas_mensuales(guardar=True)

        assert isinstance(fig, plt.Figure)
        assert os.path.exists(os.path.join(directorio_temporal, "estadisticas_mensuales.png"))

        plt.close(fig)

    def test_generar_todos_graficos(self, visualizador, directorio_temporal):
        """Verifica la generación de todos los gráficos."""
        visualizador.generar_todos_graficos()

        archivos_esperados = [
            "temperatura_linea.png",
            "precipitacion_barras.png",
            "estadisticas_mensuales.png"
        ]

        for archivo in archivos_esperados:
            ruta = os.path.join(directorio_temporal, archivo)
            assert os.path.exists(ruta), f"No se encontró {archivo}"


class TestCasosEspeciales:
    """Tests para casos especiales."""

    def test_datos_minimos(self, directorio_temporal):
        """Verifica el comportamiento con datos mínimos (un día)."""
        datos = pd.DataFrame({
            "fecha": [pd.Timestamp("2024-01-01")],
            "temperatura_max": [25.0],
            "temperatura_min": [15.0],
            "temperatura_media": [20.0],
            "precipitacion": [5.0]
        })

        viz = VisualizadorClima(datos, directorio_salida=directorio_temporal)
        fig = viz.grafico_temperatura_linea(guardar=False)

        assert isinstance(fig, plt.Figure)
        plt.close(fig)
