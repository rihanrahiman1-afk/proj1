from .base import FileProcessorTool
from typing import Dict, Any, List
import subprocess
import os
import base64
import tempfile
from fastapi import UploadFile

class VideoTrimmerTool(FileProcessorTool):
    async def process_file(self, content: bytes, start_time: str = "0", duration: str = "10", **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp4', '_trimmed.mp4')
        
        try:
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-ss', start_time, '-t', duration,
                '-c', 'copy', output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"video_base64": result, "message": "Video trimmed"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class VideoMergerTool(FileProcessorTool):
    async def execute(self, files: List[UploadFile], **kwargs) -> Dict[str, Any]:
        temp_files = []
        try:
            for file in files:
                content = await file.read()
                temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
                temp_file.write(content)
                temp_file.close()
                temp_files.append(temp_file.name)
            
            list_file = tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt')
            for f in temp_files:
                list_file.write(f"file '{f}'\n")
            list_file.close()
            
            output_path = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4').name
            
            subprocess.run([
                'ffmpeg', '-f', 'concat', '-safe', '0',
                '-i', list_file.name, '-c', 'copy', output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"video_base64": result, "message": "Videos merged"}
        finally:
            for f in temp_files:
                if os.path.exists(f): os.remove(f)
            if os.path.exists(list_file.name): os.remove(list_file.name)
            if os.path.exists(output_path): os.remove(output_path)
    
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        pass

class VideoCompressorTool(FileProcessorTool):
    async def process_file(self, content: bytes, quality: int = 23, **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp4', '_compressed.mp4')
        
        try:
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-vcodec', 'libx264', '-crf', str(quality),
                output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"video_base64": result, "message": "Video compressed"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class VideoFormatConverterTool(FileProcessorTool):
    async def process_file(self, content: bytes, format: str = "mp4", **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.video') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = f"{input_path}.{format}"
        
        try:
            subprocess.run(['ffmpeg', '-i', input_path, output_path], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"video_base64": result, "format": format, "message": f"Converted to {format}"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class VideoToGIFTool(FileProcessorTool):
    async def process_file(self, content: bytes, fps: int = 10, width: int = 480, **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp4', '.gif')
        
        try:
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-vf', f"fps={fps},scale={width}:-1:flags=lanczos",
                '-c:v', 'gif', output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"gif_base64": result, "message": "Converted to GIF"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class ExtractAudioTool(FileProcessorTool):
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp4', '.mp3')
        
        try:
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-vn', '-acodec', 'libmp3lame', '-q:a', '2',
                output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"audio_base64": result, "message": "Audio extracted"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)

class VideoStabilizerTool(FileProcessorTool):
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') as input_file:
            input_file.write(content)
            input_path = input_file.name
        
        output_path = input_path.replace('.mp4', '_stabilized.mp4')
        
        try:
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-vf', 'vidstabdetect=shakiness=10:accuracy=15',
                '-f', 'null', '-'
            ], check=True, capture_output=True)
            
            subprocess.run([
                'ffmpeg', '-i', input_path,
                '-vf', 'vidstabtransform=smoothing=30',
                output_path
            ], check=True, capture_output=True)
            
            with open(output_path, 'rb') as f:
                result = base64.b64encode(f.read()).decode('utf-8')
            
            return {"video_base64": result, "message": "Video stabilized"}
        finally:
            if os.path.exists(input_path): os.remove(input_path)
            if os.path.exists(output_path): os.remove(output_path)