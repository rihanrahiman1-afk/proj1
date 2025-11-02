from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from fastapi import UploadFile

class BaseTool(ABC):
    """Base class for all tools"""
    
    def __init__(self, tool_id: str, name: str, credits: int, public: bool = False, category: str = "general"):
        self.tool_id = tool_id
        self.name = name
        self.credits = credits
        self.public = public
        self.category = category
    
    @abstractmethod
    async def execute(self, **kwargs) -> Dict[str, Any]:
        """Execute the tool with given parameters"""
        pass
    
    def validate_access(self, user_plan: str) -> bool:
        """Check if user has access to this tool"""
        if self.public:
            return True
        return user_plan in ['pro', 'business', 'enterprise']

class FileProcessorTool(BaseTool):
    """Base class for file processing tools"""
    
    async def execute(self, file: UploadFile, **kwargs) -> Dict[str, Any]:
        content = await file.read()
        result = await self.process_file(content, **kwargs)
        return result
    
    @abstractmethod
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        pass

class CalculatorTool(BaseTool):
    """Base class for calculator tools"""
    
    async def execute(self, **kwargs) -> Dict[str, Any]:
        result = await self.calculate(**kwargs)
        return {"result": result}
    
    @abstractmethod
    async def calculate(self, **kwargs) -> Any:
        pass

class AITool(BaseTool):
    """Base class for AI-powered tools"""
    
    def __init__(self, tool_id: str, name: str, credits: int, public: bool = False, model: str = None):
        super().__init__(tool_id, name, credits, public)
        self.model = model
    
    @abstractmethod
    async def execute(self, **kwargs) -> Dict[str, Any]:
        pass