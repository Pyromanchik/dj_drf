from django.db import models

class Sensor(models.Model):
    name = models.CharField(max_length=100, verbose_name='Название')
    description = models.TextField(blank=True, null=True, verbose_name='Описание')

    def __str__(self):
        return self.name


class Measurement(models.Model):
    sensor = models.ForeignKey(Sensor, related_name='measurements', on_delete=models.CASCADE, verbose_name='Датчик')
    temperature = models.FloatField(verbose_name='Температура')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата измерения')
    image = models.ImageField(upload_to='measurements/', blank=True, null=True, verbose_name='Изображение')  # Доп. задание

    def __str__(self):
        return f'{self.sensor.name}: {self.temperature}°C'