from .base import BaseTool, FileProcessorTool
from typing import Dict, Any
import qrcode
import barcode
from barcode.writer import ImageWriter
import io
import base64
from datetime import datetime

class QRCodeGeneratorTool(BaseTool):
    async def execute(self, data: str, size: int = 10, **kwargs) -> Dict[str, Any]:
        qr = qrcode.QRCode(version=1, box_size=size, border=4)
        qr.add_data(data)
        qr.make(fit=True)
        
        img = qr.make_image(fill_color="black", back_color="white")
        
        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        
        result_base64 = base64.b64encode(buffer.read()).decode('utf-8')
        return {"qr_code_base64": result_base64, "data": data}

class BarcodeGeneratorTool(BaseTool):
    async def execute(self, data: str, barcode_type: str = "code128", **kwargs) -> Dict[str, Any]:
        try:
            barcode_class = barcode.get_barcode_class(barcode_type)
            barcode_instance = barcode_class(data, writer=ImageWriter())
            
            buffer = io.BytesIO()
            barcode_instance.write(buffer)
            buffer.seek(0)
            
            result_base64 = base64.b64encode(buffer.read()).decode('utf-8')
            return {"barcode_base64": result_base64, "type": barcode_type}
        except Exception as e:
            return {"error": str(e)}

class InvoiceGeneratorTool(BaseTool):
    async def execute(self, company_name: str, client_name: str, 
                     amount: float, items: str, **kwargs) -> Dict[str, Any]:
        # Generate simple invoice (text-based)
        invoice_date = datetime.now().strftime("%Y-%m-%d")
        invoice_number = f"INV-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        invoice_text = f"""
        INVOICE
        
        Invoice Number: {invoice_number}
        Date: {invoice_date}
        
        From: {company_name}
        To: {client_name}
        
        Items:
        {items}
        
        Total Amount: ${amount}
        
        Thank you for your business!
        """
        
        return {
            "invoice_text": invoice_text,
            "invoice_number": invoice_number,
            "amount": amount
        }

class BusinessNameGeneratorTool(BaseTool):
    async def execute(self, keywords: str, industry: str, **kwargs) -> Dict[str, Any]:
        # Simple name generator (in production, use AI)
        suffixes = ["Pro", "Hub", "Tech", "Solutions", "Labs", "AI", "Digital", "Cloud"]
        prefixes = ["Smart", "Quick", "Easy", "Power", "Elite", "Prime", "Ultra"]
        
        keyword_list = keywords.split(",")
        suggestions = []
        
        for kw in keyword_list[:3]:
            kw = kw.strip().capitalize()
            suggestions.append(f"{kw}{suffixes[len(kw) % len(suffixes)]}")
            suggestions.append(f"{prefixes[len(kw) % len(prefixes)]}{kw}")
        
        return {
            "suggestions": suggestions[:10],
            "industry": industry,
            "keywords": keywords
        }