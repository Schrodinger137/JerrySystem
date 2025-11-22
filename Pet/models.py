from django.db import models
from django.contrib.auth.models import User
from JerrySystem.models import user_to_json 

# Create your models here.

class Breed(models.Model):
    id_breed = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    
    def __str__(self):
        return str(self.name)
    
    def to_json(self):
        return {
            'id': self.id_breed,
            'name': self.name,
        }
        
class Species(models.Model):
    id_species = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    breed = models.ForeignKey(Breed, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return f'{self.name} {self.breed}'
    
    def to_json(self):
        return {
            'id': self.id_species,
            'name': self.name,
            'breed': self.breed.to_json(),
        }
        
class Pet(models.Model):
    id_pet = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    species = models.ForeignKey(Species, on_delete=models.SET_NULL, null=True)
    birthday = models.DateField(null=True)
    age = models.IntegerField(default=0)
    gender = models.CharField(max_length=1, choices=[('M', 'Male'), ('F', 'Female')], null=True)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    
    def __str__(self):
        return str(self.name)
    
    def to_json(self):
        return {
            'id': self.id_pet,
            'name': self.name,
            'species': self.species.to_json(),
            'owner': user_to_json(self.owner),
        }
        
class WaterControl(models.Model):
    id_water_control = models.AutoField(primary_key=True)
    pet = models.ForeignKey(Pet, on_delete=models.SET_NULL, null=True, related_name="water_controls")
    ph = models.FloatField(help_text="Nivel de pH del agua (0 - 14)")
    temperature = models.FloatField(null=True, blank=True, help_text="Temperatura en °C")
    turbidity = models.FloatField(null=True, blank=True, help_text="Nivel de turbidez (NTU)")
    dissolved_oxygen = models.FloatField(null=True, blank=True, help_text="Oxígeno disuelto en mg/L")
    tds = models.FloatField(null=True, blank=True, help_text="Total de sólidos disueltos (ppm)")
    conductivity = models.FloatField(null=True, blank=True, help_text="Conductividad eléctrica (µS/cm)")
    nitrites = models.FloatField(null=True, blank=True, help_text="Concentración de nitritos (mg/L)")
    nitrates = models.FloatField(null=True, blank=True, help_text="Concentración de nitratos (mg/L)")
    date_recorded = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Control de agua para {self.pet.name} - {self.date_recorded.strftime('%Y-%m-%d %H:%M')}"
    
    def to_json(self):
        return{
            'id': self.id_water_control,
            'pet': self.pet.name,
            'ph': self.ph,
            'dissolved_oxygen' : self.dissolved_oxygen
        }
    
class FoodControl(models.Model):
    id_food_control = models.AutoField(primary_key=True)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="food_controls")
    quantity = models.FloatField(help_text='En gramos')
    date_record = models.DateTimeField(auto_now_add=True)
    food_type = models.CharField(max_length=50, choices=[
        ('dry', 'Comida seca'),
        ('wet', 'Comida húmeda'),
        ('raw', 'Comida cruda'),
        ('live', 'Comida viva'),
        ('other', 'Otro')
    ], help_text='Tipo de comida proporcionada')
    brand = models.CharField(max_length=100, null=True)
    notes = models.TextField(null=True)
    
    def __str__(self):
        return f'Control de comida para {self.pet.name} - {self.daterecord.strftime('%Y-%m-%d %H:%M')}'
    
class LightControl(models.Model):
    id_light_control = models.AutoField(primary_key=True)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="light_controls")
    state = models.CharField(max_length=10, choices=[('on', 'Encendido'), ('off', 'Apagado')], help_text="Estado de la luz")
    intensity = models.FloatField(help_text="Intensidad de la luz en porcentaje (0-100%)")
    date_recorded = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Luz para {self.pet.name} - {self.state} - {self.intensity}% ({self.date_recorded.strftime('%Y-%m-%d %H:%M')})"

class MoodControl(models.Model):
    id_mood_control = models.AutoField(primary_key=True)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="mood_controls")
    mood = models.CharField(max_length=20, choices=[
        ('happy', 'Feliz'),
        ('sad', 'Triste'),
        ('anxious', 'Ansioso'),
        ('excited', 'Emocionado'),
        ('calm', 'Calmado'),
        ('aggressive', 'Agresivo'),
        ('sick', 'Enfermo'),
    ], help_text="Estado de ánimo de la mascota")
    notes = models.TextField(null=True, blank=True, help_text="Observaciones adicionales")
    date_recorded = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ánimo de {self.pet.name}: {self.get_mood_display()} ({self.date_recorded.strftime('%Y-%m-%d %H:%M')})"

class ActivityControl(models.Model):
    id_activity_control = models.AutoField(primary_key=True)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="activity_controls")
    activity_type = models.CharField(max_length=50, choices=[
        ('walk', 'Paseo'),
        ('run', 'Carrera'),
        ('play', 'Juego'),
        ('swim', 'Natación'),
        ('training', 'Entrenamiento'),
        ('other', 'Otro')
    ], help_text="Tipo de actividad realizada")
    duration = models.FloatField(help_text="Duración en minutos")
    distance = models.FloatField(null=True, blank=True, help_text="Distancia recorrida en kilómetros (opcional)")
    notes = models.TextField(null=True, blank=True, help_text="Observaciones adicionales")
    date_recorded = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Actividad de {self.pet.name}: {self.get_activity_type_display()} - {self.duration} min ({self.date_recorded.strftime('%Y-%m-%d')})"

class MedicalHistory(models.Model):
    id_medical_history = models.AutoField(primary_key=True)
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="medical_history")
    record_type = models.CharField(max_length=50, choices=[
        ('vaccine', 'Vacuna'),
        ('heat_cycle', 'Ciclo de celo'),
        ('neutering', 'Esterilización'),
        ('illness', 'Enfermedad'),
        ('treatment', 'Tratamiento médico'),
        ('other', 'Otro')
    ], help_text="Tipo de registro médico")
    description = models.TextField(help_text="Detalles del evento o procedimiento")
    date_recorded = models.DateField(help_text="Fecha del evento")
    veterinarian = models.CharField(max_length=100, null=True, blank=True, help_text="Nombre del veterinario (opcional)")
    clinic = models.CharField(max_length=150, null=True, blank=True, help_text="Nombre de la clínica (opcional)")
    notes = models.TextField(null=True, blank=True, help_text="Observaciones adicionales")

    def __str__(self):
        return f"Historial de {self.pet.name}: {self.get_record_type_display()} ({self.date_recorded})"
