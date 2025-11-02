"""Data & Analytics Tools"""
from .base import BaseTool
import json

class CSVToJSONTool(BaseTool):
    async def execute(self, **params):
        import csv, io
        csv_data = params.get('csv', '')
        try:
            reader = csv.DictReader(io.StringIO(csv_data))
            data = list(reader)
            return {"json": json.dumps(data, indent=2), "rows": len(data)}
        except:
            return {"error": "Invalid CSV"}

class JSONToYAMLTool(BaseTool):
    async def execute(self, **params):
        try:
            import yaml
            json_data = json.loads(params.get('json', '{}'))
            yaml_data = yaml.dump(json_data)
            return {"yaml": yaml_data}
        except:
            return {"error": "Invalid JSON"}

class YAMLToJSONTool(BaseTool):
    async def execute(self, **params):
        try:
            import yaml
            yaml_data = params.get('yaml', '')
            json_data = json.dumps(yaml.safe_load(yaml_data), indent=2)
            return {"json": json_data}
        except:
            return {"error": "Invalid YAML"}

class XMLToJSONTool(BaseTool):
    async def execute(self, **params):
        import xmltodict
        try:
            xml_data = params.get('xml', '')
            data = xmltodict.parse(xml_data)
            return {"json": json.dumps(data, indent=2)}
        except:
            return {"error": "Invalid XML"}

class DataValidatorTool(BaseTool):
    async def execute(self, **params):
        data_type = params.get('type', 'json')
        data = params.get('data', '')
        try:
            if data_type == 'json':
                json.loads(data)
            elif data_type == 'xml':
                import xml.etree.ElementTree as ET
                ET.fromstring(data)
            return {"valid": True, "type": data_type}
        except Exception as e:
            return {"valid": False, "error": str(e)}

class DataCompressorTool(BaseTool):
    async def execute(self, **params):
        import gzip, base64
        data = params.get('data', '').encode()
        compressed = gzip.compress(data)
        return {"compressed": base64.b64encode(compressed).decode(), "original_size": len(data), "compressed_size": len(compressed), "ratio": f"{len(compressed)/len(data)*100:.1f}%"}

class DiffCheckerTool(BaseTool):
    async def execute(self, **params):
        text1 = params.get('text1', '')
        text2 = params.get('text2', '')
        import difflib
        diff = list(difflib.unified_diff(text1.splitlines(), text2.splitlines(), lineterm=''))
        return {"differences": len(diff), "diff": '\n'.join(diff[:50])}

class DuplicateRemoverTool(BaseTool):
    async def execute(self, **params):
        items = params.get('items', [])  # List
        unique = list(set(items))
        return {"original_count": len(items), "unique_count": len(unique), "duplicates_removed": len(items) - len(unique), "unique_items": unique}

class ListSorterTool(BaseTool):
    async def execute(self, **params):
        items = params.get('items', [])  # List
        order = params.get('order', 'asc')
        reverse = order == 'desc'
        try:
            sorted_items = sorted(items, reverse=reverse)
            return {"sorted": sorted_items, "count": len(sorted_items)}
        except:
            return {"error": "Cannot sort items"}

class RandomSelectorTool(BaseTool):
    async def execute(self, **params):
        import random
        items = params.get('items', [])
        count = int(params.get('count', 1))
        if len(items) < count:
            return {"error": "Not enough items"}
        selected = random.sample(items, count)
        return {"selected": selected, "count": len(selected)}
