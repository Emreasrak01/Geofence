from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.utils import timezone
import json
from .models import Location, UserLocation, LocationEntry

@login_required
def dashboard(request):
    locations = list(
        Location.objects.values('id', 'name', 'latitude', 'longitude', 'radius')
    )
    user_entries = LocationEntry.objects.filter(user=request.user, is_active=True)
    return render(request, 'tracker/dashboard.html', {
        'locations': locations,
        'user_entries': user_entries
    })

@csrf_exempt
@login_required
def update_location(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            lat = float(data.get('latitude'))
            lon = float(data.get('longitude'))

            UserLocation.objects.create(
                user=request.user,
                latitude=lat,
                longitude=lon
            )

            notifications = []
            all_locations = Location.objects.all()

            for location in all_locations:
                is_inside = location.is_user_inside(lat, lon)
                current_entry = LocationEntry.objects.filter(
                    user=request.user,
                    location=location,
                    is_active=True
                ).first()

                if is_inside and not current_entry:
                    LocationEntry.objects.create(
                        user=request.user,
                        location=location,
                        is_active=True
                    )
                    notifications.append({
                        'type': 'entry',
                        'location': location.name,
                        'message': f"{location.name} bölgesine giriş yaptınız!",
                        'time': timezone.now().strftime('%H:%M:%S')
                    })

                elif not is_inside and current_entry:
                    current_entry.is_active = False
                    current_entry.exit_time = timezone.now()
                    current_entry.save()
                    notifications.append({
                        'type': 'exit',
                        'location': location.name,
                        'message': f"{location.name} bölgesinden çıkış yaptınız!",
                        'time': timezone.now().strftime('%H:%M:%S')
                    })

            return JsonResponse({
                'status': 'success',
                'notifications': notifications,
                'current_location': {
                    'latitude': lat,
                    'longitude': lon
                }
            })

        except Exception as e:
            return JsonResponse({
                'status': 'error',
                'message': str(e)
            })

    return JsonResponse({'status': 'error', 'message': 'Invalid request method'})

@login_required
def location_history(request):
    entries = LocationEntry.objects.filter(user=request.user).order_by('-entry_time')[:20]
    return render(request, 'tracker/history.html', {'entries': entries})
