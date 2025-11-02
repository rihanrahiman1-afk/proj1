from .base import AITool
from typing import Dict, Any
import os
from emergentintegrations.llm.chat import LlmChat, UserMessage
from emergentintegrations.llm.openai.image_generation import OpenAIImageGeneration
import base64

EMERGENT_LLM_KEY = os.getenv("EMERGENT_LLM_KEY")

class TextGeneratorTool(AITool):
    async def execute(self, prompt: str, model: str = "gpt-4o-mini", **kwargs) -> Dict[str, Any]:
        chat = LlmChat(
            api_key=EMERGENT_LLM_KEY,
            session_id="text_gen",
            system_message="You are a helpful AI text generator."
        ).with_model("openai", model)
        
        message = UserMessage(text=prompt)
        response = await chat.send_message(message)
        
        return {"text": response, "model": model}

class ImageGeneratorTool(AITool):
    async def execute(self, prompt: str, **kwargs) -> Dict[str, Any]:
        image_gen = OpenAIImageGeneration(api_key=EMERGENT_LLM_KEY)
        images = await image_gen.generate_images(
            prompt=prompt,
            model="gpt-image-1",
            number_of_images=1
        )
        
        if images and len(images) > 0:
            image_base64 = base64.b64encode(images[0]).decode('utf-8')
            return {"image_base64": image_base64, "model": "gpt-image-1"}
        else:
            raise Exception("Image generation failed")

class CodeGeneratorTool(AITool):
    async def execute(self, prompt: str, language: str = "python", **kwargs) -> Dict[str, Any]:
        chat = LlmChat(
            api_key=EMERGENT_LLM_KEY,
            session_id="code_gen",
            system_message=f"You are an expert {language} programmer. Generate clean, efficient code."
        ).with_model("openai", "gpt-4o")
        
        message = UserMessage(text=f"Generate {language} code for: {prompt}")
        response = await chat.send_message(message)
        
        return {"code": response, "language": language, "model": "gpt-4o"}

class ChatBotTool(AITool):
    async def execute(self, message: str, model: str = "gpt-4o-mini", user_id: str = "default", **kwargs) -> Dict[str, Any]:
        chat = LlmChat(
            api_key=EMERGENT_LLM_KEY,
            session_id=f"chat_{user_id}",
            system_message="You are a helpful AI assistant for ToolHub AI platform."
        ).with_model("openai", model)
        
        user_message = UserMessage(text=message)
        response = await chat.send_message(user_message)
        
        return {"response": response, "model": model}