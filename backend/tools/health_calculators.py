"""Health Calculator Tools"""
from .base import BaseTool
import math
from datetime import datetime, timedelta

class BMRCalculatorTool(BaseTool):
    """Calculate Basal Metabolic Rate"""
    
    async def execute(self, **params):
        weight = float(params.get('weight', 0))  # kg
        height = float(params.get('height', 0))  # cm
        age = int(params.get('age', 0))
        gender = params.get('gender', 'male').lower()
        
        # Mifflin-St Jeor Equation
        if gender == 'male':
            bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
        else:
            bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161
        
        # Activity level multipliers
        activity_levels = {
            'sedentary': 1.2,
            'light': 1.375,
            'moderate': 1.55,
            'active': 1.725,
            'very_active': 1.9
        }
        
        maintenance_calories = {}
        for level, multiplier in activity_levels.items():
            maintenance_calories[level] = round(bmr * multiplier, 0)
        
        return {
            "bmr": round(bmr, 0),
            "maintenance_calories": maintenance_calories,
            "weight": weight,
            "height": height,
            "age": age
        }

class BodyFatCalculatorTool(BaseTool):
    """Calculate body fat percentage using Navy method"""
    
    async def execute(self, **params):
        gender = params.get('gender', 'male').lower()
        height = float(params.get('height', 0))  # cm
        waist = float(params.get('waist', 0))  # cm
        neck = float(params.get('neck', 0))  # cm
        hip = float(params.get('hip', 0)) if gender == 'female' else 0  # cm
        
        if gender == 'male':
            body_fat = 495 / (1.0324 - 0.19077 * math.log10(waist - neck) + 0.15456 * math.log10(height)) - 450
        else:
            body_fat = 495 / (1.29579 - 0.35004 * math.log10(waist + hip - neck) + 0.22100 * math.log10(height)) - 450
        
        # Categories
        if gender == 'male':
            if body_fat < 6:
                category = "Essential Fat"
            elif body_fat < 14:
                category = "Athletes"
            elif body_fat < 18:
                category = "Fitness"
            elif body_fat < 25:
                category = "Average"
            else:
                category = "Obese"
        else:
            if body_fat < 14:
                category = "Essential Fat"
            elif body_fat < 21:
                category = "Athletes"
            elif body_fat < 25:
                category = "Fitness"
            elif body_fat < 32:
                category = "Average"
            else:
                category = "Obese"
        
        return {
            "body_fat_percentage": round(body_fat, 1),
            "category": category,
            "gender": gender
        }

class IdealWeightCalculatorTool(BaseTool):
    """Calculate ideal weight"""
    
    async def execute(self, **params):
        height = float(params.get('height', 0))  # cm
        gender = params.get('gender', 'male').lower()
        
        # Convert cm to inches for calculation
        inches = height / 2.54
        
        # Devine formula
        if gender == 'male':
            ideal_weight = 50 + 2.3 * (inches - 60)
        else:
            ideal_weight = 45.5 + 2.3 * (inches - 60)
        
        # Robinson formula
        if gender == 'male':
            robinson = 52 + 1.9 * (inches - 60)
        else:
            robinson = 49 + 1.7 * (inches - 60)
        
        # Miller formula
        if gender == 'male':
            miller = 56.2 + 1.41 * (inches - 60)
        else:
            miller = 53.1 + 1.36 * (inches - 60)
        
        average = (ideal_weight + robinson + miller) / 3
        
        return {
            "ideal_weight_kg": round(average, 1),
            "ideal_weight_lbs": round(average * 2.20462, 1),
            "height_cm": height,
            "range_min": round(average * 0.9, 1),
            "range_max": round(average * 1.1, 1)
        }

class WaterIntakeCalculatorTool(BaseTool):
    """Calculate daily water intake"""
    
    async def execute(self, **params):
        weight = float(params.get('weight', 0))  # kg
        activity_level = params.get('activity_level', 'moderate')
        
        # Base calculation: 33ml per kg
        base_intake = weight * 33
        
        # Activity multipliers
        multipliers = {
            'sedentary': 1.0,
            'light': 1.1,
            'moderate': 1.2,
            'active': 1.3,
            'very_active': 1.4
        }
        
        daily_intake = base_intake * multipliers.get(activity_level, 1.0)
        
        return {
            "daily_intake_ml": round(daily_intake, 0),
            "daily_intake_liters": round(daily_intake / 1000, 2),
            "daily_intake_cups": round(daily_intake / 240, 1),
            "weight_kg": weight
        }

class PregnancyDueDateCalculatorTool(BaseTool):
    """Calculate pregnancy due date"""
    
    async def execute(self, **params):
        last_period = params.get('last_period', '')  # YYYY-MM-DD
        
        try:
            lmp = datetime.strptime(last_period, '%Y-%m-%d')
            due_date = lmp + timedelta(days=280)  # 40 weeks
            
            today = datetime.now()
            weeks_pregnant = (today - lmp).days // 7
            days_remaining = (due_date - today).days
            
            return {
                "due_date": due_date.strftime('%Y-%m-%d'),
                "weeks_pregnant": max(0, weeks_pregnant),
                "days_remaining": max(0, days_remaining),
                "trimester": 1 if weeks_pregnant < 13 else (2 if weeks_pregnant < 27 else 3),
                "conception_date": (lmp + timedelta(days=14)).strftime('%Y-%m-%d')
            }
        except:
            return {"error": "Invalid date format. Use YYYY-MM-DD"}

class OvulationCalculatorTool(BaseTool):
    """Calculate ovulation and fertile window"""
    
    async def execute(self, **params):
        last_period = params.get('last_period', '')  # YYYY-MM-DD
        cycle_length = int(params.get('cycle_length', 28))  # days
        
        try:
            lmp = datetime.strptime(last_period, '%Y-%m-%d')
            
            # Ovulation typically occurs 14 days before next period
            ovulation_date = lmp + timedelta(days=cycle_length - 14)
            
            # Fertile window: 5 days before ovulation to 1 day after
            fertile_start = ovulation_date - timedelta(days=5)
            fertile_end = ovulation_date + timedelta(days=1)
            
            next_period = lmp + timedelta(days=cycle_length)
            
            return {
                "ovulation_date": ovulation_date.strftime('%Y-%m-%d'),
                "fertile_window_start": fertile_start.strftime('%Y-%m-%d'),
                "fertile_window_end": fertile_end.strftime('%Y-%m-%d'),
                "next_period": next_period.strftime('%Y-%m-%d'),
                "cycle_length": cycle_length
            }
        except:
            return {"error": "Invalid date format. Use YYYY-MM-DD"}

class BloodAlcoholCalculatorTool(BaseTool):
    """Calculate Blood Alcohol Content"""
    
    async def execute(self, **params):
        weight = float(params.get('weight', 0))  # kg
        gender = params.get('gender', 'male').lower()
        drinks = int(params.get('drinks', 0))
        hours = float(params.get('hours', 1))
        drink_size = float(params.get('drink_size', 14))  # grams of alcohol per drink
        
        # Widmark formula
        r = 0.68 if gender == 'male' else 0.55  # distribution ratio
        
        bac = (drink_size * drinks) / (weight * 1000 * r) * 100
        
        # Subtract metabolism rate (0.015% per hour)
        bac -= 0.015 * hours
        bac = max(0, bac)
        
        if bac < 0.02:
            status = "Sober"
        elif bac < 0.05:
            status = "Slightly Impaired"
        elif bac < 0.08:
            status = "Impaired"
        elif bac < 0.15:
            status = "Very Impaired"
        else:
            status = "Severely Impaired"
        
        return {
            "bac_percentage": round(bac, 3),
            "status": status,
            "safe_to_drive": bac < 0.05,
            "warning": "This is an estimate only. Do not drive if you have consumed alcohol."
        }

class SleepCalculatorTool(BaseTool):
    """Calculate optimal sleep/wake times"""
    
    async def execute(self, **params):
        wake_time = params.get('wake_time', '07:00')  # HH:MM
        
        try:
            wake = datetime.strptime(wake_time, '%H:%M')
            
            # Sleep cycles are typically 90 minutes
            # Most adults need 4-6 cycles (6-9 hours)
            bedtimes = []
            
            for cycles in [6, 5, 4]:  # 6, 5, 4 cycles
                sleep_duration = cycles * 90  # minutes
                bedtime = wake - timedelta(minutes=sleep_duration + 15)  # +15 min to fall asleep
                
                bedtimes.append({
                    "cycles": cycles,
                    "hours": sleep_duration / 60,
                    "bedtime": bedtime.strftime('%H:%M')
                })
            
            return {
                "wake_time": wake_time,
                "recommended_bedtimes": bedtimes,
                "note": "Based on 90-minute sleep cycles"
            }
        except:
            return {"error": "Invalid time format. Use HH:MM"}
