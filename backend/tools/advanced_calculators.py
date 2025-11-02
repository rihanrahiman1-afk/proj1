from .base import CalculatorTool
from typing import Dict, Any
import math

# ADVANCED PHYSICS CALCULATORS

class LorentzFactorCalculatorTool(CalculatorTool):
    async def calculate(self, velocity: float, **kwargs) -> Any:
        c = 299792458  # speed of light
        if velocity >= c:
            return {"error": "Velocity must be less than speed of light"}
        lorentz = 1 / math.sqrt(1 - (velocity**2 / c**2))
        return {"lorentz_factor": lorentz, "velocity": velocity, "formula": "γ = 1/√(1-v²/c²)"}

class ProjectileMotionTool(CalculatorTool):
    async def calculate(self, initial_velocity: float, angle: float, **kwargs) -> Any:
        g = 9.81
        angle_rad = math.radians(angle)
        vx = initial_velocity * math.cos(angle_rad)
        vy = initial_velocity * math.sin(angle_rad)
        time_of_flight = (2 * vy) / g
        max_height = (vy**2) / (2 * g)
        range_distance = vx * time_of_flight
        return {
            "time_of_flight": round(time_of_flight, 2),
            "max_height": round(max_height, 2),
            "range": round(range_distance, 2),
            "unit": "seconds/meters"
        }

class CentrifugalForceCalculatorTool(CalculatorTool):
    async def calculate(self, mass: float, velocity: float, radius: float, **kwargs) -> Any:
        force = (mass * velocity**2) / radius if radius != 0 else 0
        return {"centrifugal_force": force, "unit": "Newtons", "formula": "F = mv²/r"}

class IdealGasLawCalculatorTool(CalculatorTool):
    async def calculate(self, pressure: float = None, volume: float = None, 
                       moles: float = None, temperature: float = None, **kwargs) -> Any:
        R = 8.314  # Gas constant
        if pressure is None:
            pressure = (moles * R * temperature) / volume if volume != 0 else 0
            return {"pressure": pressure, "unit": "Pascals", "formula": "PV = nRT"}
        elif volume is None:
            volume = (moles * R * temperature) / pressure if pressure != 0 else 0
            return {"volume": volume, "unit": "m³", "formula": "PV = nRT"}
        elif moles is None:
            moles = (pressure * volume) / (R * temperature) if temperature != 0 else 0
            return {"moles": moles, "unit": "mol", "formula": "PV = nRT"}
        elif temperature is None:
            temperature = (pressure * volume) / (moles * R) if moles != 0 else 0
            return {"temperature": temperature, "unit": "Kelvin", "formula": "PV = nRT"}

# CHEMISTRY CALCULATORS

class PHCalculatorTool(CalculatorTool):
    async def calculate(self, h_concentration: float, **kwargs) -> Any:
        ph = -math.log10(h_concentration) if h_concentration > 0 else 0
        if ph < 7:
            category = "Acidic"
        elif ph == 7:
            category = "Neutral"
        else:
            category = "Basic"
        return {"pH": round(ph, 2), "category": category, "formula": "pH = -log[H+]"}

class ConcentrationDilutionTool(CalculatorTool):
    async def calculate(self, c1: float, v1: float, c2: float = None, v2: float = None, **kwargs) -> Any:
        # C1V1 = C2V2
        if c2 is None:
            c2 = (c1 * v1) / v2 if v2 != 0 else 0
            return {"final_concentration": c2, "formula": "C1V1 = C2V2"}
        elif v2 is None:
            v2 = (c1 * v1) / c2 if c2 != 0 else 0
            return {"final_volume": v2, "formula": "C1V1 = C2V2"}

# ENGINEERING CALCULATORS

class BeamDeflectionCalculatorTool(CalculatorTool):
    async def calculate(self, load: float, length: float, elastic_modulus: float, 
                       moment_of_inertia: float, **kwargs) -> Any:
        # Simple beam deflection: δ = (F * L³) / (3 * E * I)
        deflection = (load * length**3) / (3 * elastic_modulus * moment_of_inertia)
        return {
            "deflection": deflection,
            "unit": "meters",
            "formula": "δ = (F×L³)/(3×E×I)"
        }

class HVACLoadCalculatorTool(CalculatorTool):
    async def calculate(self, area: float, ceiling_height: float, 
                       insulation_factor: float = 1.0, **kwargs) -> Any:
        # BTU = Area * Height * 20 * Insulation Factor
        btu = area * ceiling_height * 20 * insulation_factor
        tons = btu / 12000
        return {
            "btu_required": round(btu, 2),
            "tons": round(tons, 2),
            "unit": "BTU/hr"
        }

class ElectricalPowerCalculatorTool(CalculatorTool):
    async def calculate(self, voltage: float = None, current: float = None, 
                       power: float = None, **kwargs) -> Any:
        # P = V * I
        if power is None:
            power = voltage * current
            return {"power": power, "unit": "Watts", "formula": "P = V×I"}
        elif voltage is None:
            voltage = power / current if current != 0 else 0
            return {"voltage": voltage, "unit": "Volts", "formula": "V = P/I"}
        elif current is None:
            current = power / voltage if voltage != 0 else 0
            return {"current": current, "unit": "Amperes", "formula": "I = P/V"}

# ADVANCED MATH CALCULATORS

class MatrixCalculatorTool(CalculatorTool):
    async def calculate(self, operation: str, matrix_a: str, matrix_b: str = None, **kwargs) -> Any:
        # Simple 2x2 matrix operations
        # Format: "[[1,2],[3,4]]"
        import json
        a = json.loads(matrix_a)
        
        if operation == "determinant" and len(a) == 2 and len(a[0]) == 2:
            det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
            return {"determinant": det, "matrix": a}
        
        elif operation == "transpose":
            transposed = [[a[j][i] for j in range(len(a))] for i in range(len(a[0]))]
            return {"transposed": transposed}
        
        elif operation == "add" and matrix_b:
            b = json.loads(matrix_b)
            result = [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
            return {"result": result, "operation": "addition"}
        
        return {"error": "Unsupported operation or invalid matrix"}

class QuadraticSolverTool(CalculatorTool):
    async def calculate(self, a: float, b: float, c: float, **kwargs) -> Any:
        # ax² + bx + c = 0
        discriminant = b**2 - 4*a*c
        
        if discriminant > 0:
            x1 = (-b + math.sqrt(discriminant)) / (2*a)
            x2 = (-b - math.sqrt(discriminant)) / (2*a)
            return {
                "roots": [x1, x2],
                "type": "Two real roots",
                "discriminant": discriminant
            }
        elif discriminant == 0:
            x = -b / (2*a)
            return {
                "roots": [x],
                "type": "One real root",
                "discriminant": discriminant
            }
        else:
            real_part = -b / (2*a)
            imag_part = math.sqrt(abs(discriminant)) / (2*a)
            return {
                "roots": [f"{real_part} + {imag_part}i", f"{real_part} - {imag_part}i"],
                "type": "Complex roots",
                "discriminant": discriminant
            }

class StatisticsCalculatorTool(CalculatorTool):
    async def calculate(self, data: str, **kwargs) -> Any:
        # data format: "1,2,3,4,5"
        import json
        numbers = [float(x.strip()) for x in data.split(',')]
        
        mean = sum(numbers) / len(numbers)
        variance = sum((x - mean) ** 2 for x in numbers) / len(numbers)
        std_dev = math.sqrt(variance)
        sorted_data = sorted(numbers)
        n = len(sorted_data)
        median = sorted_data[n//2] if n % 2 != 0 else (sorted_data[n//2-1] + sorted_data[n//2]) / 2
        
        return {
            "mean": round(mean, 2),
            "median": round(median, 2),
            "std_dev": round(std_dev, 2),
            "variance": round(variance, 2),
            "min": min(numbers),
            "max": max(numbers),
            "count": len(numbers)
        }

# FINANCIAL CALCULATORS

class LoanCalculatorTool(CalculatorTool):
    async def calculate(self, principal: float, rate: float, years: int, **kwargs) -> Any:
        # Monthly payment calculation
        monthly_rate = rate / 100 / 12
        num_payments = years * 12
        
        if monthly_rate == 0:
            monthly_payment = principal / num_payments
        else:
            monthly_payment = principal * (monthly_rate * (1 + monthly_rate)**num_payments) / \
                            ((1 + monthly_rate)**num_payments - 1)
        
        total_paid = monthly_payment * num_payments
        total_interest = total_paid - principal
        
        return {
            "monthly_payment": round(monthly_payment, 2),
            "total_paid": round(total_paid, 2),
            "total_interest": round(total_interest, 2),
            "num_payments": num_payments
        }

class InvestmentCalculatorTool(CalculatorTool):
    async def calculate(self, principal: float, rate: float, years: int, 
                       compound_frequency: int = 12, **kwargs) -> Any:
        # Compound interest: A = P(1 + r/n)^(nt)
        amount = principal * (1 + rate/100/compound_frequency)**(compound_frequency * years)
        interest = amount - principal
        
        return {
            "future_value": round(amount, 2),
            "interest_earned": round(interest, 2),
            "principal": principal,
            "roi_percentage": round((interest/principal)*100, 2)
        }

class CurrencyConverterTool(CalculatorTool):
    async def calculate(self, amount: float, from_currency: str, to_currency: str, **kwargs) -> Any:
        # Mock exchange rates (in production, use live API)
        rates = {
            "USD": 1.0,
            "EUR": 0.85,
            "GBP": 0.73,
            "INR": 83.0,
            "JPY": 110.0,
            "CNY": 6.45,
            "AUD": 1.35,
            "CAD": 1.25
        }
        
        from_rate = rates.get(from_currency.upper(), 1.0)
        to_rate = rates.get(to_currency.upper(), 1.0)
        
        # Convert to USD first, then to target currency
        usd_amount = amount / from_rate
        converted = usd_amount * to_rate
        
        return {
            "converted_amount": round(converted, 2),
            "from": f"{amount} {from_currency}",
            "to": f"{round(converted, 2)} {to_currency}",
            "exchange_rate": round(to_rate / from_rate, 4)
        }