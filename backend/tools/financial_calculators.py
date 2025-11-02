"""Financial Calculator Tools"""
from .base import BaseTool
import math
from datetime import datetime, timedelta

class MortgageCalculatorTool(BaseTool):
    """Calculate mortgage payments"""
    
    async def execute(self, **params):
        principal = float(params.get('principal', 0))
        annual_rate = float(params.get('annual_rate', 0)) / 100
        years = int(params.get('years', 30))
        
        monthly_rate = annual_rate / 12
        num_payments = years * 12
        
        if monthly_rate == 0:
            monthly_payment = principal / num_payments
        else:
            monthly_payment = principal * (monthly_rate * (1 + monthly_rate)**num_payments) / ((1 + monthly_rate)**num_payments - 1)
        
        total_payment = monthly_payment * num_payments
        total_interest = total_payment - principal
        
        return {
            "monthly_payment": round(monthly_payment, 2),
            "total_payment": round(total_payment, 2),
            "total_interest": round(total_interest, 2),
            "principal": principal,
            "annual_rate": annual_rate * 100
        }

class EMICalculatorTool(BaseTool):
    """Calculate EMI (Equated Monthly Installment)"""
    
    async def execute(self, **params):
        principal = float(params.get('principal', 0))
        annual_rate = float(params.get('annual_rate', 0)) / 100
        months = int(params.get('months', 12))
        
        monthly_rate = annual_rate / 12
        
        if monthly_rate == 0:
            emi = principal / months
        else:
            emi = principal * monthly_rate * (1 + monthly_rate)**months / ((1 + monthly_rate)**months - 1)
        
        total_payment = emi * months
        total_interest = total_payment - principal
        
        return {
            "emi": round(emi, 2),
            "total_payment": round(total_payment, 2),
            "total_interest": round(total_interest, 2),
            "principal": principal
        }

class CompoundInterestCalculatorTool(BaseTool):
    """Calculate compound interest"""
    
    async def execute(self, **params):
        principal = float(params.get('principal', 0))
        rate = float(params.get('rate', 0)) / 100
        time = float(params.get('time', 1))
        frequency = int(params.get('frequency', 12))  # monthly by default
        
        amount = principal * (1 + rate / frequency) ** (frequency * time)
        interest = amount - principal
        
        return {
            "final_amount": round(amount, 2),
            "interest_earned": round(interest, 2),
            "principal": principal,
            "rate": rate * 100
        }

class SimpleInterestCalculatorTool(BaseTool):
    """Calculate simple interest"""
    
    async def execute(self, **params):
        principal = float(params.get('principal', 0))
        rate = float(params.get('rate', 0)) / 100
        time = float(params.get('time', 1))
        
        interest = principal * rate * time
        amount = principal + interest
        
        return {
            "interest": round(interest, 2),
            "total_amount": round(amount, 2),
            "principal": principal
        }

class ROICalculatorTool(BaseTool):
    """Calculate Return on Investment"""
    
    async def execute(self, **params):
        initial_investment = float(params.get('initial_investment', 0))
        final_value = float(params.get('final_value', 0))
        
        roi = ((final_value - initial_investment) / initial_investment) * 100
        profit = final_value - initial_investment
        
        return {
            "roi_percentage": round(roi, 2),
            "profit": round(profit, 2),
            "initial_investment": initial_investment,
            "final_value": final_value
        }

class RetirementCalculatorTool(BaseTool):
    """Calculate retirement savings"""
    
    async def execute(self, **params):
        current_age = int(params.get('current_age', 30))
        retirement_age = int(params.get('retirement_age', 65))
        current_savings = float(params.get('current_savings', 0))
        monthly_contribution = float(params.get('monthly_contribution', 0))
        annual_return = float(params.get('annual_return', 7)) / 100
        
        years = retirement_age - current_age
        months = years * 12
        monthly_return = annual_return / 12
        
        # Future value of current savings
        fv_current = current_savings * (1 + monthly_return) ** months
        
        # Future value of monthly contributions
        if monthly_return == 0:
            fv_contributions = monthly_contribution * months
        else:
            fv_contributions = monthly_contribution * (((1 + monthly_return) ** months - 1) / monthly_return)
        
        total = fv_current + fv_contributions
        total_contributed = current_savings + (monthly_contribution * months)
        
        return {
            "retirement_savings": round(total, 2),
            "total_contributed": round(total_contributed, 2),
            "interest_earned": round(total - total_contributed, 2),
            "years_to_retirement": years
        }

class TaxCalculatorTool(BaseTool):
    """Calculate income tax (US progressive tax system example)"""
    
    async def execute(self, **params):
        income = float(params.get('income', 0))
        filing_status = params.get('filing_status', 'single')  # single, married, etc.
        
        # Simplified US tax brackets for 2024 (example)
        if filing_status == 'single':
            brackets = [
                (11000, 0.10),
                (44725, 0.12),
                (95375, 0.22),
                (182100, 0.24),
                (231250, 0.32),
                (578125, 0.35),
                (float('inf'), 0.37)
            ]
        else:
            brackets = [
                (22000, 0.10),
                (89050, 0.12),
                (190750, 0.22),
                (364200, 0.24),
                (462500, 0.32),
                (693750, 0.35),
                (float('inf'), 0.37)
            ]
        
        tax = 0
        prev_limit = 0
        
        for limit, rate in brackets:
            if income > limit:
                tax += (limit - prev_limit) * rate
                prev_limit = limit
            else:
                tax += (income - prev_limit) * rate
                break
        
        effective_rate = (tax / income * 100) if income > 0 else 0
        
        return {
            "total_tax": round(tax, 2),
            "after_tax_income": round(income - tax, 2),
            "effective_tax_rate": round(effective_rate, 2),
            "gross_income": income
        }

class SalaryCalculatorTool(BaseTool):
    """Convert between salary periods"""
    
    async def execute(self, **params):
        amount = float(params.get('amount', 0))
        period = params.get('period', 'yearly')  # yearly, monthly, weekly, hourly
        hours_per_week = float(params.get('hours_per_week', 40))
        
        # Convert to yearly
        if period == 'yearly':
            yearly = amount
        elif period == 'monthly':
            yearly = amount * 12
        elif period == 'weekly':
            yearly = amount * 52
        elif period == 'hourly':
            yearly = amount * hours_per_week * 52
        else:
            yearly = amount
        
        return {
            "yearly": round(yearly, 2),
            "monthly": round(yearly / 12, 2),
            "weekly": round(yearly / 52, 2),
            "hourly": round(yearly / (hours_per_week * 52), 2)
        }

class BreakEvenCalculatorTool(BaseTool):
    """Calculate break-even point"""
    
    async def execute(self, **params):
        fixed_costs = float(params.get('fixed_costs', 0))
        variable_cost_per_unit = float(params.get('variable_cost_per_unit', 0))
        price_per_unit = float(params.get('price_per_unit', 0))
        
        if price_per_unit <= variable_cost_per_unit:
            return {"error": "Price must be greater than variable cost"}
        
        break_even_units = fixed_costs / (price_per_unit - variable_cost_per_unit)
        break_even_revenue = break_even_units * price_per_unit
        
        return {
            "break_even_units": round(break_even_units, 2),
            "break_even_revenue": round(break_even_revenue, 2),
            "fixed_costs": fixed_costs,
            "contribution_margin": round(price_per_unit - variable_cost_per_unit, 2)
        }

class DiscountCalculatorTool(BaseTool):
    """Calculate discount and final price"""
    
    async def execute(self, **params):
        original_price = float(params.get('original_price', 0))
        discount_percent = float(params.get('discount_percent', 0))
        
        discount_amount = original_price * (discount_percent / 100)
        final_price = original_price - discount_amount
        
        return {
            "original_price": original_price,
            "discount_amount": round(discount_amount, 2),
            "final_price": round(final_price, 2),
            "discount_percent": discount_percent
        }

class TipCalculatorTool(BaseTool):
    """Calculate tip amount"""
    
    async def execute(self, **params):
        bill_amount = float(params.get('bill_amount', 0))
        tip_percent = float(params.get('tip_percent', 15))
        num_people = int(params.get('num_people', 1))
        
        tip_amount = bill_amount * (tip_percent / 100)
        total = bill_amount + tip_amount
        per_person = total / num_people
        
        return {
            "tip_amount": round(tip_amount, 2),
            "total_amount": round(total, 2),
            "per_person": round(per_person, 2),
            "bill_amount": bill_amount
        }

class DepreciationCalculatorTool(BaseTool):
    """Calculate asset depreciation"""
    
    async def execute(self, **params):
        asset_cost = float(params.get('asset_cost', 0))
        salvage_value = float(params.get('salvage_value', 0))
        useful_life = int(params.get('useful_life', 5))
        method = params.get('method', 'straight_line')  # straight_line or declining_balance
        
        if method == 'straight_line':
            annual_depreciation = (asset_cost - salvage_value) / useful_life
            schedule = []
            book_value = asset_cost
            
            for year in range(1, useful_life + 1):
                book_value -= annual_depreciation
                schedule.append({
                    "year": year,
                    "depreciation": round(annual_depreciation, 2),
                    "book_value": round(max(book_value, salvage_value), 2)
                })
            
            return {
                "method": "Straight Line",
                "annual_depreciation": round(annual_depreciation, 2),
                "schedule": schedule
            }
        else:
            rate = 2 / useful_life  # Double declining balance
            schedule = []
            book_value = asset_cost
            
            for year in range(1, useful_life + 1):
                depreciation = book_value * rate
                if book_value - depreciation < salvage_value:
                    depreciation = book_value - salvage_value
                book_value -= depreciation
                
                schedule.append({
                    "year": year,
                    "depreciation": round(depreciation, 2),
                    "book_value": round(book_value, 2)
                })
            
            return {
                "method": "Declining Balance",
                "schedule": schedule
            }
