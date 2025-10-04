from django.core.management.base import BaseCommand
from tracker.models import Location

class Command(BaseCommand):
    help = 'Örnek lokasyonlar oluşturur'

    def handle(self, *args, **options):
        sample_locations = [
            {
                'name': 'Ofis Merkezi',
                'latitude': 37.0661,  # Adana koordinatları örnek
                'longitude': 35.1795,
                'radius': 50,
                'description': 'Ana ofis binası'
            },
            {
                'name': 'Şube 1',
                'latitude': 37.0700,
                'longitude': 35.1800,
                'radius': 100,
                'description': 'Birinci şube'
            },
            {
                'name': 'Depo',
                'latitude': 37.0650,
                'longitude': 35.1750,
                'radius': 75,
                'description': 'Ana depo binası'
            }
        ]
        
        for loc_data in sample_locations:
            location, created = Location.objects.get_or_create(
                name=loc_data['name'],
                defaults=loc_data
            )
            
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Lokasyon oluşturuldu: {location.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Lokasyon zaten mevcut: {location.name}')
                )