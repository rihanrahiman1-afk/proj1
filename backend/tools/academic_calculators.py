"""Academic Calculator Tools"""
from .base import BaseTool
import statistics

class GPACalculatorTool(BaseTool):
    """Calculate GPA (Grade Point Average)"""
    
    async def execute(self, **params):
        import json
        grades_param = params.get('grades', [])
        
        # Handle JSON string input
        if isinstance(grades_param, str):
            try:
                grades = json.loads(grades_param)
            except:
                grades = []
        else:
            grades = grades_param
            
        scale = params.get('scale', '4.0')  # 4.0 or 5.0
        
        grade_points = {
            '4.0': {'A+': 4.0, 'A': 4.0, 'A-': 3.7, 'B+': 3.3, 'B': 3.0, 'B-': 2.7,
                    'C+': 2.3, 'C': 2.0, 'C-': 1.7, 'D+': 1.3, 'D': 1.0, 'F': 0.0},
            '5.0': {'A+': 5.0, 'A': 4.5, 'A-': 4.0, 'B+': 3.5, 'B': 3.0, 'B-': 2.5,
                    'C+': 2.0, 'C': 1.5, 'C-': 1.0, 'D': 0.5, 'F': 0.0}
        }
        
        points = grade_points.get(scale, grade_points['4.0'])
        
        total_points = 0
        total_credits = 0
        
        for item in grades:
            grade = item.get('grade', 'F').upper()
            credits = float(item.get('credits', 0))
            
            if grade in points:
                total_points += points[grade] * credits
                total_credits += credits
        
        gpa = total_points / total_credits if total_credits > 0 else 0
        
        return {
            "gpa": round(gpa, 2),
            "total_credits": total_credits,
            "total_points": total_points,
            "grades_processed": len(grades),
            "scale": scale
        }

class GradeCalculatorTool(BaseTool):
    """Calculate final grade based on weighted assignments"""
    
    async def execute(self, **params):
        assignments = params.get('assignments', [])  # [{'score': 85, 'total': 100, 'weight': 20}]
        
        total_weighted_score = 0
        total_weight = 0
        
        for assignment in assignments:
            score = float(assignment.get('score', 0))
            total = float(assignment.get('total', 100))
            weight = float(assignment.get('weight', 0))
            
            percentage = (score / total) * 100 if total > 0 else 0
            total_weighted_score += percentage * (weight / 100)
            total_weight += weight
        
        final_grade = total_weighted_score if total_weight > 0 else 0
        
        # Letter grade
        if final_grade >= 90:
            letter = 'A'
        elif final_grade >= 80:
            letter = 'B'
        elif final_grade >= 70:
            letter = 'C'
        elif final_grade >= 60:
            letter = 'D'
        else:
            letter = 'F'
        
        return {
            "final_grade": round(final_grade, 2),
            "letter_grade": letter,
            "total_weight": total_weight
        }

class PercentageCalculatorTool(BaseTool):
    """Calculate percentages"""
    
    async def execute(self, **params):
        calculation_type = params.get('type', 'basic')  # basic, increase, decrease, difference
        
        if calculation_type == 'basic':
            value = float(params.get('value', 0))
            total = float(params.get('total', 100))
            percentage = (value / total * 100) if total > 0 else 0
            
            return {
                "percentage": round(percentage, 2),
                "value": value,
                "total": total
            }
        
        elif calculation_type == 'increase':
            original = float(params.get('original', 0))
            increase = float(params.get('increase', 0))
            new_value = original + (original * increase / 100)
            
            return {
                "new_value": round(new_value, 2),
                "original": original,
                "increase_percent": increase
            }
        
        elif calculation_type == 'decrease':
            original = float(params.get('original', 0))
            decrease = float(params.get('decrease', 0))
            new_value = original - (original * decrease / 100)
            
            return {
                "new_value": round(new_value, 2),
                "original": original,
                "decrease_percent": decrease
            }
        
        elif calculation_type == 'difference':
            value1 = float(params.get('value1', 0))
            value2 = float(params.get('value2', 0))
            
            if value1 > 0:
                change = ((value2 - value1) / value1) * 100
            else:
                change = 0
            
            return {
                "percentage_change": round(change, 2),
                "value1": value1,
                "value2": value2,
                "difference": round(value2 - value1, 2)
            }

class AgeCalculatorTool(BaseTool):
    """Calculate age from birthdate"""
    
    async def execute(self, **params):
        from datetime import datetime
        
        birthdate = params.get('birthdate', '')  # YYYY-MM-DD
        
        try:
            birth = datetime.strptime(birthdate, '%Y-%m-%d')
            today = datetime.now()
            
            years = today.year - birth.year
            if (today.month, today.day) < (birth.month, birth.day):
                years -= 1
            
            # Calculate total days
            total_days = (today - birth).days
            
            # Calculate months
            months = (today.year - birth.year) * 12 + today.month - birth.month
            if today.day < birth.day:
                months -= 1
            
            # Next birthday
            next_birthday = datetime(today.year, birth.month, birth.day)
            if next_birthday < today:
                next_birthday = datetime(today.year + 1, birth.month, birth.day)
            days_to_birthday = (next_birthday - today).days
            
            return {
                "years": years,
                "months": months,
                "total_days": total_days,
                "days_to_next_birthday": days_to_birthday,
                "birthdate": birthdate
            }
        except:
            return {"error": "Invalid date format. Use YYYY-MM-DD"}

class DateCalculatorTool(BaseTool):
    """Calculate difference between dates or add/subtract days"""
    
    async def execute(self, **params):
        from datetime import datetime, timedelta
        
        operation = params.get('operation', 'difference')  # difference, add, subtract
        
        if operation == 'difference':
            date1 = params.get('date1', '')  # YYYY-MM-DD
            date2 = params.get('date2', '')  # YYYY-MM-DD
            
            try:
                d1 = datetime.strptime(date1, '%Y-%m-%d')
                d2 = datetime.strptime(date2, '%Y-%m-%d')
                
                diff = abs((d2 - d1).days)
                years = diff // 365
                remaining_days = diff % 365
                months = remaining_days // 30
                days = remaining_days % 30
                
                return {
                    "total_days": diff,
                    "years": years,
                    "months": months,
                    "days": days,
                    "weeks": diff // 7
                }
            except:
                return {"error": "Invalid date format. Use YYYY-MM-DD"}
        
        else:
            date = params.get('date', '')  # YYYY-MM-DD
            days = int(params.get('days', 0))
            
            try:
                d = datetime.strptime(date, '%Y-%m-%d')
                
                if operation == 'add':
                    result = d + timedelta(days=days)
                else:  # subtract
                    result = d - timedelta(days=days)
                
                return {
                    "result_date": result.strftime('%Y-%m-%d'),
                    "original_date": date,
                    "days": days,
                    "operation": operation
                }
            except:
                return {"error": "Invalid date format. Use YYYY-MM-DD"}

class TimeCalculatorTool(BaseTool):
    """Calculate time duration or conversions"""
    
    async def execute(self, **params):
        operation = params.get('operation', 'duration')  # duration, convert
        
        if operation == 'duration':
            start_time = params.get('start_time', '09:00')  # HH:MM
            end_time = params.get('end_time', '17:00')  # HH:MM
            
            try:
                from datetime import datetime
                start = datetime.strptime(start_time, '%H:%M')
                end = datetime.strptime(end_time, '%H:%M')
                
                # Handle overnight
                if end < start:
                    from datetime import timedelta
                    end += timedelta(days=1)
                
                duration = end - start
                hours = duration.seconds // 3600
                minutes = (duration.seconds % 3600) // 60
                
                return {
                    "hours": hours,
                    "minutes": minutes,
                    "total_minutes": duration.seconds // 60,
                    "start_time": start_time,
                    "end_time": end_time
                }
            except:
                return {"error": "Invalid time format. Use HH:MM"}
        
        else:  # convert
            value = float(params.get('value', 0))
            from_unit = params.get('from_unit', 'hours')  # hours, minutes, seconds
            
            # Convert to seconds
            if from_unit == 'hours':
                seconds = value * 3600
            elif from_unit == 'minutes':
                seconds = value * 60
            else:
                seconds = value
            
            return {
                "seconds": seconds,
                "minutes": round(seconds / 60, 2),
                "hours": round(seconds / 3600, 2),
                "days": round(seconds / 86400, 2)
            }

class FractionCalculatorTool(BaseTool):
    """Calculate with fractions"""
    
    async def execute(self, **params):
        from fractions import Fraction
        
        operation = params.get('operation', 'add')  # add, subtract, multiply, divide, simplify
        
        if operation == 'simplify':
            numerator = int(params.get('numerator', 0))
            denominator = int(params.get('denominator', 1))
            
            if denominator == 0:
                return {"error": "Denominator cannot be zero"}
            
            frac = Fraction(numerator, denominator)
            
            return {
                "simplified_numerator": frac.numerator,
                "simplified_denominator": frac.denominator,
                "decimal": round(float(frac), 4),
                "percentage": round(float(frac) * 100, 2)
            }
        
        else:
            num1 = int(params.get('numerator1', 0))
            denom1 = int(params.get('denominator1', 1))
            num2 = int(params.get('numerator2', 0))
            denom2 = int(params.get('denominator2', 1))
            
            if denom1 == 0 or denom2 == 0:
                return {"error": "Denominator cannot be zero"}
            
            frac1 = Fraction(num1, denom1)
            frac2 = Fraction(num2, denom2)
            
            if operation == 'add':
                result = frac1 + frac2
            elif operation == 'subtract':
                result = frac1 - frac2
            elif operation == 'multiply':
                result = frac1 * frac2
            elif operation == 'divide':
                if frac2 == 0:
                    return {"error": "Cannot divide by zero"}
                result = frac1 / frac2
            
            return {
                "numerator": result.numerator,
                "denominator": result.denominator,
                "decimal": round(float(result), 4),
                "operation": operation
            }
