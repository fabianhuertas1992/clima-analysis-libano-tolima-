"""Tests para el módulo exportador."""

import pytest
import pandas as pd
import os
import tempfile
import shutil
import sys

sys.path.insert(0, 'clima_analysis/src')
from exportador import ExportadorCSV


@pytest.fixture
def directorio_temporal():
    """Crea un directorio temporal para los tests."""
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    shutil.rmtree(temp_dir)


@pytest.fixture
def datos_prueba():
    """Crea un DataFrame de prueba."""
    return pd.DataFrame({
        "fecha": pd.date_range(start="2024-01-01", periods=5, freq="D"),
        "temperatura_max": [25.0, 26.0, 24.0, 27.0, 25.0],
        "temperatura_min": [15.0, 16.0, 14.0, 17.0, 15.0],
        "temperatura_media": [20.0, 21.0, 19.0, 22.0, 20.0],
        "precipitacion": [0.0, 5.0, 10.0, 0.0, 3.0]
    })


@pytest.fixture
def estadisticas_prueba():
    """Crea estadísticas de prueba."""
    return {
        "periodo": {
            "inicio": "2024-01-01",
            "fin": "2024-01-05",
            "total_dias": 5
        },
        "temperatura": {
            "promedio": 20.4,
            "maximo": 27.0,
            "minimo": 14.0
        },
        "precipitacion": {
            "total_mm": 18.0,
            "promedio_diario": 3.6,
            "dias_con_lluvia": 3
        }
    }


@pytest.fixture
def exportador(directorio_temporal):
    """Crea una instancia del exportador."""
    return ExportadorCSV(directorio_salida=directorio_temporal)


class TestExportadorCSV:
    """Tests para la clase ExportadorCSV."""

    def test_inicializacion(self, directorio_temporal):
        """Verifica que el exportador crea el directorio."""
        nuevo_dir = os.path.join(directorio_temporal, "nuevo")
        exportador = ExportadorCSV(directorio_salida=nuevo_dir)
        assert os.path.exists(nuevo_dir)

    def test_exportar_datos_crudos(self, exportador, datos_prueba):
        """Verifica la exportación de datos crudos."""
        ruta = exportador.exportar_datos_crudos(datos_prueba, nombre="test_datos")

        assert os.path.exists(ruta)
        assert ruta.endswith(".csv")

        # Verificar contenido
        datos_leidos = pd.read_csv(ruta)
        assert len(datos_leidos) == 5
        assert "temperatura_max" in datos_leidos.columns

    def test_exportar_estadisticas(self, exportador, estadisticas_prueba):
        """Verifica la exportación de estadísticas."""
        ruta = exportador.exportar_estadisticas(estadisticas_prueba, nombre="test_stats")

        assert os.path.exists(ruta)

        datos_leidos = pd.read_csv(ruta)
        assert "categoria" in datos_leidos.columns
        assert "metrica" in datos_leidos.columns
        assert "valor" in datos_leidos.columns

    def test_exportar_estadisticas_mensuales(self, exportador):
        """Verifica la exportación de estadísticas mensuales."""
        datos_mensuales = pd.DataFrame({
            "temp_promedio": [20.0, 22.0],
            "precip_total": [50.0, 30.0]
        })
        datos_mensuales.index = pd.PeriodIndex(["2024-01", "2024-02"], freq="M")
        datos_mensuales.index.name = "mes"

        ruta = exportador.exportar_estadisticas_mensuales(
            datos_mensuales, nombre="test_mensuales"
        )

        assert os.path.exists(ruta)

    def test_exportar_todo(self, exportador, datos_prueba, estadisticas_prueba):
        """Verifica la exportación completa."""
        rutas = exportador.exportar_todo(datos_prueba, estadisticas_prueba)

        assert "datos_crudos" in rutas
        assert "estadisticas" in rutas
        assert os.path.exists(rutas["datos_crudos"])
        assert os.path.exists(rutas["estadisticas"])

    def test_nombre_automatico_con_timestamp(self, exportador, datos_prueba):
        """Verifica que se genera un nombre con timestamp."""
        ruta = exportador.exportar_datos_crudos(datos_prueba)

        assert "datos_climaticos_" in ruta
        assert os.path.exists(ruta)
