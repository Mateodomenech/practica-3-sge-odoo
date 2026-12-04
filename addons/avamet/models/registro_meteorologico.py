from odoo import models, fields


class RegistroMeteorologico(models.Model):
    _name = 'avamet.registro'
    _description = 'Registro meteorológico AVAMET'
    _order = 'live_updated desc'

    # Identificación y webcams
    live_updated = fields.Datetime(string='Fecha y hora', required=True)
    webcam1_image = fields.Image(string='Imagen Webcam 1')
    webcam2_image = fields.Image(string='Imagen Webcam 2')

    webcam1_file = fields.Char(string='Archivo Webcam 1')
    webcam2_file = fields.Char(string='Archivo Webcam 2')

    # Datos meteorológicos actuales
    live_temp = fields.Float(string='Temperatura (°C)')
    live_temp_min = fields.Float(string='Temperatura mínima (°C)')
    live_temp_max = fields.Float(string='Temperatura máxima (°C)')
    live_humidity = fields.Float(string='Humedad (%)')
    live_pressure = fields.Float(string='Presión (hPa)')
    live_wind_kmh = fields.Float(string='Velocidad del viento (km/h)')
    live_wind_dir = fields.Char(string='Dirección del viento')
    live_gust_kmh = fields.Float(string='Racha (km/h)')
    live_rain_mm = fields.Float(string='Precipitación (mm)')
    live_rain_1h_mm = fields.Float(string='Precipitación última hora (mm)')

    # Intervalo de datos
    series_start_utc = fields.Char(string='Inicio de serie UTC')
    series_end_utc = fields.Char(string='Fin de serie UTC')

    # Temperatura últimos 7 días
    temp_points_7d = fields.Integer(string='Puntos temperatura 7 días')
    temp_last_7d = fields.Float(string='Última temperatura 7 días')
    temp_min_7d = fields.Float(string='Temperatura mínima 7 días')
    temp_max_7d = fields.Float(string='Temperatura máxima 7 días')
    temp_mean_7d = fields.Float(string='Temperatura media 7 días')

    # Humedad últimos 7 días
    humidity_points_7d = fields.Integer(string='Puntos humedad 7 días')
    humidity_last_7d = fields.Float(string='Última humedad 7 días')
    humidity_min_7d = fields.Float(string='Humedad mínima 7 días')
    humidity_max_7d = fields.Float(string='Humedad máxima 7 días')
    humidity_mean_7d = fields.Float(string='Humedad media 7 días')

    # Viento últimos 7 días
    wind_points_7d = fields.Integer(string='Puntos viento 7 días')
    wind_last_7d = fields.Float(string='Último viento 7 días')
    wind_min_7d = fields.Float(string='Viento mínimo 7 días')
    wind_max_7d = fields.Float(string='Viento máximo 7 días')
    wind_mean_7d = fields.Float(string='Viento medio 7 días')

    # Presión últimos 7 días
    pressure_points_7d = fields.Integer(string='Puntos presión 7 días')
    pressure_last_7d = fields.Float(string='Última presión 7 días')
    pressure_min_7d = fields.Float(string='Presión mínima 7 días')
    pressure_max_7d = fields.Float(string='Presión máxima 7 días')
    pressure_mean_7d = fields.Float(string='Presión media 7 días')

    last_wind_dir_deg = fields.Float(string='Última dirección del viento (°)')
    last_rain_cumulative_mm = fields.Float(string='Última precipitación acumulada (mm)')
    pressure_change_3h = fields.Float(string='Cambio presión 3 horas (hPa)')

    # Resumen mensual
    month = fields.Char(string='Mes')
    month_days = fields.Integer(string='Días del mes')
    month_temp_min = fields.Float(string='Temperatura mínima mensual')
    month_temp_mean = fields.Float(string='Temperatura media mensual')
    month_temp_max = fields.Float(string='Temperatura máxima mensual')
    month_humidity_mean = fields.Float(string='Humedad media mensual')
    month_pressure_mean = fields.Float(string='Presión media mensual')
    month_wind_mean = fields.Float(string='Viento medio mensual')
    month_gust_max = fields.Float(string='Racha máxima mensual')
    month_rain_total = fields.Float(string='Precipitación mensual')
    month_rainy_days = fields.Integer(string='Días lluviosos')

    # Resumen diario
    day = fields.Char(string='Día')
    day_temp_min = fields.Float(string='Temperatura mínima diaria')
    day_temp_mean = fields.Float(string='Temperatura media diaria')
    day_temp_max = fields.Float(string='Temperatura máxima diaria')
    day_hum_min = fields.Float(string='Humedad mínima diaria')
    day_hum_mean = fields.Float(string='Humedad media diaria')
    day_hum_max = fields.Float(string='Humedad máxima diaria')
    day_pres_min = fields.Float(string='Presión mínima diaria')
    day_pres_mean = fields.Float(string='Presión media diaria')
    day_pres_max = fields.Float(string='Presión máxima diaria')
    day_wind_dir = fields.Char(string='Dirección del viento diaria')
    day_wind_mean = fields.Float(string='Viento medio diario')
    day_gust_max = fields.Float(string='Racha máxima diaria')
    day_rain_mm = fields.Float(string='Precipitación diaria')
    day_index_n = fields.Float(string='Índice N diario')
    day_index_p0 = fields.Float(string='Índice P0 diario')

    # Previsión a dos días
    forecast_2d_date = fields.Char(string='Fecha previsión')
    forecast_2d_temp_min_c = fields.Float(string='Temperatura mínima prevista')
    forecast_2d_temp_mean_c = fields.Float(string='Temperatura media prevista')
    forecast_2d_temp_max_c = fields.Float(string='Temperatura máxima prevista')
    forecast_2d_precip_mm = fields.Float(string='Precipitación prevista')
    forecast_2d_humidity_mean_pct = fields.Float(string='Humedad media prevista')
    forecast_2d_wind_mean_kmh = fields.Float(string='Viento medio previsto')
    forecast_2d_gust_max_kmh = fields.Float(string='Racha máxima prevista')
    forecast_2d_pressure_mean_hpa = fields.Float(string='Presión media prevista')
    forecast_2d_cloud_mean_pct = fields.Float(string='Nubosidad media prevista')
