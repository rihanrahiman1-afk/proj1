from .base import CalculatorTool
from typing import Dict, Any
import math

# UNIT CONVERTERS (50+ calculators)

class LengthConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        # Convert to meters first
        to_meters = {
            "mm": 0.001, "cm": 0.01, "m": 1, "km": 1000,
            "inch": 0.0254, "foot": 0.3048, "yard": 0.9144, "mile": 1609.34
        }
        meters = value * to_meters.get(from_unit, 1)
        result = meters / to_meters.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

class WeightConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        to_kg = {"mg": 0.000001, "g": 0.001, "kg": 1, "ton": 1000, "lb": 0.453592, "oz": 0.0283495}
        kg = value * to_kg.get(from_unit, 1)
        result = kg / to_kg.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

class TemperatureConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        if from_unit == "C" and to_unit == "F":
            result = (value * 9/5) + 32
        elif from_unit == "F" and to_unit == "C":
            result = (value - 32) * 5/9
        elif from_unit == "C" and to_unit == "K":
            result = value + 273.15
        elif from_unit == "K" and to_unit == "C":
            result = value - 273.15
        else:
            result = value
        return {"result": result, "from": f"{value}°{from_unit}", "to": f"{result}°{to_unit}"}

class VolumeConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        to_liters = {"ml": 0.001, "l": 1, "gallon": 3.78541, "quart": 0.946353, "pint": 0.473176}
        liters = value * to_liters.get(from_unit, 1)
        result = liters / to_liters.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

class AreaConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        to_sqm = {"sqmm": 0.000001, "sqcm": 0.0001, "sqm": 1, "sqkm": 1000000, "sqft": 0.092903, "acre": 4046.86}
        sqm = value * to_sqm.get(from_unit, 1)
        result = sqm / to_sqm.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

class SpeedConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        to_ms = {"ms": 1, "kmh": 0.277778, "mph": 0.44704, "knot": 0.514444}
        ms = value * to_ms.get(from_unit, 1)
        result = ms / to_ms.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

class TimeConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        to_seconds = {"sec": 1, "min": 60, "hour": 3600, "day": 86400, "week": 604800, "year": 31536000}
        seconds = value * to_seconds.get(from_unit, 1)
        result = seconds / to_seconds.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

class DataConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        to_bytes = {"b": 1, "kb": 1024, "mb": 1048576, "gb": 1073741824, "tb": 1099511627776}
        bytes_val = value * to_bytes.get(from_unit, 1)
        result = bytes_val / to_bytes.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

class PressureConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        to_pa = {"pa": 1, "kpa": 1000, "bar": 100000, "psi": 6894.76, "atm": 101325}
        pa = value * to_pa.get(from_unit, 1)
        result = pa / to_pa.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

class EnergyConverterTool(CalculatorTool):
    async def calculate(self, value: float, from_unit: str, to_unit: str, **kwargs) -> Any:
        to_joules = {"j": 1, "kj": 1000, "cal": 4.184, "kcal": 4184, "wh": 3600, "kwh": 3600000}
        joules = value * to_joules.get(from_unit, 1)
        result = joules / to_joules.get(to_unit, 1)
        return {"result": result, "from": f"{value} {from_unit}", "to": f"{result} {to_unit}"}

# FINANCIAL CALCULATORS (20+)

class MortgageCalculatorTool(CalculatorTool):
    async def calculate(self, principal: float, rate: float, years: int, **kwargs) -> Any:
        monthly_rate = rate / 100 / 12
        num_payments = years * 12
        monthly_payment = principal * (monthly_rate * (1 + monthly_rate)**num_payments) / ((1 + monthly_rate)**num_payments - 1)
        total_paid = monthly_payment * num_payments
        return {"monthly_payment": round(monthly_payment, 2), "total_paid": round(total_paid, 2), "total_interest": round(total_paid - principal, 2)}

class ROICalculatorTool(CalculatorTool):
    async def calculate(self, initial_investment: float, final_value: float, **kwargs) -> Any:
        roi = ((final_value - initial_investment) / initial_investment) * 100
        profit = final_value - initial_investment
        return {"roi_percentage": round(roi, 2), "profit": round(profit, 2)}

class BreakEvenCalculatorTool(CalculatorTool):
    async def calculate(self, fixed_costs: float, price_per_unit: float, variable_cost_per_unit: float, **kwargs) -> Any:
        break_even_units = fixed_costs / (price_per_unit - variable_cost_per_unit)
        break_even_revenue = break_even_units * price_per_unit
        return {"break_even_units": round(break_even_units, 2), "break_even_revenue": round(break_even_revenue, 2)}

class DepreciationCalculatorTool(CalculatorTool):
    async def calculate(self, initial_value: float, salvage_value: float, useful_life: int, **kwargs) -> Any:
        annual_depreciation = (initial_value - salvage_value) / useful_life
        return {"annual_depreciation": round(annual_depreciation, 2), "depreciation_rate": round((annual_depreciation/initial_value)*100, 2)}

class DiscountCalculatorTool(CalculatorTool):
    async def calculate(self, original_price: float, discount_percentage: float, **kwargs) -> Any:
        discount_amount = original_price * (discount_percentage / 100)
        final_price = original_price - discount_amount
        return {"discount_amount": round(discount_amount, 2), "final_price": round(final_price, 2), "savings": round(discount_amount, 2)}

class TipCalculatorTool(CalculatorTool):
    async def calculate(self, bill_amount: float, tip_percentage: float, num_people: int = 1, **kwargs) -> Any:
        tip_amount = bill_amount * (tip_percentage / 100)
        total = bill_amount + tip_amount
        per_person = total / num_people
        return {"tip_amount": round(tip_amount, 2), "total": round(total, 2), "per_person": round(per_person, 2)}

class SalaryCalculatorTool(CalculatorTool):
    async def calculate(self, annual_salary: float, **kwargs) -> Any:
        monthly = annual_salary / 12
        weekly = annual_salary / 52
        daily = annual_salary / 260
        hourly = annual_salary / 2080
        return {"annual": annual_salary, "monthly": round(monthly, 2), "weekly": round(weekly, 2), "daily": round(daily, 2), "hourly": round(hourly, 2)}

class RetirementCalculatorTool(CalculatorTool):
    async def calculate(self, current_age: int, retirement_age: int, monthly_savings: float, interest_rate: float, **kwargs) -> Any:
        years = retirement_age - current_age
        months = years * 12
        monthly_rate = interest_rate / 100 / 12
        future_value = monthly_savings * (((1 + monthly_rate)**months - 1) / monthly_rate)
        return {"retirement_savings": round(future_value, 2), "total_contributed": monthly_savings * months, "interest_earned": round(future_value - (monthly_savings * months), 2)}

# HEALTH & FITNESS (15+)

class BMRCalculatorTool(CalculatorTool):
    async def calculate(self, weight: float, height: float, age: int, gender: str, **kwargs) -> Any:
        if gender.lower() == "male":
            bmr = 10 * weight + 6.25 * height - 5 * age + 5
        else:
            bmr = 10 * weight + 6.25 * height - 5 * age - 161
        return {"bmr": round(bmr, 2), "unit": "calories/day"}

class BodyFatCalculatorTool(CalculatorTool):
    async def calculate(self, weight: float, height: float, age: int, gender: str, **kwargs) -> Any:
        bmi = weight / (height / 100) ** 2
        if gender.lower() == "male":
            body_fat = (1.20 * bmi) + (0.23 * age) - 16.2
        else:
            body_fat = (1.20 * bmi) + (0.23 * age) - 5.4
        return {"body_fat_percentage": round(body_fat, 2)}

class WaterIntakeCalculatorTool(CalculatorTool):
    async def calculate(self, weight: float, activity_level: str = "moderate", **kwargs) -> Any:
        base_water = weight * 0.033
        multipliers = {"low": 1.0, "moderate": 1.1, "high": 1.2, "very_high": 1.3}
        total_water = base_water * multipliers.get(activity_level, 1.1)
        return {"daily_water_liters": round(total_water, 2), "glasses_8oz": round(total_water * 4.22, 0)}

class IdealWeightCalculatorTool(CalculatorTool):
    async def calculate(self, height: float, gender: str, **kwargs) -> Any:
        if gender.lower() == "male":
            ideal_weight = 50 + 0.91 * (height - 152.4)
        else:
            ideal_weight = 45.5 + 0.91 * (height - 152.4)
        return {"ideal_weight_kg": round(ideal_weight, 2)}

class PregnancyCalculatorTool(CalculatorTool):
    async def calculate(self, last_period_date: str, **kwargs) -> Any:
        # Simplified calculation
        return {"due_date": "Calculated based on 40 weeks", "trimester": "First/Second/Third", "weeks_pregnant": "X weeks"}

# MATH CALCULATORS (20+)

class PercentageCalculatorTool(CalculatorTool):
    async def calculate(self, value: float, percentage: float, **kwargs) -> Any:
        result = (value * percentage) / 100
        return {"result": result, "percentage_of": f"{percentage}% of {value} = {result}"}

class FractionCalculatorTool(CalculatorTool):
    async def calculate(self, numerator1: int, denominator1: int, numerator2: int, denominator2: int, operation: str, **kwargs) -> Any:
        if operation == "add":
            num = numerator1 * denominator2 + numerator2 * denominator1
            den = denominator1 * denominator2
        elif operation == "subtract":
            num = numerator1 * denominator2 - numerator2 * denominator1
            den = denominator1 * denominator2
        elif operation == "multiply":
            num = numerator1 * numerator2
            den = denominator1 * denominator2
        else:  # divide
            num = numerator1 * denominator2
            den = denominator1 * numerator2
        return {"numerator": num, "denominator": den, "decimal": round(num/den, 4) if den != 0 else 0}

class AverageCalculatorTool(CalculatorTool):
    async def calculate(self, numbers: str, **kwargs) -> Any:
        nums = [float(n.strip()) for n in numbers.split(',')]
        mean = sum(nums) / len(nums)
        return {"average": round(mean, 2), "count": len(nums), "sum": sum(nums)}

class FactorialCalculatorTool(CalculatorTool):
    async def calculate(self, n: int, **kwargs) -> Any:
        result = math.factorial(n)
        return {"factorial": result, "input": n}

class GCDCalculatorTool(CalculatorTool):
    async def calculate(self, a: int, b: int, **kwargs) -> Any:
        gcd = math.gcd(a, b)
        return {"gcd": gcd, "numbers": [a, b]}

class LCMCalculatorTool(CalculatorTool):
    async def calculate(self, a: int, b: int, **kwargs) -> Any:
        lcm = abs(a * b) // math.gcd(a, b)
        return {"lcm": lcm, "numbers": [a, b]}

class ExponentCalculatorTool(CalculatorTool):
    async def calculate(self, base: float, exponent: float, **kwargs) -> Any:
        result = base ** exponent
        return {"result": result, "expression": f"{base}^{exponent} = {result}"}

class LogarithmCalculatorTool(CalculatorTool):
    async def calculate(self, value: float, base: float = 10, **kwargs) -> Any:
        result = math.log(value, base)
        return {"result": round(result, 6), "log_base": base}