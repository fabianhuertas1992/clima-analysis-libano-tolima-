"""
Módulo para descargar datos climáticos de Líbano, Tolima, Colombia.
Utiliza la API gratuita de Open-Meteo para obtener datos históricos.
No requiere API key.
"""

import requests
import pandas as pd
from datetime import datetime, timedelta


# Coordenadas de Líbano, Tolima, Colombia
LIBANO_TOLIMA = {
    "nombre": "Líbano, Tolima, Colombia",
    "latitud": 4.92,
    "longitud": -75.06
}


class DescargadorClima:
    """
    Clase para descargar datos climáticos de la API Open-Meteo.

    Open-Meteo es una API gratuita que no requiere autenticación.
    Proporciona datos históricos y pronósticos meteorológicos.

    Configurado por defecto para Líbano, Tolima, Colombia.
    """

    BASE_URL = "https://archive-api.open-meteo.com/v1/archive"

    def __init__(self):
        self.datos = None

    def descargar_datos(
        self,
        latitud: float = LIBANO_TOLIMA["latitud"],
        longitud: float = LIBANO_TOLIMA["longitud"],
        fecha_inicio: str = None,
        fecha_fin: str = None
    ) -> pd.DataFrame:
        """
        Descarga datos de temperatura, precipitación y humedad para una ubicación.

        Args:
            latitud: Latitud de la ubicación (-90 a 90). Default: Líbano, Tolima
            longitud: Longitud de la ubicación (-180 a 180). Default: Líbano, Tolima
            fecha_inicio: Fecha de inicio en formato 'YYYY-MM-DD'
            fecha_fin: Fecha de fin en formato 'YYYY-MM-DD'

        Returns:
            DataFrame con columnas: fecha, temperatura_max, temperatura_min,
            temperatura_media, precipitacion, humedad_relativa
        """
        # Si no se especifican fechas, usar últimos 30 días
        if fecha_fin is None:
            fecha_fin = datetime.now().strftime("%Y-%m-%d")
        if fecha_inicio is None:
            fecha_inicio = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")

        parametros = {
            "latitude": latitud,
            "longitude": longitud,
            "start_date": fecha_inicio,
            "end_date": fecha_fin,
            "daily": "temperature_2m_max,temperature_2m_min,temperature_2m_mean,precipitation_sum,relative_humidity_2m_mean",
            "timezone": "auto"
        }

        try:
            respuesta = requests.get(self.BASE_URL, params=parametros, timeout=30)
            respuesta.raise_for_status()
            datos_json = respuesta.json()

            # Crear DataFrame con los datos
            self.datos = pd.DataFrame({
                "fecha": pd.to_datetime(datos_json["daily"]["time"]),
                "temperatura_max": datos_json["daily"]["temperature_2m_max"],
                "temperatura_min": datos_json["daily"]["temperature_2m_min"],
                "temperatura_media": datos_json["daily"]["temperature_2m_mean"],
                "precipitacion": datos_json["daily"]["precipitation_sum"],
                "humedad_relativa": datos_json["daily"]["relative_humidity_2m_mean"]
            })

            print(f"✓ Datos descargados: {len(self.datos)} registros")
            print(f"  Ubicación: Lat {latitud}, Lon {longitud}")
            return self.datos

        except requests.RequestException as e:
            print(f"✗ Error al descargar datos: {e}")
            raise

    def descargar_ultimo_mes(
        self,
        latitud: float = LIBANO_TOLIMA["latitud"],
        longitud: float = LIBANO_TOLIMA["longitud"]
    ) -> pd.DataFrame:
        """
        Descarga datos del último mes para una ubicación.

        Args:
            latitud: Latitud de la ubicación. Default: Líbano, Tolima
            longitud: Longitud de la ubicación. Default: Líbano, Tolima

        Returns:
            DataFrame con datos climáticos del último mes
        """
        hoy = datetime.now()
        hace_un_mes = hoy - timedelta(days=30)

        return self.descargar_datos(
            latitud=latitud,
            longitud=longitud,
            fecha_inicio=hace_un_mes.strftime("%Y-%m-%d"),
            fecha_fin=hoy.strftime("%Y-%m-%d")
        )

    def descargar_ultimo_anio(
        self,
        latitud: float = LIBANO_TOLIMA["latitud"],
        longitud: float = LIBANO_TOLIMA["longitud"]
    ) -> pd.DataFrame:
        """
        Descarga datos del último año para una ubicación.

        Args:
            latitud: Latitud de la ubicación. Default: Líbano, Tolima
            longitud: Longitud de la ubicación. Default: Líbano, Tolima

        Returns:
            DataFrame con datos climáticos del último año
        """
        hoy = datetime.now()
        hace_un_anio = hoy - timedelta(days=365)

        return self.descargar_datos(
            latitud=latitud,
            longitud=longitud,
            fecha_inicio=hace_un_anio.strftime("%Y-%m-%d"),
            fecha_fin=hoy.strftime("%Y-%m-%d")
        )

    def descargar_libano_tolima(self) -> pd.DataFrame:
        """
        Descarga datos de los últimos 30 días para Líbano, Tolima, Colombia.

        Returns:
            DataFrame con datos climáticos de Líbano, Tolima
        """
        print(f"Descargando datos para: {LIBANO_TOLIMA['nombre']}")
        return self.descargar_ultimo_mes()


# Ubicaciones predefinidas (latitud, longitud)
UBICACIONES = {
    "libano_tolima": (4.92, -75.06),  # Ubicación principal
    "madrid": (40.4168, -3.7038),
    "bogota": (4.7110, -74.0721),
    "mexico_city": (19.4326, -99.1332),
    "buenos_aires": (-34.6037, -58.3816),
    "santiago": (-33.4489, -70.6693),
    "lima": (-12.0464, -77.0428),
}
