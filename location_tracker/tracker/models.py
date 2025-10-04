from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import math

class Location(models.Model):
    name = models.CharField(max_length=100, verbose_name="Lokasyon Adı")
    latitude = models.FloatField(verbose_name="Enlem")
    longitude = models.FloatField(verbose_name="Boylam")
    radius = models.IntegerField(default=100, verbose_name="Yarıçap (metre)")
    description = models.TextField(blank=True, verbose_name="Açıklama")
    
    def __str__(self):
        return self.name
    
    def is_user_inside(self, user_lat, user_lon):
        """Kullanıcının bu lokasyonun içinde olup olmadığını kontrol et"""
        distance = self.calculate_distance(user_lat, user_lon)
        return distance <= self.radius
    
    def calculate_distance(self, lat2, lon2):
        """İki nokta arasındaki mesafeyi hesapla (Haversine formülü)"""
        R = 6371000  # Dünya yarıçapı (metre)
        lat1_rad = math.radians(self.latitude)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - self.latitude)
        delta_lon = math.radians(lon2 - self.longitude)
        
        a = (math.sin(delta_lat/2)**2 + 
             math.cos(lat1_rad) * math.cos(lat2_rad) * 
             math.sin(delta_lon/2)**2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        distance = R * c
        
        return distance

class UserLocation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-timestamp']

class LocationEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    entry_time = models.DateTimeField(auto_now_add=True)
    exit_time = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        status = "İçeride" if self.is_active else "Çıktı"
        return f"{self.user.username} - {self.location.name} ({status})"