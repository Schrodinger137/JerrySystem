from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(Breed)
class AdminBreed(admin.ModelAdmin):
    list_display = ('id_breed', 'name')
    
@admin.register(Species)
class AdminSpecies(admin.ModelAdmin):
    list_display = ('id_species', 'name', 'breed')
    
@admin.register(Pet)
class AdminPet(admin.ModelAdmin):
    list_display = ('id_pet', 'name', 'species', 'owner')
    
@admin.register(WaterControl)
class AdminWaterControl(admin.ModelAdmin):
    list_display = ('id_water_control', 'pet', 'ph', 'temperature', 'turbidity', 'dissolved_oxygen', 'tds', 'conductivity', 'nitrites', 'nitrates')
    
@admin.register(FoodControl)
class AdminFoodControl(admin.ModelAdmin):
    list_display = ('id_food_control', 'pet', 'quantity', 'food_type', 'brand', 'notes')
    
@admin.register(LightControl)
class AdminLightControl(admin.ModelAdmin):
    list_display = ('id_light_control', 'pet', 'state', 'intensity', 'date_recorded')
    
@admin.register(MoodControl)
class MoodControlAdmin(admin.ModelAdmin):
    list_display = ('pet', 'mood', 'date_recorded')
    list_filter = ('mood', 'date_recorded')
    search_fields = ('pet__name', 'mood', 'notes')

@admin.register(ActivityControl)
class ActivityControlAdmin(admin.ModelAdmin):
    list_display = ('pet', 'activity_type', 'duration', 'date_recorded')
    list_filter = ('activity_type', 'date_recorded')
    search_fields = ('pet__name', 'activity_type', 'notes')

@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):
    list_display = ('pet', 'record_type', 'date_recorded', 'veterinarian', 'clinic')
    list_filter = ('record_type', 'date_recorded')
    search_fields = ('pet__name', 'record_type', 'veterinarian', 'clinic', 'description', 'notes')