"""Chemistry Calculator Tools"""
from .base import BaseTool
import math

class MolecularWeightCalculatorTool(BaseTool):
    """Calculate molecular weight from chemical formula"""
    
    def __init__(self, **config):
        super().__init__(**config)
        self.atomic_weights = {
            'H': 1.008, 'He': 4.003, 'Li': 6.941, 'Be': 9.012, 'B': 10.811,
            'C': 12.011, 'N': 14.007, 'O': 15.999, 'F': 18.998, 'Ne': 20.180,
            'Na': 22.990, 'Mg': 24.305, 'Al': 26.982, 'Si': 28.086, 'P': 30.974,
            'S': 32.065, 'Cl': 35.453, 'Ar': 39.948, 'K': 39.098, 'Ca': 40.078,
            'Fe': 55.845, 'Cu': 63.546, 'Zn': 65.38, 'Ag': 107.868, 'Au': 196.967
        }
    
    async def execute(self, **params):
        formula = params.get('formula', '').strip()
        
        if not formula:
            return {"error": "Chemical formula is required"}
        
        # Simple parser for basic formulas like H2O, C6H12O6, etc.
        import re
        
        # Parse formula
        pattern = r'([A-Z][a-z]?)(\d*)'
        matches = re.findall(pattern, formula)
        
        total_weight = 0
        composition = {}
        
        for element, count in matches:
            count = int(count) if count else 1
            
            if element in self.atomic_weights:
                weight = self.atomic_weights[element] * count
                total_weight += weight
                composition[element] = composition.get(element, 0) + count
            else:
                return {"error": f"Unknown element: {element}"}
        
        return {
            "molecular_weight": round(total_weight, 3),
            "formula": formula,
            "composition": composition
        }

class StoichiometryCalculatorTool(BaseTool):
    """Calculate stoichiometric ratios and limiting reactants"""
    
    async def execute(self, **params):
        # Simplified stoichiometry calculator
        moles_a = float(params.get('moles_a', 0))
        moles_b = float(params.get('moles_b', 0))
        ratio_a = float(params.get('ratio_a', 1))  # coefficient in balanced equation
        ratio_b = float(params.get('ratio_b', 1))
        
        # Determine limiting reactant
        if moles_a / ratio_a < moles_b / ratio_b:
            limiting_reactant = 'A'
            product_moles = moles_a / ratio_a
            excess_b = moles_b - (product_moles * ratio_b)
        else:
            limiting_reactant = 'B'
            product_moles = moles_b / ratio_b
            excess_a = moles_a - (product_moles * ratio_a)
        
        return {
            "limiting_reactant": limiting_reactant,
            "product_moles": round(product_moles, 4),
            "excess_reactant_moles": round(excess_a if limiting_reactant == 'B' else excess_b, 4),
            "moles_a": moles_a,
            "moles_b": moles_b
        }

class GasLawsCalculatorTool(BaseTool):
    """Calculate gas properties using various gas laws"""
    
    async def execute(self, **params):
        law_type = params.get('law', 'ideal')  # ideal, boyles, charles, gay_lussac
        
        if law_type == 'ideal':
            # PV = nRT
            pressure = float(params.get('pressure', 0))  # Pa
            volume = float(params.get('volume', 0))  # m³
            moles = float(params.get('moles', 0))
            temperature = float(params.get('temperature', 0))  # Kelvin
            R = 8.314  # J/(mol·K)
            
            # Calculate missing variable
            if pressure == 0:
                pressure = (moles * R * temperature) / volume if volume > 0 else 0
            elif volume == 0:
                volume = (moles * R * temperature) / pressure if pressure > 0 else 0
            elif moles == 0:
                moles = (pressure * volume) / (R * temperature) if temperature > 0 else 0
            elif temperature == 0:
                temperature = (pressure * volume) / (moles * R) if moles > 0 else 0
            
            return {
                "pressure_pa": round(pressure, 2),
                "volume_m3": round(volume, 6),
                "moles": round(moles, 4),
                "temperature_k": round(temperature, 2),
                "law": "Ideal Gas Law"
            }
        
        elif law_type == 'boyles':
            # P1V1 = P2V2 (constant T, n)
            p1 = float(params.get('p1', 0))
            v1 = float(params.get('v1', 0))
            p2 = float(params.get('p2', 0))
            v2 = float(params.get('v2', 0))
            
            if v2 == 0 and p1 > 0 and v1 > 0 and p2 > 0:
                v2 = (p1 * v1) / p2
            elif p2 == 0 and p1 > 0 and v1 > 0 and v2 > 0:
                p2 = (p1 * v1) / v2
            
            return {
                "p1": p1,
                "v1": v1,
                "p2": p2,
                "v2": round(v2, 4),
                "law": "Boyle's Law"
            }
        
        elif law_type == 'charles':
            # V1/T1 = V2/T2 (constant P, n)
            v1 = float(params.get('v1', 0))
            t1 = float(params.get('t1', 0))
            v2 = float(params.get('v2', 0))
            t2 = float(params.get('t2', 0))
            
            if t2 == 0 and v1 > 0 and t1 > 0 and v2 > 0:
                t2 = (v2 * t1) / v1
            elif v2 == 0 and v1 > 0 and t1 > 0 and t2 > 0:
                v2 = (v1 * t2) / t1
            
            return {
                "v1": v1,
                "t1_k": t1,
                "v2": round(v2, 4),
                "t2_k": round(t2, 2),
                "law": "Charles' Law"
            }

class pHCalculatorAdvancedTool(BaseTool):
    """Advanced pH calculator with buffer solutions"""
    
    async def execute(self, **params):
        calculation_type = params.get('type', 'simple')
        
        if calculation_type == 'simple':
            h_concentration = float(params.get('h_concentration', 0))  # M
            
            if h_concentration <= 0:
                return {"error": "H+ concentration must be positive"}
            
            pH = -math.log10(h_concentration)
            pOH = 14 - pH
            oh_concentration = 10 ** (-pOH)
            
            if pH < 7:
                solution_type = "Acidic"
            elif pH > 7:
                solution_type = "Basic"
            else:
                solution_type = "Neutral"
            
            return {
                "pH": round(pH, 2),
                "pOH": round(pOH, 2),
                "h_concentration": h_concentration,
                "oh_concentration": round(oh_concentration, 10),
                "solution_type": solution_type
            }
        
        elif calculation_type == 'buffer':
            # Henderson-Hasselbalch equation: pH = pKa + log([A-]/[HA])
            pKa = float(params.get('pKa', 0))
            acid_concentration = float(params.get('acid_concentration', 0))  # M
            base_concentration = float(params.get('base_concentration', 0))  # M
            
            if acid_concentration <= 0 or base_concentration <= 0:
                return {"error": "Concentrations must be positive"}
            
            pH = pKa + math.log10(base_concentration / acid_concentration)
            
            return {
                "pH": round(pH, 2),
                "pKa": pKa,
                "acid_concentration": acid_concentration,
                "base_concentration": base_concentration,
                "buffer_capacity": "High" if 0.1 <= base_concentration/acid_concentration <= 10 else "Low"
            }

class RedoxCalculatorTool(BaseTool):
    """Calculate oxidation states and balance redox reactions"""
    
    async def execute(self, **params):
        # Simplified redox calculator
        electrons_lost = int(params.get('electrons_lost', 0))
        electrons_gained = int(params.get('electrons_gained', 0))
        oxidizing_agent_coeff = int(params.get('oxidizing_agent_coeff', 1))
        reducing_agent_coeff = int(params.get('reducing_agent_coeff', 1))
        
        # Balance electrons
        lcm = abs(electrons_lost * electrons_gained) // math.gcd(electrons_lost, electrons_gained)
        
        oxidizing_multiplier = lcm // electrons_gained
        reducing_multiplier = lcm // electrons_lost
        
        return {
            "oxidizing_agent_coefficient": oxidizing_multiplier,
            "reducing_agent_coefficient": reducing_multiplier,
            "total_electrons_transferred": lcm,
            "balanced": True
        }
