"""Tests para el módulo descargador."""

import pytest
from unittest.mock import patch, MagicMock
import pandas as pd
import sys

sys.path.insert(0, 'clima_analysis/src')
from descargador import DescargadorClima, UBICACIONES


class TestDescargadorClima:
    """Tests para la clase DescargadorClima."""

    def test_inicializacion(self):
        """Verifica la inicialización del descargador."""
        descargador = DescargadorClima()
        assert descargador.datos is None
        assert descargador.BASE_URL == "https://archive-api.open-meteo.com/v1/archive"

    def test_ubicaciones_predefinidas(self):
        """Verifica que existen las ubicaciones predefinidas."""
        assert "madrid" in UBICACIONES
        assert "bogota" in UBICACIONES
        assert "mexico_city" in UBICACIONES
        assert "buenos_aires" in UBICACIONES
        assert "santiago" in UBICACIONES
        assert "lima" in UBICACIONES

    def test_formato_ubicaciones(self):
        """Verifica el formato de las coordenadas."""
        for nombre, coords in UBICACIONES.items():
            assert isinstance(coords, tuple)
            assert len(coords) == 2
            lat, lon = coords
            assert -90 <= lat <= 90, f"Latitud inválida para {nombre}"
            assert -180 <= lon <= 180, f"Longitud inválida para {nombre}"

    @patch('descargador.requests.get')
    def test_descargar_datos_exitoso(self, mock_get):
        """Verifica la descarga exitosa de datos."""
        # Mock de la respuesta de la API
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "daily": {
                "time": ["2024-01-01", "2024-01-02", "2024-01-03"],
                "temperature_2m_max": [25.0, 26.0, 24.0],
                "temperature_2m_min": [15.0, 16.0, 14.0],
                "temperature_2m_mean": [20.0, 21.0, 19.0],
                "precipitation_sum": [0.0, 5.0, 10.0]
            }
        }
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        descargador = DescargadorClima()
        datos = descargador.descargar_datos(
            latitud=4.7110,
            longitud=-74.0721,
            fecha_inicio="2024-01-01",
            fecha_fin="2024-01-03"
        )

        assert isinstance(datos, pd.DataFrame)
        assert len(datos) == 3
        assert "fecha" in datos.columns
        assert "temperatura_max" in datos.columns
        assert "temperatura_min" in datos.columns
        assert "temperatura_media" in datos.columns
        assert "precipitacion" in datos.columns

    @patch('descargador.requests.get')
    def test_descargar_datos_error(self, mock_get):
        """Verifica el manejo de errores en la descarga."""
        import requests
        mock_get.side_effect = requests.RequestException("Error de conexión")

        descargador = DescargadorClima()

        with pytest.raises(requests.RequestException):
            descargador.descargar_datos(
                latitud=4.7110,
                longitud=-74.0721,
                fecha_inicio="2024-01-01",
                fecha_fin="2024-01-03"
            )

    @patch('descargador.requests.get')
    def test_descargar_ultimo_mes(self, mock_get):
        """Verifica la descarga del último mes."""
        mock_response = MagicMock()
        mock_response.json.return_value = {
            "daily": {
                "time": ["2024-01-01"],
                "temperature_2m_max": [25.0],
                "temperature_2m_min": [15.0],
                "temperature_2m_mean": [20.0],
                "precipitation_sum": [0.0]
            }
        }
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response

        descargador = DescargadorClima()
        datos = descargador.descargar_ultimo_mes(4.7110, -74.0721)

        assert mock_get.called
        assert isinstance(datos, pd.DataFrame)
