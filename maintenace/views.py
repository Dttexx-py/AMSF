from django.shortcuts import render, redirect
from .models import Airplane, Part,ServiceLog
import math
from django.utils import timezone
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def home(request):
    airplanes = Airplane.objects.prefetch_related('parts').all()
    query = request.GET.get('q', '')
    if query:
        parts_show = Airplane.objects.filter(name__icontains = query)
    else:
        parts_show = Airplane.objects.all()
    plane = request.GET.get('a','')
    if plane:
        planes = Airplane.objects.filter(name__icontains=plane)
    else:
        planes = Airplane.objects.all()
    def airplane_store():
        store={}
        for a in airplanes:
            store[a.name]=a
        return store
    all_parts = Part.objects.all()
    total_planes = airplanes.count()
    total_parts = all_parts.count()
    needs_service=sum(1 for x in all_parts if x.needs_service())
    due_soon = sum(1 for p in all_parts if p.due_soon())
    total_hours = sum(p.current_hours() for p in all_parts)
    store = airplane_store()
    return render(request, 'home.html', {
        'airplanes':store,
        'parts':parts_show,
        'total_planes':total_planes,
        'total_parts':total_parts,
        'needs_service':needs_service,
        'due_soon':due_soon,
        'total_hours':int(total_hours),
        'query':query,
        'planes':planes,
        'plane':plane
        })
@login_required
def add_part(request,airplane_id):
    if request.method == 'POST':
        airplane = Airplane.objects.get(id=airplane_id)
        Part.objects.create(airplane=airplane,name=request.POST.get('name'))
        return redirect('home')
    return render(request, '/')
@login_required
def delete_part(request,part_id):
    part = Part.objects.get(id=part_id)
    if request.method =='POST':
        part.delete()
        return redirect("home")
    return render(request,'delete.html',{'part':part})
@login_required
def edit_part(request, part_id):
    part = Part.objects.get(id=part_id)
    if request.method== 'POST':
        part.name = request.POST['name']
        part.hours_flown = int(request.POST['hours'])
        part.service_interval = int(request.POST['interval'])
        part.save()
        return redirect('home')
    return render(request,'edit.html',{'part':part})
@login_required
def mark_serviced(request, part_id):
    part = Part.objects.get(id=part_id)
    ServiceLog.objects.create(part=part,airplane=part.airplane,hours_served=part.current_hours(),note="Serviced")
    part.hours_flown = 0
    part.save()
    return redirect('/')
@login_required
def toggle_motion(request, part_id):
    part = Part.objects.get(id=part_id)
    if part.is_running:
        part.hours_flown = part.current_hours()
        part.is_running = False
        part.motion_at = None
        part.save()
        return redirect('/?motion=stopped')
    else:
        part.is_running = True
        part.motion_at = timezone.now()
        part.save()
        return redirect('/?motion=started')
@login_required
def add_airplane(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        idn = request.POST.get('id_No')
        if name:
            Airplane.objects.create(name=name,idn=idn)
    return redirect('home')
@login_required
def start_all(request,airplane_id):
    airplane = Airplane.objects.get(id=airplane_id)
    now = timezone.now()
    for part in airplane.parts.all():
        if not part.is_running:
            part.is_running = True
            part.motion_at = now
            part.save()
    return redirect('/?motion=started_all')
@login_required
def stop_all(request, airplane_id):
    airplane = Airplane.objects.get(id=airplane_id)
    now = timezone.now()
    for part in airplane.parts.all():
        if part.is_running:
            part.hours_flown = part.current_hours()
            part.is_running = False
            part.motion_at = None
            part.save()    
    return redirect('/?motion=stopped_all')
@login_required
def add_page(request):
    airplanes = Airplane.objects.all()
    return render(request,'add.html',{'airplanes':airplanes})
def contacts(request):
    Whatsapp = "+256-745-204-565"
    return render(request,'contacts.html',{'Whatsapp':Whatsapp})
@login_required
def add_part_from_page(request):
    if request.method == 'POST':
        airplane_id = request.POST.get('airplane_id')
        name = request.POST.get('name')
        if  airplane_id and name:
            airplane = Airplane.objects.get(id=airplane_id)
            Part.objects.create(airplane=airplane,name=name)
    return redirect('/add/')
def history(request):
    logs = ServiceLog.objects.all().order_by('-serviced_at')
    return render(request,'history.html',{'logs':logs})