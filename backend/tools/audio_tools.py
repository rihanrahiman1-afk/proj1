from .base import FileProcessorTool
from typing import Dict, Any, List
import subprocess
import os
import base64
import tempfile
from fastapi import UploadFile

class AudioTrimmerTool(FileProcessorTool):
    async def process_file(self, content: bytes, start_time: str = "0", duration: str = "30", **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp3', '_trimmed.mp3')
        
        try:
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-ss', start_time, '-t', duration,
                '-c', 'copy', output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"audio_base64": result, "message": "Audio trimmed"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class AudioMergerTool(FileProcessorTool):
    async def execute(self, files: List[UploadFile], **kwargs) -> Dict[str, Any]:
        temp_files = []
        try:
            for file in files:
                content = await file.read()
                temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
                temp_file.write(content)
                temp_file.close()
                temp_files.append(temp_file.name)
            
            list_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt')
            for f in temp_files:
                list_file.write(f"file '{f}'\n")
            list_file.close()
            
            output_path = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3').name
            
            subprocess.run([
                'ffmpeg', '-f', 'concat', '-safe', '0',
                '-i', list_file.name, '-c', 'copy', output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"audio_base64": result, "message": "Audio files merged"}
        finally:
            for f in temp_files:
                if os.path.exists(f): os.remove(f)
            if os.path.exists(list_file.name): os.remove(list_file.name)
            if os.path.exists(output_path): os.remove(output_path)
    
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        pass

class AudioCompressorTool(FileProcessorTool):
    async def process_file(self, content: bytes, bitrate: str = "128k", **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp3', '_compressed.mp3')
        
        try:
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-b:a', bitrate, output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"audio_base64": result, "message": "Audio compressed"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class AudioFormatConverterTool(FileProcessorTool):
    async def process_file(self, content: bytes, format: str = "mp3", **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.audio') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = f"{input_path}.{format}"
        
        try:
            subprocess.run(['ffmpeg', '-i', input_path, output_path], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"audio_base64": result, "format": format, "message": f"Converted to {format}"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class NoiseReductionTool(FileProcessorTool):
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp3', '_clean.mp3')
        
        try:
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-af', 'highpass=f=200,lowpass=f=3000,afftdn=nf=-25',
                output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"audio_base64": result, "message": "Noise reduced"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class AudioEqualizerTool(FileProcessorTool):
    async def process_file(self, content: bytes, preset: str = "bass_boost", **kwargs) -> Dict[str, Any]:
        presets = {
            "bass_boost": "equalizer=f=100:width_type=h:width=200:g=10",
            "treble_boost": "equalizer=f=5000:width_type=h:width=1000:g=10",
            "vocal_enhance": "equalizer=f=3000:width_type=h:width=1000:g=5"
        }
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp3', '_eq.mp3')
        
        try:
            eq_filter = presets.get(preset, presets["bass_boost"])
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-af', eq_filter, output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"audio_base64": result, "message": f"Applied {preset} preset"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)