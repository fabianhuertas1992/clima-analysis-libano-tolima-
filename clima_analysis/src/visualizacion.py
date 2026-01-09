"""
Módulo para visualización de datos climáticos.
Genera gráficos de línea y barras usando matplotlib.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path


class VisualizadorClima:
    """
    Clase para generar visualizaciones de datos climáticos.
    """

    def __init__(self, datos: pd.DataFrame, directorio_salida: str = "output"):
        """
        Inicializa el visualizador.

        Args:
            datos: DataFrame con datos climáticos
            directorio_salida: Carpeta donde guardar los gráficos
        """
        self.datos = datos
        self.directorio_salida = Path(directorio_salida)
        self.directorio_salida.mkdir(parents=True, exist_ok=True)

        # Configurar estilo de matplotlib
        plt.style.use('seaborn-v0_8-whitegrid')
        plt.rcParams['figure.figsize'] = (12, 6)
        plt.rcParams['font.size'] = 10

    def grafico_temperatura_linea(self, guardar: bool = True) -> plt.Figure:
        """
        Genera un gráfico de línea con la evolución de temperatura.

        Args:
            guardar: Si True, guarda el gráfico en archivo

        Returns:
            Figura de matplotlib
        """
        fig, ax = plt.subplots(figsize=(14, 6))

        # Graficar temperaturas
        ax.plot(self.datos["fecha"], self.datos["temperatura_max"],
                label="Máxima", color="red", alpha=0.7, linewidth=1.5)
        ax.plot(self.datos["fecha"], self.datos["temperatura_media"],
                label="Media", color="orange", alpha=0.9, linewidth=2)
        ax.plot(self.datos["fecha"], self.datos["temperatura_min"],
                label="Mínima", color="blue", alpha=0.7, linewidth=1.5)

        # Área sombreada entre máxima y mínima
        ax.fill_between(self.datos["fecha"],
                        self.datos["temperatura_min"],
                        self.datos["temperatura_max"],
                        alpha=0.2, color="gray")

        ax.set_xlabel("Fecha")
        ax.set_ylabel("Temperatura (°C)")
        ax.set_title("Evolución de Temperatura")
        ax.legend(loc="upper right")
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
        ax.xaxis.set_major_locator(mdates.AutoDateLocator())
        plt.xticks(rotation=45)
        plt.tight_layout()

        if guardar:
            ruta = self.directorio_salida / "temperatura_linea.png"
            fig.savefig(ruta, dpi=150, bbox_inches='tight')
            print(f"✓ Gráfico guardado: {ruta}")

        return fig

    def grafico_precipitacion_barras(self, guardar: bool = True) -> plt.Figure:
        """
        Genera un gráfico de barras con la precipitación diaria.

        Args:
            guardar: Si True, guarda el gráfico en archivo

        Returns:
            Figura de matplotlib
        """
        fig, ax = plt.subplots(figsize=(14, 6))

        # Gráfico de barras
        colores = ['steelblue' if p > 0 else 'lightgray'
                   for p in self.datos["precipitacion"]]
        ax.bar(self.datos["fecha"], self.datos["precipitacion"],
               color=colores, alpha=0.8, width=0.8)

        # Línea de promedio
        promedio = self.datos["precipitacion"].mean()
        ax.axhline(y=promedio, color='red', linestyle='--',
                   label=f'Promedio: {promedio:.1f} mm')

        ax.set_xlabel("Fecha")
        ax.set_ylabel("Precipitación (mm)")
        ax.set_title("Precipitación Diaria")
        ax.legend(loc="upper right")
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d"))
        ax.xaxis.set_major_locator(mdates.AutoDateLocator())
        plt.xticks(rotation=45)
        plt.tight_layout()

        if guardar:
            ruta = self.directorio_salida / "precipitacion_barras.png"
            fig.savefig(ruta, dpi=150, bbox_inches='tight')
            print(f"✓ Gráfico guardado: {ruta}")

        return fig

    def grafico_estadisticas_mensuales(self, guardar: bool = True) -> plt.Figure:
        """
        Genera un gráfico combinado con estadísticas mensuales.

        Args:
            guardar: Si True, guarda el gráfico en archivo

        Returns:
            Figura de matplotlib
        """
        # Agrupar por mes
        datos_mensuales = self.datos.copy()
        datos_mensuales["mes"] = datos_mensuales["fecha"].dt.to_period("M")

        resumen_mensual = datos_mensuales.groupby("mes").agg({
            "temperatura_media": "mean",
            "precipitacion": "sum"
        }).reset_index()
        resumen_mensual["mes_str"] = resumen_mensual["mes"].astype(str)

        # Crear figura con dos ejes Y
        fig, ax1 = plt.subplots(figsize=(12, 6))
        ax2 = ax1.twinx()

        # Barras de precipitación
        x = range(len(resumen_mensual))
        barras = ax1.bar(x, resumen_mensual["precipitacion"],
                         color="steelblue", alpha=0.7, label="Precipitación")
        ax1.set_ylabel("Precipitación (mm)", color="steelblue")
        ax1.tick_params(axis='y', labelcolor="steelblue")

        # Línea de temperatura
        linea = ax2.plot(x, resumen_mensual["temperatura_media"],
                         color="red", marker="o", linewidth=2,
                         markersize=8, label="Temperatura media")
        ax2.set_ylabel("Temperatura (°C)", color="red")
        ax2.tick_params(axis='y', labelcolor="red")

        ax1.set_xlabel("Mes")
        ax1.set_title("Resumen Mensual: Temperatura y Precipitación")
        ax1.set_xticks(x)
        ax1.set_xticklabels(resumen_mensual["mes_str"], rotation=45)

        # Leyenda combinada
        lineas1, etiquetas1 = ax1.get_legend_handles_labels()
        lineas2, etiquetas2 = ax2.get_legend_handles_labels()
        ax1.legend(lineas1 + lineas2, etiquetas1 + etiquetas2, loc="upper left")

        plt.tight_layout()

        if guardar:
            ruta = self.directorio_salida / "estadisticas_mensuales.png"
            fig.savefig(ruta, dpi=150, bbox_inches='tight')
            print(f"✓ Gráfico guardado: {ruta}")

        return fig

    def generar_todos_graficos(self) -> None:
        """
        Genera y guarda todos los gráficos disponibles.
        """
        print("\nGenerando gráficos...")
        self.grafico_temperatura_linea()
        self.grafico_precipitacion_barras()
        self.grafico_estadisticas_mensuales()
        print("✓ Todos los gráficos generados")
        plt.close('all')
