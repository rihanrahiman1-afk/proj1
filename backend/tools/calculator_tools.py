from .base import CalculatorTool
from typing import Dict, Any
import math

class ScientificCalculatorTool(CalculatorTool):
    async def calculate(self, expression: str, **kwargs) -> Any:
        # Safe evaluation
        allowed_chars = set("0123456789+-*/().^ ")
        if not all(c in allowed_chars for c in expression):
            raise ValueError("Invalid expression")
        
        result = eval(expression.replace("^", "**"))
        return result

class ForceCalculatorTool(CalculatorTool):
    async def calculate(self, mass: float, acceleration: float, **kwargs) -> Any:
        # F = ma
        force = mass * acceleration
        return {"force": force, "unit": "Newtons", "formula": "F = ma"}

class VelocityCalculatorTool(CalculatorTool):
    async def calculate(self, distance: float, time: float, **kwargs) -> Any:
        # v = d/t
        velocity = distance / time if time != 0 else 0
        return {"velocity": velocity, "unit": "m/s", "formula": "v = d/t"}

class EnergyCalculatorTool(CalculatorTool):
    async def calculate(self, mass: float, velocity: float, **kwargs) -> Any:
        # KE = 0.5 * m * v^2
        energy = 0.5 * mass * velocity ** 2
        return {"kinetic_energy": energy, "unit": "Joules", "formula": "KE = 0.5mv²"}

class MomentumCalculatorTool(CalculatorTool):
    async def calculate(self, mass: float, velocity: float, **kwargs) -> Any:
        # p = mv
        momentum = mass * velocity
        return {"momentum": momentum, "unit": "kg·m/s", "formula": "p = mv"}

class WavelengthCalculatorTool(CalculatorTool):
    async def calculate(self, frequency: float, **kwargs) -> Any:
        # λ = c/f (speed of light / frequency)
        c = 299792458  # m/s
        wavelength = c / frequency if frequency != 0 else 0
        return {"wavelength": wavelength, "unit": "meters", "formula": "λ = c/f"}

class OhmsLawCalculatorTool(CalculatorTool):
    async def calculate(self, voltage: float = None, current: float = None, resistance: float = None, **kwargs) -> Any:
        # V = IR
        if voltage is None and current and resistance:
            voltage = current * resistance
            return {"voltage": voltage, "unit": "Volts", "formula": "V = IR"}
        elif current is None and voltage and resistance:
            current = voltage / resistance if resistance != 0 else 0
            return {"current": current, "unit": "Amperes", "formula": "I = V/R"}
        elif resistance is None and voltage and current:
            resistance = voltage / current if current != 0 else 0
            return {"resistance": resistance, "unit": "Ohms", "formula": "R = V/I"}
        else:
            raise ValueError("Provide exactly 2 of 3 values: voltage, current, resistance")

class MolarityCalculatorTool(CalculatorTool):
    async def calculate(self, moles: float, volume: float, **kwargs) -> Any:
        # M = n/V
        molarity = moles / volume if volume != 0 else 0
        return {"molarity": molarity, "unit": "mol/L", "formula": "M = n/V"}

class BMICalculatorTool(CalculatorTool):
    async def calculate(self, weight, height, **kwargs) -> Any:
        # Convert string inputs to float
        weight = float(weight) if isinstance(weight, str) else weight
        height = float(height) if isinstance(height, str) else height
        
        # Convert height from cm to m if it's > 3 (assuming cm input)
        if height > 3:
            height = height / 100
        
        # BMI = weight(kg) / height(m)^2
        bmi = weight / (height ** 2) if height != 0 else 0
        
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
        elif 25 <= bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"
        
        return {"bmi": round(bmi, 2), "category": category, "formula": "BMI = kg/m²"}

class CalorieCalculatorTool(CalculatorTool):
    async def calculate(self, weight: float, height: float, age: int, gender: str, activity_level: str = "moderate", **kwargs) -> Any:
        # BMR calculation using Mifflin-St Jeor Equation
        if gender.lower() == "male":
            bmr = 10 * weight + 6.25 * height - 5 * age + 5
        else:
            bmr = 10 * weight + 6.25 * height - 5 * age - 161
        
        # Activity multipliers
        multipliers = {
            "sedentary": 1.2,
            "light": 1.375,
            "moderate": 1.55,
            "active": 1.725,
            "very_active": 1.9
        }
        
        tdee = bmr * multipliers.get(activity_level, 1.55)
        
        return {
            "bmr": round(bmr, 2),
            "tdee": round(tdee, 2),
            "unit": "calories/day",
            "activity_level": activity_level
        }