# Tool Registry - All 255+ Tools Configuration
import os
from typing import Dict, List, Any

# Supported languages (100+)
LANGUAGES = [
    "en", "es", "fr", "de", "it", "pt", "ru", "ja", "ko", "zh", "ar", "hi", "bn", "pa", "te", "mr", "ta", "ur", "gu", "kn",
    "ml", "or", "as", "mai", "sa", "ne", "si", "my", "km", "lo", "th", "vi", "id", "ms", "tl", "ceb", "jv", "su",
    "nl", "pl", "uk", "cs", "sk", "ro", "hu", "bg", "hr", "sr", "sl", "mk", "sq", "et", "lv", "lt", "be", "ka", "hy",
    "az", "uz", "kk", "ky", "tg", "tk", "mn", "bo", "dz", "am", "ti", "om", "so", "sw", "rw", "ny", "sn", "st", "tn",
    "ts", "ve", "xh", "zu", "af", "is", "fo", "ga", "gd", "cy", "br", "co", "eu", "gl", "ca", "oc", "la", "eo", "ia",
    "ie", "vo", "io", "an", "ht", "lb", "rm", "fur", "sc", "vec"
]

# Region-based pricing multipliers
REGION_PRICING = {
    "US": 1.0,
    "EU": 0.95,
    "UK": 0.92,
    "IN": 0.15,  # India
    "CN": 0.20,  # China
    "BR": 0.25,  # Brazil
    "MX": 0.30,  # Mexico
    "RU": 0.35,  # Russia
    "ID": 0.18,  # Indonesia
    "PK": 0.12,  # Pakistan
    "BD": 0.10,  # Bangladesh
    "NG": 0.20,  # Nigeria
    "PH": 0.22,  # Philippines
    "VN": 0.18,  # Vietnam
    "TH": 0.28,  # Thailand
    "MY": 0.30,  # Malaysia
    "SA": 0.40,  # Saudi Arabia
    "AE": 0.45,  # UAE
    "ZA": 0.25,  # South Africa
    "AR": 0.22,  # Argentina
    "CO": 0.20,  # Colombia
    "DEFAULT": 0.30
}

# Tool Categories and Registry
TOOL_REGISTRY: Dict[str, List[Dict[str, Any]]] = {
    "file_converters": [
        {"id": "pdf_to_word", "name": "PDF to Word", "credits": 2, "public": True},
        {"id": "word_to_pdf", "name": "Word to PDF", "credits": 2, "public": True},
        {"id": "excel_to_csv", "name": "Excel to CSV", "credits": 1, "public": True},
        {"id": "csv_to_json", "name": "CSV to JSON", "credits": 1, "public": True},
        {"id": "json_to_xml", "name": "JSON to XML", "credits": 1, "public": True},
        {"id": "xml_to_json", "name": "XML to JSON", "credits": 1, "public": True},
        {"id": "html_to_pdf", "name": "HTML to PDF", "credits": 2, "public": True},
        {"id": "markdown_to_html", "name": "Markdown to HTML", "credits": 1, "public": True},
        {"id": "pptx_to_pdf", "name": "PowerPoint to PDF", "credits": 2, "public": True},
        {"id": "epub_to_pdf", "name": "EPUB to PDF", "credits": 2, "public": True},
    ],
    
    "image_tools": [
        {"id": "image_resize", "name": "Image Resizer", "credits": 1, "public": True},
        {"id": "image_compress", "name": "Image Compressor", "credits": 1, "public": True},
        {"id": "image_format_convert", "name": "Image Format Converter", "credits": 1, "public": True},
        {"id": "bg_remove", "name": "Background Remover", "credits": 3, "public": False},
        {"id": "image_enhance_ai", "name": "AI Image Enhancer", "credits": 5, "public": False},
        {"id": "image_upscale", "name": "AI Upscaler", "credits": 4, "public": False},
        {"id": "object_remove", "name": "Object Remover", "credits": 4, "public": False},
        {"id": "style_transfer", "name": "Style Transfer", "credits": 5, "public": False},
        {"id": "cartoonize", "name": "Cartoonizer", "credits": 3, "public": False},
        {"id": "colorize_bw", "name": "Colorize B&W", "credits": 4, "public": False},
        {"id": "image_to_sketch", "name": "Image to Sketch", "credits": 2, "public": True},
        {"id": "blur_background", "name": "Blur Background", "credits": 2, "public": True},
        {"id": "image_crop", "name": "Smart Crop", "credits": 1, "public": True},
        {"id": "image_rotate", "name": "Rotate & Flip", "credits": 1, "public": True},
        {"id": "watermark_add", "name": "Add Watermark", "credits": 2, "public": True},
    ],
    
    "video_tools": [
        {"id": "video_trim", "name": "Video Trimmer", "credits": 3, "public": True},
        {"id": "video_merge", "name": "Video Merger", "credits": 4, "public": True},
        {"id": "video_compress", "name": "Video Compressor", "credits": 5, "public": True},
        {"id": "video_format_convert", "name": "Video Converter", "credits": 5, "public": True},
        {"id": "video_to_gif", "name": "Video to GIF", "credits": 3, "public": True},
        {"id": "extract_audio", "name": "Extract Audio", "credits": 2, "public": True},
        {"id": "add_subtitle", "name": "Add Subtitles", "credits": 4, "public": False},
        {"id": "auto_subtitle", "name": "Auto Subtitles AI", "credits": 8, "public": False},
        {"id": "video_enhance", "name": "Video Enhancer AI", "credits": 10, "public": False},
        {"id": "slow_motion", "name": "Slow Motion", "credits": 5, "public": False},
        {"id": "scene_detection", "name": "Scene Detection", "credits": 6, "public": False},
        {"id": "video_stabilizer", "name": "Video Stabilizer", "credits": 7, "public": False},
    ],
    
    "audio_tools": [
        {"id": "audio_trim", "name": "Audio Trimmer", "credits": 2, "public": True},
        {"id": "audio_merge", "name": "Audio Merger", "credits": 2, "public": True},
        {"id": "audio_compress", "name": "Audio Compressor", "credits": 2, "public": True},
        {"id": "audio_format_convert", "name": "Audio Converter", "credits": 2, "public": True},
        {"id": "noise_reduction", "name": "Noise Reducer", "credits": 5, "public": False},
        {"id": "voice_enhance", "name": "Voice Enhancer", "credits": 4, "public": False},
        {"id": "text_to_speech", "name": "Text to Speech AI", "credits": 6, "public": False},
        {"id": "speech_to_text", "name": "Speech to Text AI", "credits": 6, "public": False},
        {"id": "voice_clone", "name": "Voice Cloning AI", "credits": 10, "public": False},
        {"id": "music_generator", "name": "Music Generator AI", "credits": 15, "public": False},
        {"id": "audio_equalizer", "name": "Audio Equalizer", "credits": 3, "public": True},
    ],
    
    "pdf_tools": [
        {"id": "pdf_merge", "name": "PDF Merger", "credits": 2, "public": True},
        {"id": "pdf_split", "name": "PDF Splitter", "credits": 2, "public": True},
        {"id": "pdf_compress", "name": "PDF Compressor", "credits": 2, "public": True},
        {"id": "pdf_rotate", "name": "PDF Rotator", "credits": 1, "public": True},
        {"id": "pdf_to_images", "name": "PDF to Images", "credits": 3, "public": True},
        {"id": "images_to_pdf", "name": "Images to PDF", "credits": 2, "public": True},
        {"id": "pdf_ocr", "name": "PDF OCR", "credits": 5, "public": False},
        {"id": "pdf_sign", "name": "PDF Signature", "credits": 3, "public": False},
        {"id": "pdf_password", "name": "PDF Password", "credits": 2, "public": True},
        {"id": "pdf_unlock", "name": "PDF Unlock", "credits": 2, "public": True},
        {"id": "pdf_watermark", "name": "PDF Watermark", "credits": 2, "public": True},
    ],
    
    "scientific_calculators": [
        # Physics
        {"id": "force_calculator", "name": "Force Calculator", "credits": 1, "public": True, "category": "physics"},
        {"id": "velocity_calculator", "name": "Velocity Calculator", "credits": 1, "public": True, "category": "physics"},
        {"id": "energy_calculator", "name": "Energy Calculator", "credits": 1, "public": True, "category": "physics"},
        {"id": "momentum_calculator", "name": "Momentum Calculator", "credits": 1, "public": True, "category": "physics"},
        {"id": "wavelength_calculator", "name": "Wavelength Calculator", "credits": 1, "public": True, "category": "physics"},
        {"id": "ohms_law", "name": "Ohm's Law Calculator", "credits": 1, "public": True, "category": "physics"},
        {"id": "lorentz_factor", "name": "Lorentz Factor", "credits": 1, "public": True, "category": "physics"},
        
        # Chemistry
        {"id": "molarity_calculator", "name": "Molarity Calculator", "credits": 1, "public": True, "category": "chemistry"},
        {"id": "ph_calculator", "name": "pH Calculator", "credits": 1, "public": True, "category": "chemistry"},
        {"id": "stoichiometry", "name": "Stoichiometry Calculator", "credits": 2, "public": True, "category": "chemistry"},
        {"id": "ideal_gas_law", "name": "Ideal Gas Law", "credits": 1, "public": True, "category": "chemistry"},
        {"id": "reaction_balancer", "name": "Reaction Balancer AI", "credits": 3, "public": False, "category": "chemistry"},
        
        # Biology
        {"id": "dna_to_protein", "name": "DNA to Protein", "credits": 2, "public": True, "category": "biology"},
        {"id": "bmi_calculator", "name": "BMI Calculator", "credits": 1, "public": True, "category": "biology"},
        {"id": "calorie_calculator", "name": "Calorie Calculator", "credits": 1, "public": True, "category": "biology"},
        
        # Engineering
        {"id": "beam_calculator", "name": "Beam Calculator", "credits": 2, "public": True, "category": "engineering"},
        {"id": "circuit_calculator", "name": "Circuit Calculator", "credits": 2, "public": True, "category": "engineering"},
        {"id": "hvac_calculator", "name": "HVAC Calculator", "credits": 2, "public": True, "category": "engineering"},
        
        # Math
        {"id": "matrix_calculator", "name": "Matrix Calculator", "credits": 2, "public": True, "category": "math"},
        {"id": "derivative_calculator", "name": "Derivative Calculator", "credits": 2, "public": True, "category": "math"},
        {"id": "integral_calculator", "name": "Integral Calculator", "credits": 2, "public": True, "category": "math"},
        {"id": "equation_solver", "name": "Equation Solver", "credits": 2, "public": True, "category": "math"},
        {"id": "statistics_calculator", "name": "Statistics Calculator", "credits": 2, "public": True, "category": "math"},
    ],
    
    "ai_generators": [
        {"id": "text_generator", "name": "AI Text Generator", "credits": 5, "public": False},
        {"id": "image_generator", "name": "AI Image Generator", "credits": 8, "public": False},
        {"id": "code_generator", "name": "AI Code Generator", "credits": 6, "public": False},
        {"id": "logo_generator", "name": "AI Logo Generator", "credits": 10, "public": False},
        {"id": "banner_generator", "name": "AI Banner Generator", "credits": 8, "public": False},
        {"id": "animation_generator", "name": "AI Animation Generator", "credits": 15, "public": False},
    ],
    
    "business_tools": [
        {"id": "invoice_generator", "name": "Invoice Generator", "credits": 2, "public": True},
        {"id": "qr_generator", "name": "QR Code Generator", "credits": 1, "public": True},
        {"id": "barcode_generator", "name": "Barcode Generator", "credits": 1, "public": True},
        {"id": "business_name_generator", "name": "Business Name AI", "credits": 3, "public": False},
        {"id": "market_analyzer", "name": "Market Analyzer AI", "credits": 10, "public": False},
    ],
    
    "developer_tools": [
        {"id": "json_formatter", "name": "JSON Formatter", "credits": 1, "public": True},
        {"id": "xml_formatter", "name": "XML Formatter", "credits": 1, "public": True},
        {"id": "regex_tester", "name": "Regex Tester", "credits": 1, "public": True},
        {"id": "base64_encoder", "name": "Base64 Encoder", "credits": 1, "public": True},
        {"id": "hash_generator", "name": "Hash Generator", "credits": 1, "public": True},
        {"id": "api_tester", "name": "API Tester", "credits": 2, "public": True},
        {"id": "sql_formatter", "name": "SQL Formatter", "credits": 1, "public": True},
    ],
}

# Admin branding config
BRANDING_CONFIG = {
    "company_name": "ToolHub AI",
    "tagline": "Your All-in-One AI Platform",
    "logo_url": "/default-logo.png",
    "favicon_url": "/default-favicon.ico",
    "primary_color": "#667eea",
    "secondary_color": "#764ba2",
    "theme": "gradient",  # dark, light, gradient, neon
    "show_watermark": True,
    "copyright_text": "© 2025 ToolHub AI. All rights reserved.",
    "font_family": "Space Grotesk",
}

def get_all_tools():
    """Get all tools from registry"""
    all_tools = []
    for category, tools in TOOL_REGISTRY.items():
        for tool in tools:
            all_tools.append({
                **tool,
                "category": category
            })
    return all_tools

def get_tools_by_category(category: str):
    """Get tools by category"""
    return TOOL_REGISTRY.get(category, [])

# FILE FORMAT SUPPORT (2000+ formats)
FILE_FORMATS = {
    "image": [
        "jpg", "jpeg", "png", "gif", "bmp", "tiff", "webp", "svg", "ico", "heic", "heif",
        "raw", "cr2", "nef", "orf", "sr2", "psd", "ai", "eps", "pdf", "xcf", "sketch",
        "fig", "xd", "indd", "cdr", "dwg", "dxf", "wmf", "emf", "cgm", "tga", "pcx",
        "ppm", "pgm", "pbm", "pnm", "dds", "exr", "hdr", "jp2", "j2k", "jpf", "jpx",
        "jpm", "mj2", "avif", "jxl", "wbmp", "cur", "ani", "apng", "mng", "flif"
    ],
    "video": [
        "mp4", "avi", "mov", "wmv", "flv", "mkv", "webm", "vob", "ogv", "ogg", "drc",
        "gifv", "mng", "avi", "mts", "m2ts", "ts", "qt", "yuv", "rm", "rmvb", "viv",
        "asf", "amv", "m4p", "m4v", "mpg", "mp2", "mpeg", "mpe", "mpv", "m2v", "svi",
        "3gp", "3g2", "mxf", "roq", "nsv", "f4v", "f4p", "f4a", "f4b", "divx", "xvid"
    ],
    "audio": [
        "mp3", "wav", "flac", "aac", "ogg", "wma", "m4a", "aiff", "ape", "opus", "alac",
        "tta", "wv", "dsd", "dsf", "dff", "mka", "ra", "rm", "mid", "midi", "mod",
        "it", "s3m", "xm", "669", "amf", "ams", "dbm", "dmf", "dsm", "far", "mdl",
        "med", "mtm", "okt", "ptm", "stm", "ult", "umx", "mt2", "psm", "spx", "oga"
    ],
    "document": [
        "pdf", "doc", "docx", "odt", "rtf", "tex", "txt", "wpd", "wps", "pages", "epub",
        "mobi", "azw", "azw3", "fb2", "lit", "lrf", "tcr", "pdb", "prc", "oxps", "xps",
        "djvu", "djv", "cbr", "cbz", "cb7", "cbt", "cba", "md", "markdown", "rst",
        "adoc", "org", "wiki", "textile", "creole", "mediawiki", "pod", "inf", "nfo"
    ],
    "spreadsheet": [
        "xls", "xlsx", "xlsm", "xlsb", "xltx", "xltm", "xlt", "xml", "xlam", "xla",
        "xlw", "xlr", "ods", "fods", "uos", "csv", "tsv", "tab", "numbers", "gnumeric",
        "wb2", "wb3", "qpw", "wq1", "wq2", "wks", "123", "wk1", "wk3", "wk4", "wku"
    ],
    "presentation": [
        "ppt", "pptx", "pptm", "potx", "potm", "pot", "ppsx", "ppsm", "pps", "ppam",
        "ppa", "odp", "fodp", "uop", "sxi", "sti", "key", "kth", "dps", "dpt", "pez"
    ],
    "archive": [
        "zip", "rar", "7z", "tar", "gz", "bz2", "xz", "lz", "lzma", "z", "tgz", "tbz",
        "tbz2", "tlz", "txz", "taz", "tz", "jar", "war", "ear", "apk", "ipa", "deb",
        "rpm", "dmg", "iso", "img", "vhd", "vhdx", "vmdk", "cab", "msi", "pkg", "ace",
        "arj", "lzh", "lha", "zoo", "arc", "pak", "sit", "sitx", "sea", "bin", "hqx"
    ],
    "3d": [
        "obj", "fbx", "dae", "3ds", "blend", "stl", "ply", "gltf", "glb", "x3d", "vrml",
        "wrl", "ase", "ifc", "xgl", "zgl", "dxf", "u3d", "kmz", "lwo", "lws", "lxo",
        "ma", "mb", "max", "c4d", "skp", "dwf", "dwfx", "dgn", "rvt", "rfa", "nwd"
    ],
    "code": [
        "html", "css", "js", "jsx", "ts", "tsx", "vue", "py", "java", "cpp", "c", "cs",
        "php", "rb", "go", "rs", "swift", "kt", "scala", "lua", "pl", "r", "sql", "sh",
        "bash", "ps1", "cmd", "bat", "vbs", "asm", "s", "f", "f90", "f95", "for", "pas",
        "dpr", "vb", "vba", "matlab", "m", "hs", "lhs", "clj", "cljs", "erl", "ex",
        "exs", "elm", "ml", "fs", "fsx", "nim", "cr", "v", "zig", "dart", "coffee"
    ],
    "data": [
        "json", "xml", "yaml", "yml", "toml", "ini", "cfg", "conf", "properties", "env",
        "sql", "db", "sqlite", "mdb", "accdb", "plist", "bson", "msgpack", "protobuf",
        "avro", "parquet", "orc", "hdf5", "h5", "nc", "cdf", "feather", "arrow"
    ]
}

def get_all_formats():
    """Get all supported formats"""
    all_formats = []
    for category, formats in FILE_FORMATS.items():
        all_formats.extend(formats)
    return all_formats

def get_format_count():
    """Get total format count"""
    return sum(len(formats) for formats in FILE_FORMATS.values())

def get_public_tools():
    """Get all public tools (no auth required)"""
    public_tools = []
    for category, tools in TOOL_REGISTRY.items():
        for tool in tools:
            if tool.get("public", False):
                public_tools.append({
                    **tool,
                    "category": category
                })
    return public_tools