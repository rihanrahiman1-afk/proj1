"""Utility & Conversion Tools"""
from .base import BaseTool
import base64
import hashlib
import json

class URLEncoderTool(BaseTool):
    async def execute(self, **params):
        from urllib.parse import quote, unquote
        text = params.get('text', '')
        operation = params.get('operation', 'encode')
        return {"result": quote(text) if operation == 'encode' else unquote(text)}

class ColorConverterTool(BaseTool):
    async def execute(self, **params):
        color = params.get('color', '#000000')
        # Convert hex to RGB
        hex_color = color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        return {"hex": color, "rgb": f"rgb({rgb[0]}, {rgb[1]}, {rgb[2]})", "r": rgb[0], "g": rgb[1], "b": rgb[2]}

class TimestampConverterTool(BaseTool):
    async def execute(self, **params):
        from datetime import datetime
        timestamp = int(params.get('timestamp', 0))
        dt = datetime.fromtimestamp(timestamp)
        return {"datetime": dt.isoformat(), "formatted": dt.strftime('%Y-%m-%d %H:%M:%S'), "timestamp": timestamp}

class UUIDGeneratorTool(BaseTool):
    async def execute(self, **params):
        import uuid
        return {"uuid": str(uuid.uuid4()), "uuid_hex": uuid.uuid4().hex}

class PasswordGeneratorTool(BaseTool):
    async def execute(self, **params):
        import random, string
        length = int(params.get('length', 16))
        chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(chars) for _ in range(length))
        return {"password": password, "length": len(password)}

class IPLookupTool(BaseTool):
    async def execute(self, **params):
        ip = params.get('ip', '8.8.8.8')
        return {"ip": ip, "type": "IPv4" if ':' not in ip else "IPv6", "note": "Mock data"}

class CaseConverterTool(BaseTool):
    async def execute(self, **params):
        text = params.get('text', '')
        return {
            "uppercase": text.upper(),
            "lowercase": text.lower(),
            "title_case": text.title(),
            "capitalize": text.capitalize()
        }

class WordCounterTool(BaseTool):
    async def execute(self, **params):
        text = params.get('text', '')
        return {
            "characters": len(text),
            "words": len(text.split()),
            "lines": len(text.splitlines()),
            "characters_no_spaces": len(text.replace(' ', ''))
        }

class LoremIpsumGeneratorTool(BaseTool):
    async def execute(self, **params):
        paragraphs = int(params.get('paragraphs', 3))
        lorem = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. "
        return {"text": (lorem * 10 + "\\n\\n") * paragraphs}

class MarkdownPreviewTool(BaseTool):
    async def execute(self, **params):
        import markdown
        md_text = params.get('markdown', '')
        try:
            html = markdown.markdown(md_text)
            return {"html": html, "success": True}
        except:
            return {"html": "", "success": False, "error": "Invalid markdown"}
