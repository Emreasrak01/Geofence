from django.contrib import admin
from .models import Location, UserLocation, LocationEntry

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'latitude', 'longitude', 'radius']
    list_filter = ['radius']
    search_fields = ['name', 'description']
    
    fieldsets = (
        ('Temel Bilgiler', {
            'fields': ('name', 'description')
        }),
        ('Koordinatlar', {
            'fields': ('latitude', 'longitude', 'radius'),
            'description': 'Enlem ve boylam bilgilerini giriniz. Yarıçap metre cinsinden.'
        }),
    )

@admin.register(UserLocation)
class UserLocationAdmin(admin.ModelAdmin):
    list_display = ['user', 'latitude', 'longitude', 'timestamp']
    list_filter = ['timestamp', 'user']
    readonly_fields = ['timestamp']
    date_hierarchy = 'timestamp'

@admin.register(LocationEntry)
class LocationEntryAdmin(admin.ModelAdmin):
    list_display = ['user', 'location', 'entry_time', 'exit_time', 'is_active', 'duration']
    list_filter = ['is_active', 'entry_time', 'location']
    search_fields = ['user__username', 'location__name']
    readonly_fields = ['entry_time', 'duration']
    date_hierarchy = 'entry_time'
    
    def duration(self, obj):
        if obj.exit_time:
            delta = obj.exit_time - obj.entry_time
            hours = delta.total_seconds() // 3600
            minutes = (delta.total_seconds() % 3600) // 60
            return f"{int(hours)} saat {int(minutes)} dakika"
        return "Devam ediyor"
    duration.short_description = "Süre"