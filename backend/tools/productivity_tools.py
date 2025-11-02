"""Productivity Tools"""
from .base import BaseTool

class PomodoroTimerTool(BaseTool):
    async def execute(self, **params):
        work_min = int(params.get('work_minutes', 25))
        break_min = int(params.get('break_minutes', 5))
        cycles = int(params.get('cycles', 4))
        return {"work_minutes": work_min, "break_minutes": break_min, "total_cycles": cycles, "total_time": work_min * cycles + break_min * (cycles - 1)}

class TaskPrioritizerTool(BaseTool):
    async def execute(self, **params):
        tasks = params.get('tasks', [])  # [{"name": "Task", "urgency": 5, "importance": 4}]
        prioritized = sorted(tasks, key=lambda x: x.get('urgency', 0) + x.get('importance', 0), reverse=True)
        return {"prioritized_tasks": prioritized, "total_tasks": len(tasks)}

class MeetingCostCalculatorTool(BaseTool):
    async def execute(self, **params):
        attendees = int(params.get('attendees', 5))
        avg_salary = float(params.get('avg_hourly_rate', 50))
        duration_hours = float(params.get('duration_hours', 1))
        cost = attendees * avg_salary * duration_hours
        return {"meeting_cost": round(cost, 2), "attendees": attendees, "duration": duration_hours}

class ReadingTimeEstimatorTool(BaseTool):
    async def execute(self, **params):
        word_count = int(params.get('word_count', 0))
        wpm = int(params.get('reading_speed_wpm', 200))
        minutes = word_count / wpm
        return {"reading_time_minutes": round(minutes, 1), "word_count": word_count, "reading_speed_wpm": wpm}

class GoalTrackerTool(BaseTool):
    async def execute(self, **params):
        target = float(params.get('target', 100))
        current = float(params.get('current', 0))
        progress = (current / target * 100) if target > 0 else 0
        return {"progress_percent": round(progress, 1), "current": current, "target": target, "remaining": target - current}
