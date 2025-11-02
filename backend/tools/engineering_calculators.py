"""Engineering & Physics Calculator Tools"""
from .base import BaseTool
import math

class ElectricalResistanceCalculatorTool(BaseTool):
    """Calculate electrical resistance in series/parallel"""
    
    async def execute(self, **params):
        import json
        resistances_param = params.get('resistances', [])
        
        # Handle JSON string input
        if isinstance(resistances_param, str):
            try:
                resistances = json.loads(resistances_param)
            except:
                resistances = []
        else:
            resistances = resistances_param
            
        connection = params.get('connection', 'series')  # series or parallel
        
        if not resistances:
            return {"error": "No resistances provided"}
        
        if connection == 'series':
            total = sum(resistances)
            return {
                "total_resistance": round(total, 2),
                "connection": "series",
                "individual_resistances": resistances
            }
        else:  # parallel
            reciprocal_sum = sum(1/r for r in resistances if r != 0)
            total = 1 / reciprocal_sum if reciprocal_sum != 0 else 0
            return {
                "total_resistance": round(total, 2),
                "connection": "parallel",
                "individual_resistances": resistances
            }

class CapacitorCalculatorTool(BaseTool):
    """Calculate capacitor charge, energy, and time constants"""
    
    async def execute(self, **params):
        capacitance = float(params.get('capacitance', 0))  # Farads
        voltage = float(params.get('voltage', 0))  # Volts
        resistance = float(params.get('resistance', 0))  # Ohms (for RC circuit)
        
        # Charge Q = C * V
        charge = capacitance * voltage
        
        # Energy E = 0.5 * C * V^2
        energy = 0.5 * capacitance * (voltage ** 2)
        
        # Time constant τ = R * C
        time_constant = resistance * capacitance if resistance > 0 else 0
        
        return {
            "charge_coulombs": round(charge, 6),
            "energy_joules": round(energy, 6),
            "time_constant_seconds": round(time_constant, 6),
            "capacitance": capacitance,
            "voltage": voltage
        }

class InductorCalculatorTool(BaseTool):
    """Calculate inductor energy and reactance"""
    
    async def execute(self, **params):
        inductance = float(params.get('inductance', 0))  # Henries
        current = float(params.get('current', 0))  # Amperes
        frequency = float(params.get('frequency', 0))  # Hertz
        
        # Energy E = 0.5 * L * I^2
        energy = 0.5 * inductance * (current ** 2)
        
        # Inductive reactance XL = 2πfL
        reactance = 2 * math.pi * frequency * inductance if frequency > 0 else 0
        
        return {
            "energy_joules": round(energy, 6),
            "inductive_reactance_ohms": round(reactance, 2),
            "inductance": inductance,
            "current": current,
            "frequency": frequency
        }

class TransformerCalculatorTool(BaseTool):
    """Calculate transformer turns ratio and voltages"""
    
    async def execute(self, **params):
        primary_voltage = float(params.get('primary_voltage', 0))
        secondary_voltage = float(params.get('secondary_voltage', 0))
        primary_turns = int(params.get('primary_turns', 0))
        secondary_turns = int(params.get('secondary_turns', 0))
        primary_current = float(params.get('primary_current', 0))
        
        # Turns ratio
        if primary_turns > 0 and secondary_turns > 0:
            turns_ratio = secondary_turns / primary_turns
        elif primary_voltage > 0 and secondary_voltage > 0:
            turns_ratio = secondary_voltage / primary_voltage
        else:
            turns_ratio = 1
        
        # Calculate missing values
        if primary_voltage and not secondary_voltage:
            secondary_voltage = primary_voltage * turns_ratio
        elif secondary_voltage and not primary_voltage:
            primary_voltage = secondary_voltage / turns_ratio
        
        # Current relationship (assuming ideal transformer)
        if primary_current > 0:
            secondary_current = primary_current / turns_ratio if turns_ratio > 0 else 0
        else:
            secondary_current = 0
        
        return {
            "turns_ratio": round(turns_ratio, 4),
            "primary_voltage": round(primary_voltage, 2),
            "secondary_voltage": round(secondary_voltage, 2),
            "primary_current": round(primary_current, 2),
            "secondary_current": round(secondary_current, 2)
        }

class ThermodynamicsCalculatorTool(BaseTool):
    """Calculate heat transfer and thermal properties"""
    
    async def execute(self, **params):
        calculation_type = params.get('type', 'heat_transfer')
        
        if calculation_type == 'heat_transfer':
            mass = float(params.get('mass', 0))  # kg
            specific_heat = float(params.get('specific_heat', 4186))  # J/(kg·K), water by default
            temp_change = float(params.get('temp_change', 0))  # K or °C
            
            # Q = m * c * ΔT
            heat = mass * specific_heat * temp_change
            
            return {
                "heat_joules": round(heat, 2),
                "heat_kilojoules": round(heat / 1000, 2),
                "heat_calories": round(heat / 4.184, 2),
                "mass": mass,
                "temp_change": temp_change
            }
        
        elif calculation_type == 'thermal_expansion':
            original_length = float(params.get('original_length', 0))  # meters
            coefficient = float(params.get('coefficient', 12e-6))  # 1/K, steel by default
            temp_change = float(params.get('temp_change', 0))  # K
            
            # ΔL = α * L0 * ΔT
            length_change = coefficient * original_length * temp_change
            final_length = original_length + length_change
            
            return {
                "length_change_meters": round(length_change, 6),
                "final_length_meters": round(final_length, 6),
                "original_length": original_length,
                "temp_change": temp_change
            }

class FluidMechanicsCalculatorTool(BaseTool):
    """Calculate fluid flow properties"""
    
    async def execute(self, **params):
        calculation_type = params.get('type', 'flow_rate')
        
        if calculation_type == 'flow_rate':
            velocity = float(params.get('velocity', 0))  # m/s
            area = float(params.get('area', 0))  # m²
            
            # Q = v * A
            flow_rate = velocity * area
            
            return {
                "flow_rate_m3_per_s": round(flow_rate, 4),
                "flow_rate_liters_per_s": round(flow_rate * 1000, 2),
                "velocity": velocity,
                "area": area
            }
        
        elif calculation_type == 'reynolds_number':
            velocity = float(params.get('velocity', 0))  # m/s
            diameter = float(params.get('diameter', 0))  # m
            density = float(params.get('density', 1000))  # kg/m³, water by default
            viscosity = float(params.get('viscosity', 0.001))  # Pa·s, water by default
            
            # Re = (ρ * v * D) / μ
            if viscosity > 0:
                reynolds = (density * velocity * diameter) / viscosity
                
                if reynolds < 2300:
                    flow_type = "Laminar"
                elif reynolds < 4000:
                    flow_type = "Transitional"
                else:
                    flow_type = "Turbulent"
            else:
                reynolds = 0
                flow_type = "Unknown"
            
            return {
                "reynolds_number": round(reynolds, 0),
                "flow_type": flow_type,
                "velocity": velocity,
                "diameter": diameter
            }
        
        elif calculation_type == 'bernoulli':
            pressure = float(params.get('pressure', 0))  # Pa
            velocity = float(params.get('velocity', 0))  # m/s
            height = float(params.get('height', 0))  # m
            density = float(params.get('density', 1000))  # kg/m³
            g = 9.81  # m/s²
            
            # Total energy per unit volume: P + 0.5ρv² + ρgh
            dynamic_pressure = 0.5 * density * (velocity ** 2)
            hydrostatic_pressure = density * g * height
            total_pressure = pressure + dynamic_pressure + hydrostatic_pressure
            
            return {
                "static_pressure_pa": round(pressure, 2),
                "dynamic_pressure_pa": round(dynamic_pressure, 2),
                "hydrostatic_pressure_pa": round(hydrostatic_pressure, 2),
                "total_pressure_pa": round(total_pressure, 2)
            }

class MaterialPropertiesCalculatorTool(BaseTool):
    """Calculate material stress, strain, and elastic properties"""
    
    async def execute(self, **params):
        calculation_type = params.get('type', 'stress')
        
        if calculation_type == 'stress':
            force = float(params.get('force', 0))  # Newtons
            area = float(params.get('area', 0))  # m²
            
            if area == 0:
                return {"error": "Area cannot be zero"}
            
            stress = force / area
            
            return {
                "stress_pa": round(stress, 2),
                "stress_mpa": round(stress / 1e6, 2),
                "force": force,
                "area": area
            }
        
        elif calculation_type == 'strain':
            original_length = float(params.get('original_length', 0))  # m
            final_length = float(params.get('final_length', 0))  # m
            
            if original_length == 0:
                return {"error": "Original length cannot be zero"}
            
            strain = (final_length - original_length) / original_length
            
            return {
                "strain": round(strain, 6),
                "strain_percent": round(strain * 100, 4),
                "length_change": round(final_length - original_length, 6)
            }
        
        elif calculation_type == 'elastic_modulus':
            stress = float(params.get('stress', 0))  # Pa
            strain = float(params.get('strain', 0))
            
            if strain == 0:
                return {"error": "Strain cannot be zero"}
            
            modulus = stress / strain
            
            return {
                "elastic_modulus_pa": round(modulus, 2),
                "elastic_modulus_gpa": round(modulus / 1e9, 2),
                "stress": stress,
                "strain": strain
            }

class OpticCalculatorTool(BaseTool):
    """Calculate optical properties and lens equations"""
    
    async def execute(self, **params):
        calculation_type = params.get('type', 'thin_lens')
        
        if calculation_type == 'thin_lens':
            focal_length = float(params.get('focal_length', 0))  # m
            object_distance = float(params.get('object_distance', 0))  # m
            
            if focal_length == 0 or object_distance == 0:
                return {"error": "Focal length and object distance cannot be zero"}
            
            # 1/f = 1/do + 1/di
            image_distance = 1 / ((1 / focal_length) - (1 / object_distance))
            
            # Magnification m = -di/do
            magnification = -image_distance / object_distance
            
            image_type = "Real" if image_distance > 0 else "Virtual"
            orientation = "Inverted" if magnification < 0 else "Upright"
            
            return {
                "image_distance": round(image_distance, 4),
                "magnification": round(magnification, 2),
                "image_type": image_type,
                "orientation": orientation,
                "focal_length": focal_length
            }
        
        elif calculation_type == 'snells_law':
            n1 = float(params.get('n1', 1.0))  # refractive index 1
            n2 = float(params.get('n2', 1.5))  # refractive index 2
            incident_angle = float(params.get('incident_angle', 0))  # degrees
            
            incident_rad = math.radians(incident_angle)
            
            # n1 * sin(θ1) = n2 * sin(θ2)
            sin_refracted = (n1 * math.sin(incident_rad)) / n2
            
            if abs(sin_refracted) > 1:
                return {
                    "total_internal_reflection": True,
                    "critical_angle": round(math.degrees(math.asin(n2/n1)), 2) if n1 > n2 else None,
                    "incident_angle": incident_angle
                }
            
            refracted_angle = math.degrees(math.asin(sin_refracted))
            
            return {
                "refracted_angle": round(refracted_angle, 2),
                "incident_angle": incident_angle,
                "n1": n1,
                "n2": n2,
                "total_internal_reflection": False
            }
