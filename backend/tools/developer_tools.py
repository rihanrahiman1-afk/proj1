from .base import BaseTool
from typing import Dict, Any
import json
import xml.etree.ElementTree as ET
import xml.dom.minidom as minidom
import base64
import hashlib
import re

class JSONFormatterTool(BaseTool):
    async def execute(self, json_text: str, indent: int = 2, **kwargs) -> Dict[str, Any]:
        try:
            parsed = json.loads(json_text)
            formatted = json.dumps(parsed, indent=indent, sort_keys=True)
            return {"formatted_json": formatted, "valid": True}
        except json.JSONDecodeError as e:
            return {"error": str(e), "valid": False}

class XMLFormatterTool(BaseTool):
    async def execute(self, xml_text: str, **kwargs) -> Dict[str, Any]:
        try:
            root = ET.fromstring(xml_text)
            rough_string = ET.tostring(root, encoding='unicode')
            reparsed = minidom.parseString(rough_string)
            formatted = reparsed.toprettyxml(indent="  ")
            return {"formatted_xml": formatted, "valid": True}
        except Exception as e:
            return {"error": str(e), "valid": False}

class RegexTesterTool(BaseTool):
    async def execute(self, pattern: str, text: str, **kwargs) -> Dict[str, Any]:
        try:
            matches = re.findall(pattern, text)
            match_objects = list(re.finditer(pattern, text))
            
            results = []
            for match in match_objects:
                results.append({
                    "match": match.group(),
                    "start": match.start(),
                    "end": match.end(),
                    "groups": match.groups()
                })
            
            return {
                "matches": matches,
                "details": results,
                "count": len(matches),
                "valid": True
            }
        except re.error as e:
            return {"error": str(e), "valid": False}

class Base64EncoderTool(BaseTool):
    async def execute(self, text: str, action: str = "encode", **kwargs) -> Dict[str, Any]:
        try:
            if action == "encode":
                encoded = base64.b64encode(text.encode()).decode()
                return {"result": encoded, "action": "encoded"}
            else:
                decoded = base64.b64decode(text).decode()
                return {"result": decoded, "action": "decoded"}
        except Exception as e:
            return {"error": str(e)}

class HashGeneratorTool(BaseTool):
    async def execute(self, text: str, algorithm: str = "sha256", **kwargs) -> Dict[str, Any]:
        algorithms = {
            "md5": hashlib.md5,
            "sha1": hashlib.sha1,
            "sha256": hashlib.sha256,
            "sha512": hashlib.sha512
        }
        
        if algorithm not in algorithms:
            return {"error": "Unsupported algorithm"}
        
        hash_obj = algorithms[algorithm](text.encode())
        hash_value = hash_obj.hexdigest()
        
        return {
            "hash": hash_value,
            "algorithm": algorithm,
            "length": len(hash_value)
        }

class SQLFormatterTool(BaseTool):
    async def execute(self, sql_query: str, **kwargs) -> Dict[str, Any]:
        # Simple SQL formatting
        keywords = ['SELECT', 'FROM', 'WHERE', 'JOIN', 'LEFT', 'RIGHT', 'INNER', 
                   'GROUP BY', 'ORDER BY', 'HAVING', 'LIMIT']
        
        formatted = sql_query
        for kw in keywords:
            formatted = formatted.replace(kw, f"\n{kw}")
            formatted = formatted.replace(kw.lower(), f"\n{kw}")
        
        return {"formatted_sql": formatted.strip()}

class JSONToCSVTool(BaseTool):
    async def execute(self, json_text: str, **kwargs) -> Dict[str, Any]:
        try:
            data = json.loads(json_text)
            if isinstance(data, list) and len(data) > 0:
                # Get headers
                headers = list(data[0].keys())
                
                # Create CSV
                csv_lines = [','.join(headers)]
                for item in data:
                    row = [str(item.get(h, '')) for h in headers]
                    csv_lines.append(','.join(row))
                
                csv_text = '\n'.join(csv_lines)
                return {"csv": csv_text, "rows": len(data)}
            else:
                return {"error": "JSON must be an array of objects"}
        except Exception as e:
            return {"error": str(e)}

class APITesterTool(BaseTool):
    async def execute(self, url: str, method: str = "GET", 
                     headers: str = "{}", body: str = None, **kwargs) -> Dict[str, Any]:
        import aiohttp
        
        try:
            headers_dict = json.loads(headers) if headers else {}
            
            async with aiohttp.ClientSession() as session:
                if method.upper() == "GET":
                    async with session.get(url, headers=headers_dict) as resp:
                        response_text = await resp.text()
                        return {
                            "status": resp.status,
                            "headers": dict(resp.headers),
                            "body": response_text[:1000]  # Limit response size
                        }
                elif method.upper() == "POST":
                    async with session.post(url, headers=headers_dict, data=body) as resp:
                        response_text = await resp.text()
                        return {
                            "status": resp.status,
                            "headers": dict(resp.headers),
                            "body": response_text[:1000]
                        }
        except Exception as e:
            return {"error": str(e)}