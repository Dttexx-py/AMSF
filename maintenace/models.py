from django.db import models
from django.utils import timezone
# Create your models here.
#airplane as model
class Airplane(models.Model):
    name = models.CharField(max_length=100)
    idn = models.CharField(max_length=200,default="5X-DTX")
    def __str__(self):
        return self.name
    def total_parts(self):
        return self.parts.count()
    def need_count(self):
        return sum(1 for p in self.parts.all() if p.needs_service())
    def due_count(self):
        return sum(1 for p in self.parts.all() if p.due_soon() )
    def ok_count(self):
        return self.parts.count() - self.need_count()-self.due_count() 
class Part(models.Model):
    airplane = models.ForeignKey(Airplane,on_delete=models.CASCADE,related_name='parts')
    name = models.CharField(max_length=100)
    hours_flown = models.IntegerField(default=0)
    service_interval = models.IntegerField(default=24)
    is_running = models.BooleanField(default=False)
    motion_at = models.DateTimeField(null=True,blank=True)
    def current_hours(self):
        if not self.is_running or not self.motion_at:
            return self.hours_flown
        seconds = (timezone.now() - self.motion_at).total_seconds()
        return self.hours_flown + int(seconds//5)
    def remaining(self):
        return self.service_interval - self.hours_flown
    def service_required(self):
        return self.hours_flown >= self.service_interval
    def due_soon(self):
        return not self.service_required() and self.remaining() <= 100 if self.service_interval >= 168 else self.remaining() <= 15

    def __str__(self) -> str:
        return self.name
    
    def needs_service(self):
        return self.hours_flown >= self.service_interval
class ServiceLog(models.Model):
    part = models.ForeignKey(Part,on_delete=models.CASCADE,related_name='logs')
    airplane = models.ForeignKey(Airplane, on_delete=models.CASCADE)
    hours_served = models.FloatField()
    serviced_at = models.DateTimeField(auto_now_add=True)
    note=models.CharField(max_length=200, blank=True)
    
    def __str__(self):
        return f"{self.part.name} serviced at {self.hours_served}h"
