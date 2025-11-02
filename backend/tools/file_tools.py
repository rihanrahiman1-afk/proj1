import io
import base64
from PIL import Image
import cv2
import numpy as np
from PyPDF2 import PdfReader, PdfWriter
from .base import FileProcessorTool
from typing import Dict, Any, List
from fastapi import UploadFile

class PDFMergerTool(FileProcessorTool):
    async def execute(self, files: List[UploadFile], **kwargs) -> Dict[str, Any]:
        pdf_writer = PdfWriter()
        
        for file in files:
            content = await file.read()
            pdf_reader = PdfReader(io.BytesIO(content))
            for page in pdf_reader.pages:
                pdf_writer.add_page(page)
        
        output = io.BytesIO()
        pdf_writer.write(output)
        output.seek(0)
        
        result_base64 = base64.b64encode(output.read()).decode('utf-8')
        return {"pdf_base64": result_base64, "message": "PDFs merged successfully"}
    
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        pass

class PDFSplitterTool(FileProcessorTool):
    async def process_file(self, content: bytes, pages: str = "0", **kwargs) -> Dict[str, Any]:
        pdf_reader = PdfReader(io.BytesIO(content))
        page_ranges = [int(p.strip()) for p in pages.split(",") if p.strip()]
        
        pdf_writer = PdfWriter()
        for page_num in page_ranges:
            if 0 <= page_num < len(pdf_reader.pages):
                pdf_writer.add_page(pdf_reader.pages[page_num])
        
        output = io.BytesIO()
        pdf_writer.write(output)
        output.seek(0)
        
        result_base64 = base64.b64encode(output.read()).decode('utf-8')
        return {"pdf_base64": result_base64, "message": "PDF split successfully"}

class PDFCompressorTool(FileProcessorTool):
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        # Basic PDF compression
        pdf_reader = PdfReader(io.BytesIO(content))
        pdf_writer = PdfWriter()
        
        for page in pdf_reader.pages:
            page.compress_content_streams()
            pdf_writer.add_page(page)
        
        output = io.BytesIO()
        pdf_writer.write(output)
        output.seek(0)
        
        result_base64 = base64.b64encode(output.read()).decode('utf-8')
        return {"pdf_base64": result_base64, "message": "PDF compressed"}

class ImageResizerTool(FileProcessorTool):
    async def process_file(self, content: bytes, width: int = 800, height: int = 600, **kwargs) -> Dict[str, Any]:
        nparr = np.frombuffer(content, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        resized = cv2.resize(img, (width, height), interpolation=cv2.INTER_AREA)
        
        _, buffer = cv2.imencode('.png', resized)
        result_base64 = base64.b64encode(buffer).decode('utf-8')
        
        return {"image_base64": result_base64, "message": "Image resized"}

class ImageCompressorTool(FileProcessorTool):
    async def process_file(self, content: bytes, quality: int = 85, **kwargs) -> Dict[str, Any]:
        img = Image.open(io.BytesIO(content))
        
        output = io.BytesIO()
        img.save(output, format='JPEG', quality=quality, optimize=True)
        output.seek(0)
        
        result_base64 = base64.b64encode(output.read()).decode('utf-8')
        return {"image_base64": result_base64, "message": "Image compressed"}

class ImageFormatConverterTool(FileProcessorTool):
    async def process_file(self, content: bytes, format: str = "PNG", **kwargs) -> Dict[str, Any]:
        img = Image.open(io.BytesIO(content))
        
        output = io.BytesIO()
        img.save(output, format=format.upper())
        output.seek(0)
        
        result_base64 = base64.b64encode(output.read()).decode('utf-8')
        return {"image_base64": result_base64, "message": f"Converted to {format}"}

class ImageEnhancerTool(FileProcessorTool):
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        nparr = np.frombuffer(content, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Apply enhancement
        enhanced = cv2.detailEnhance(img, sigma_s=10, sigma_r=0.15)
        
        _, buffer = cv2.imencode('.png', enhanced)
        result_base64 = base64.b64encode(buffer).decode('utf-8')
        
        return {"image_base64": result_base64, "message": "Image enhanced"}

class BackgroundRemoverTool(FileProcessorTool):
    async def process_file(self, content: bytes, **kwargs) -> Dict[str, Any]:
        nparr = np.frombuffer(content, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Simple background removal (mock for MVP)
        # In production, use AI models like U2-Net or rembg
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(gray, 240, 255, cv2.THRESH_BINARY_INV)
        
        result = cv2.bitwise_and(img, img, mask=mask)
        
        _, buffer = cv2.imencode('.png', result)
        result_base64 = base64.b64encode(buffer).decode('utf-8')
        
        return {"image_base64": result_base64, "message": "Background removed"}