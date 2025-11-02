from typing import Dict, Type
from .base import BaseTool
from .file_tools import (
    PDFMergerTool, PDFSplitterTool, PDFCompressorTool,
    ImageResizerTool, ImageCompressorTool, ImageFormatConverterTool,
    ImageEnhancerTool, BackgroundRemoverTool
)
from .calculator_tools import (
    ScientificCalculatorTool, ForceCalculatorTool, VelocityCalculatorTool,
    EnergyCalculatorTool, MomentumCalculatorTool, WavelengthCalculatorTool,
    OhmsLawCalculatorTool, MolarityCalculatorTool, BMICalculatorTool,
    CalorieCalculatorTool
)
from .ai_tools import (
    TextGeneratorTool, ImageGeneratorTool, CodeGeneratorTool, ChatBotTool
)
from .video_tools import (
    VideoTrimmerTool, VideoMergerTool, VideoCompressorTool,
    VideoFormatConverterTool, VideoToGIFTool, ExtractAudioTool,
    VideoStabilizerTool
)
from .audio_tools import (
    AudioTrimmerTool, AudioMergerTool, AudioCompressorTool,
    AudioFormatConverterTool, NoiseReductionTool, AudioEqualizerTool
)
from .advanced_calculators import (
    LorentzFactorCalculatorTool, ProjectileMotionTool, CentrifugalForceCalculatorTool,
    IdealGasLawCalculatorTool, PHCalculatorTool, ConcentrationDilutionTool,
    BeamDeflectionCalculatorTool, HVACLoadCalculatorTool, ElectricalPowerCalculatorTool,
    MatrixCalculatorTool, QuadraticSolverTool, StatisticsCalculatorTool,
    LoanCalculatorTool, InvestmentCalculatorTool, CurrencyConverterTool
)
from .business_tools import (
    QRCodeGeneratorTool, BarcodeGeneratorTool, InvoiceGeneratorTool,
    BusinessNameGeneratorTool
)
from .developer_tools import (
    JSONFormatterTool, XMLFormatterTool, RegexTesterTool,
    Base64EncoderTool, HashGeneratorTool, SQLFormatterTool,
    JSONToCSVTool, APITesterTool
)
from .converter_tools import (
    ImageToWebPTool, ImageToSVGTool, PDFToTextTool,
    MarkdownToHTMLTool
)
from .financial_calculators import (
    MortgageCalculatorTool, EMICalculatorTool, CompoundInterestCalculatorTool,
    SimpleInterestCalculatorTool, ROICalculatorTool, RetirementCalculatorTool,
    TaxCalculatorTool, SalaryCalculatorTool, BreakEvenCalculatorTool,
    DiscountCalculatorTool, TipCalculatorTool, DepreciationCalculatorTool
)
from .health_calculators import (
    BMRCalculatorTool, BodyFatCalculatorTool, IdealWeightCalculatorTool,
    WaterIntakeCalculatorTool, PregnancyDueDateCalculatorTool,
    OvulationCalculatorTool, BloodAlcoholCalculatorTool, SleepCalculatorTool
)
from .academic_calculators import (
    GPACalculatorTool, GradeCalculatorTool, PercentageCalculatorTool,
    AgeCalculatorTool, DateCalculatorTool, TimeCalculatorTool,
    FractionCalculatorTool
)
from .engineering_calculators import (
    ElectricalResistanceCalculatorTool, CapacitorCalculatorTool,
    InductorCalculatorTool, TransformerCalculatorTool,
    ThermodynamicsCalculatorTool, FluidMechanicsCalculatorTool,
    MaterialPropertiesCalculatorTool, OpticCalculatorTool
)
from .chemistry_calculators import (
    MolecularWeightCalculatorTool, StoichiometryCalculatorTool,
    GasLawsCalculatorTool, pHCalculatorAdvancedTool, RedoxCalculatorTool
)
from .universal_converter import UniversalFileConverterTool

# Import utility tools  
from .utility_tools import (
    URLEncoderTool, ColorConverterTool, TimestampConverterTool,
    UUIDGeneratorTool, PasswordGeneratorTool, IPLookupTool,
    CaseConverterTool, WordCounterTool, LoremIpsumGeneratorTool,
    MarkdownPreviewTool
)

# Import SEO, Data, and Network tools
from .seo_tools import (
    MetaTagGeneratorTool, SitemapGeneratorTool, RobotsGeneratorTool,
    KeywordDensityTool, BacklinkCheckerTool, PageSpeedAnalyzerTool,
    SchemaMarkupGeneratorTool, OpenGraphGeneratorTool,
    TwitterCardGeneratorTool, CanonicalURLGeneratorTool
)
from .data_tools import (
    CSVToJSONTool, JSONToYAMLTool, YAMLToJSONTool, XMLToJSONTool,
    DataValidatorTool, DataCompressorTool, DiffCheckerTool,
    DuplicateRemoverTool, ListSorterTool, RandomSelectorTool
)
from .network_tools import (
    SSLCheckerTool, DNSLookupTool, WHOISLookupTool, PortScannerTool,
    PingToolTool, TraceRouteTool, SubnetCalculatorTool,
    MACAddressLookupTool, HTTPHeaderAnalyzerTool, CertificateDecoderTool
)

# Import SaaS tools
from .saas_document_tools import (
    PDFPageExtractorTool, PDFPasswordProtectTool, PDFWatermarkTool,
    PDFPageRotateTool, PDFPageReorderTool, PDFBookmarkAddTool,
    PDFFormFillerTool, DocumentComparisonTool, DocumentTranslateTool,
    DocumentSummarizerTool
)
from .saas_image_tools import (
    ImageCropTool, ImageRotateTool, ImageFlipTool,
    ImageBrightnessAdjustTool, ImageContrastAdjustTool, ImageSaturationAdjustTool,
    ImageBlurTool, ImageSharpenTool, ImageGrayscaleTool, ImageSepiaTool,
    ImageBorderAddTool, ImageTextOverlayTool, ImageThumbnailGeneratorTool,
    ImageFormatConverterAdvancedTool, ImageExifDataTool
)
from .saas_video_tools import (
    VideoTrimAdvancedTool, VideoSpeedAdjustTool, VideoReversePlayTool,
    VideoRotateAdvancedTool, VideoVolumeAdjustTool, VideoMuteTool,
    VideoSubtitleAddTool, VideoWatermarkAddTool, VideoFilterApplyTool,
    VideoThumbnailExtractTool
)
from .saas_audio_tools import (
    AudioTrimAdvancedTool, AudioSpeedChangeTool, AudioPitchChangeTool,
    AudioNormalizeVolumeTool, AudioFadeInOutTool, AudioReversePlayTool,
    AudioSplitChannelsTool, AudioMergeChannelsTool, AudioVoiceIsolationTool,
    AudioBassBoostTool
)

class ToolRegistry:
    """Central registry for all tools"""
    
    _tools: Dict[str, Type[BaseTool]] = {}
    
    @classmethod
    def register(cls, tool_id: str, tool_class: Type[BaseTool], **config):
        """Register a tool"""
        cls._tools[tool_id] = {
            "class": tool_class,
            "config": config
        }
    
    @classmethod
    def get_tool(cls, tool_id: str) -> BaseTool:
        """Get tool instance"""
        if tool_id not in cls._tools:
            raise ValueError(f"Tool {tool_id} not found")
        
        tool_data = cls._tools[tool_id]
        tool_class = tool_data["class"]
        config = tool_data["config"]
        
        # Add tool_id to config
        config["tool_id"] = tool_id
        return tool_class(**config)
    
    @classmethod
    def list_tools(cls):
        """List all registered tools"""
        return list(cls._tools.keys())

# Register all tools
def init_tool_registry():
    # PDF Tools
    ToolRegistry.register("pdf_merge", PDFMergerTool, name="PDF Merger", credits=2, public=True, category="document")
    ToolRegistry.register("pdf_split", PDFSplitterTool, name="PDF Splitter", credits=2, public=True, category="document")
    ToolRegistry.register("pdf_compress", PDFCompressorTool, name="PDF Compressor", credits=2, public=True, category="document")
    ToolRegistry.register("pdf_to_text", PDFToTextTool, name="PDF to Text", credits=2, public=True, category="document")
    
    # Image Tools
    ToolRegistry.register("image_resize", ImageResizerTool, name="Image Resizer", credits=1, public=True)
    ToolRegistry.register("image_compress", ImageCompressorTool, name="Image Compressor", credits=1, public=True)
    ToolRegistry.register("image_format_convert", ImageFormatConverterTool, name="Image Converter", credits=1, public=True)
    ToolRegistry.register("image_enhance", ImageEnhancerTool, name="Image Enhancer", credits=2, public=True)
    ToolRegistry.register("bg_remove", BackgroundRemoverTool, name="Background Remover", credits=3, public=False)
    ToolRegistry.register("image_to_webp", ImageToWebPTool, name="Image to WebP", credits=1, public=True)
    ToolRegistry.register("image_to_svg", ImageToSVGTool, name="Image to SVG", credits=2, public=True)
    
    # Video Tools
    ToolRegistry.register("video_trim", VideoTrimmerTool, name="Video Trimmer", credits=3, public=True)
    ToolRegistry.register("video_merge", VideoMergerTool, name="Video Merger", credits=4, public=True)
    ToolRegistry.register("video_compress", VideoCompressorTool, name="Video Compressor", credits=5, public=True)
    ToolRegistry.register("video_convert", VideoFormatConverterTool, name="Video Converter", credits=5, public=True)
    ToolRegistry.register("video_to_gif", VideoToGIFTool, name="Video to GIF", credits=3, public=True)
    ToolRegistry.register("extract_audio", ExtractAudioTool, name="Extract Audio", credits=2, public=True)
    ToolRegistry.register("video_stabilize", VideoStabilizerTool, name="Video Stabilizer", credits=7, public=False)
    
    # Audio Tools
    ToolRegistry.register("audio_trim", AudioTrimmerTool, name="Audio Trimmer", credits=2, public=True)
    ToolRegistry.register("audio_merge", AudioMergerTool, name="Audio Merger", credits=2, public=True)
    ToolRegistry.register("audio_compress", AudioCompressorTool, name="Audio Compressor", credits=2, public=True)
    ToolRegistry.register("audio_convert", AudioFormatConverterTool, name="Audio Converter", credits=2, public=True)
    ToolRegistry.register("noise_reduction", NoiseReductionTool, name="Noise Reducer", credits=5, public=False)
    ToolRegistry.register("audio_equalizer", AudioEqualizerTool, name="Audio Equalizer", credits=3, public=True)
    
    # Basic Calculator Tools
    ToolRegistry.register("scientific_calculator", ScientificCalculatorTool, name="Scientific Calculator", credits=1, public=True)
    ToolRegistry.register("force_calculator", ForceCalculatorTool, name="Force Calculator", credits=1, public=True)
    ToolRegistry.register("velocity_calculator", VelocityCalculatorTool, name="Velocity Calculator", credits=1, public=True)
    ToolRegistry.register("energy_calculator", EnergyCalculatorTool, name="Energy Calculator", credits=1, public=True)
    ToolRegistry.register("momentum_calculator", MomentumCalculatorTool, name="Momentum Calculator", credits=1, public=True)
    ToolRegistry.register("wavelength_calculator", WavelengthCalculatorTool, name="Wavelength Calculator", credits=1, public=True)
    ToolRegistry.register("ohms_law", OhmsLawCalculatorTool, name="Ohm's Law Calculator", credits=1, public=True)
    ToolRegistry.register("molarity_calculator", MolarityCalculatorTool, name="Molarity Calculator", credits=1, public=True)
    ToolRegistry.register("bmi_calculator", BMICalculatorTool, name="BMI Calculator", credits=1, public=True)
    ToolRegistry.register("calorie_calculator", CalorieCalculatorTool, name="Calorie Calculator", credits=1, public=True)
    
    # Advanced Calculators
    ToolRegistry.register("lorentz_factor", LorentzFactorCalculatorTool, name="Lorentz Factor", credits=1, public=True)
    ToolRegistry.register("projectile_motion", ProjectileMotionTool, name="Projectile Motion", credits=2, public=True)
    ToolRegistry.register("centrifugal_force", CentrifugalForceCalculatorTool, name="Centrifugal Force", credits=1, public=True)
    ToolRegistry.register("ideal_gas_law", IdealGasLawCalculatorTool, name="Ideal Gas Law", credits=2, public=True)
    ToolRegistry.register("ph_calculator", PHCalculatorTool, name="pH Calculator", credits=1, public=True)
    ToolRegistry.register("concentration_dilution", ConcentrationDilutionTool, name="Dilution Calculator", credits=1, public=True)
    ToolRegistry.register("beam_deflection", BeamDeflectionCalculatorTool, name="Beam Deflection", credits=2, public=True)
    ToolRegistry.register("hvac_load", HVACLoadCalculatorTool, name="HVAC Load Calculator", credits=2, public=True)
    ToolRegistry.register("electrical_power", ElectricalPowerCalculatorTool, name="Power Calculator", credits=1, public=True)
    ToolRegistry.register("matrix_calculator", MatrixCalculatorTool, name="Matrix Calculator", credits=2, public=True)
    ToolRegistry.register("quadratic_solver", QuadraticSolverTool, name="Quadratic Solver", credits=2, public=True)
    ToolRegistry.register("statistics_calculator", StatisticsCalculatorTool, name="Statistics Calculator", credits=2, public=True)
    ToolRegistry.register("loan_calculator", LoanCalculatorTool, name="Loan Calculator", credits=1, public=True)
    ToolRegistry.register("investment_calculator", InvestmentCalculatorTool, name="Investment Calculator", credits=1, public=True)
    ToolRegistry.register("currency_converter", CurrencyConverterTool, name="Currency Converter", credits=1, public=True)
    
    # AI Tools
    ToolRegistry.register("text_generator", TextGeneratorTool, name="AI Text Generator", credits=5, public=False)
    ToolRegistry.register("image_generator", ImageGeneratorTool, name="AI Image Generator", credits=8, public=False)
    ToolRegistry.register("code_generator", CodeGeneratorTool, name="AI Code Generator", credits=6, public=False)
    ToolRegistry.register("chatbot", ChatBotTool, name="AI Chat", credits=1, public=True)
    
    # Business Tools
    ToolRegistry.register("qr_generator", QRCodeGeneratorTool, name="QR Code Generator", credits=1, public=True)
    ToolRegistry.register("barcode_generator", BarcodeGeneratorTool, name="Barcode Generator", credits=1, public=True)
    ToolRegistry.register("invoice_generator", InvoiceGeneratorTool, name="Invoice Generator", credits=2, public=True)
    ToolRegistry.register("business_name_generator", BusinessNameGeneratorTool, name="Business Name AI", credits=3, public=False)
    
    # Developer Tools
    ToolRegistry.register("json_formatter", JSONFormatterTool, name="JSON Formatter", credits=1, public=True)
    ToolRegistry.register("xml_formatter", XMLFormatterTool, name="XML Formatter", credits=1, public=True)
    ToolRegistry.register("regex_tester", RegexTesterTool, name="Regex Tester", credits=1, public=True)
    ToolRegistry.register("base64_encoder", Base64EncoderTool, name="Base64 Encoder", credits=1, public=True)
    ToolRegistry.register("hash_generator", HashGeneratorTool, name="Hash Generator", credits=1, public=True)
    ToolRegistry.register("sql_formatter", SQLFormatterTool, name="SQL Formatter", credits=1, public=True)
    ToolRegistry.register("json_to_csv", JSONToCSVTool, name="JSON to CSV", credits=1, public=True)
    ToolRegistry.register("api_tester", APITesterTool, name="API Tester", credits=2, public=True)
    
    # Converter Tools
    ToolRegistry.register("markdown_to_html", MarkdownToHTMLTool, name="Markdown to HTML", credits=1, public=True)
    
    # Financial Calculators
    ToolRegistry.register("mortgage_calculator", MortgageCalculatorTool, name="Mortgage Calculator", credits=1, public=True)
    ToolRegistry.register("emi_calculator", EMICalculatorTool, name="EMI Calculator", credits=1, public=True)
    ToolRegistry.register("compound_interest", CompoundInterestCalculatorTool, name="Compound Interest", credits=1, public=True)
    ToolRegistry.register("simple_interest", SimpleInterestCalculatorTool, name="Simple Interest", credits=1, public=True)
    ToolRegistry.register("roi_calculator", ROICalculatorTool, name="ROI Calculator", credits=1, public=True)
    ToolRegistry.register("retirement_calculator", RetirementCalculatorTool, name="Retirement Planner", credits=1, public=True)
    ToolRegistry.register("tax_calculator", TaxCalculatorTool, name="Tax Calculator", credits=1, public=True)
    ToolRegistry.register("salary_calculator", SalaryCalculatorTool, name="Salary Calculator", credits=1, public=True)
    ToolRegistry.register("break_even", BreakEvenCalculatorTool, name="Break Even Analysis", credits=1, public=True)
    ToolRegistry.register("discount_calculator", DiscountCalculatorTool, name="Discount Calculator", credits=1, public=True)
    ToolRegistry.register("tip_calculator", TipCalculatorTool, name="Tip Calculator", credits=1, public=True)
    ToolRegistry.register("depreciation_calculator", DepreciationCalculatorTool, name="Depreciation Calculator", credits=1, public=True)
    
    # Health Calculators
    ToolRegistry.register("bmr_calculator", BMRCalculatorTool, name="BMR Calculator", credits=1, public=True)
    ToolRegistry.register("body_fat_calculator", BodyFatCalculatorTool, name="Body Fat Calculator", credits=1, public=True)
    ToolRegistry.register("ideal_weight", IdealWeightCalculatorTool, name="Ideal Weight Calculator", credits=1, public=True)
    ToolRegistry.register("water_intake", WaterIntakeCalculatorTool, name="Water Intake Calculator", credits=1, public=True)
    ToolRegistry.register("pregnancy_calculator", PregnancyDueDateCalculatorTool, name="Pregnancy Due Date", credits=1, public=True)
    ToolRegistry.register("ovulation_calculator", OvulationCalculatorTool, name="Ovulation Calculator", credits=1, public=True)
    ToolRegistry.register("bac_calculator", BloodAlcoholCalculatorTool, name="BAC Calculator", credits=1, public=True)
    ToolRegistry.register("sleep_calculator", SleepCalculatorTool, name="Sleep Calculator", credits=1, public=True)
    
    # Academic Calculators
    ToolRegistry.register("gpa_calculator", GPACalculatorTool, name="GPA Calculator", credits=1, public=True)
    ToolRegistry.register("grade_calculator", GradeCalculatorTool, name="Grade Calculator", credits=1, public=True)
    ToolRegistry.register("percentage_calculator", PercentageCalculatorTool, name="Percentage Calculator", credits=1, public=True)
    ToolRegistry.register("age_calculator", AgeCalculatorTool, name="Age Calculator", credits=1, public=True)
    ToolRegistry.register("date_calculator", DateCalculatorTool, name="Date Calculator", credits=1, public=True)
    ToolRegistry.register("time_calculator", TimeCalculatorTool, name="Time Calculator", credits=1, public=True)
    ToolRegistry.register("fraction_calculator", FractionCalculatorTool, name="Fraction Calculator", credits=1, public=True)
    
    # Engineering Calculators
    ToolRegistry.register("electrical_resistance", ElectricalResistanceCalculatorTool, name="Resistance Calculator", credits=1, public=True)
    ToolRegistry.register("capacitor_calculator", CapacitorCalculatorTool, name="Capacitor Calculator", credits=1, public=True)
    ToolRegistry.register("inductor_calculator", InductorCalculatorTool, name="Inductor Calculator", credits=1, public=True)
    ToolRegistry.register("transformer_calculator", TransformerCalculatorTool, name="Transformer Calculator", credits=1, public=True)
    ToolRegistry.register("thermodynamics", ThermodynamicsCalculatorTool, name="Thermodynamics Calculator", credits=2, public=True)
    ToolRegistry.register("fluid_mechanics", FluidMechanicsCalculatorTool, name="Fluid Mechanics Calculator", credits=2, public=True)
    ToolRegistry.register("material_properties", MaterialPropertiesCalculatorTool, name="Material Properties Calculator", credits=2, public=True)
    ToolRegistry.register("optic_calculator", OpticCalculatorTool, name="Optics Calculator", credits=1, public=True)
    
    # Chemistry Calculators
    ToolRegistry.register("molecular_weight", MolecularWeightCalculatorTool, name="Molecular Weight Calculator", credits=1, public=True)
    ToolRegistry.register("stoichiometry", StoichiometryCalculatorTool, name="Stoichiometry Calculator", credits=2, public=True)
    ToolRegistry.register("gas_laws", GasLawsCalculatorTool, name="Gas Laws Calculator", credits=2, public=True)
    ToolRegistry.register("ph_advanced", pHCalculatorAdvancedTool, name="Advanced pH Calculator", credits=1, public=True)
    ToolRegistry.register("redox_calculator", RedoxCalculatorTool, name="Redox Calculator", credits=2, public=True)
    
    # Universal File Converter
    ToolRegistry.register("universal_converter", UniversalFileConverterTool, name="Universal File Converter", credits=5, public=True, category="converter")
    
    # Utility Tools
    ToolRegistry.register("url_encoder", URLEncoderTool, name="URL Encoder/Decoder", credits=1, public=True, category="utility")
    ToolRegistry.register("color_converter", ColorConverterTool, name="Color Converter", credits=1, public=True, category="utility")
    ToolRegistry.register("timestamp_converter", TimestampConverterTool, name="Timestamp Converter", credits=1, public=True, category="utility")
    ToolRegistry.register("uuid_generator", UUIDGeneratorTool, name="UUID Generator", credits=1, public=True, category="utility")
    ToolRegistry.register("password_generator", PasswordGeneratorTool, name="Password Generator", credits=1, public=True, category="utility")
    ToolRegistry.register("ip_lookup", IPLookupTool, name="IP Lookup", credits=1, public=True, category="utility")
    ToolRegistry.register("case_converter", CaseConverterTool, name="Case Converter", credits=1, public=True, category="utility")
    ToolRegistry.register("word_counter", WordCounterTool, name="Word Counter", credits=1, public=True, category="utility")
    ToolRegistry.register("lorem_generator", LoremIpsumGeneratorTool, name="Lorem Ipsum Generator", credits=1, public=True, category="utility")
    ToolRegistry.register("markdown_preview", MarkdownPreviewTool, name="Markdown Preview", credits=1, public=True, category="utility")
    
    # SEO Tools
    ToolRegistry.register("meta_tag_generator", MetaTagGeneratorTool, name="Meta Tag Generator", credits=1, public=True, category="seo")
    ToolRegistry.register("sitemap_generator", SitemapGeneratorTool, name="Sitemap Generator", credits=1, public=True, category="seo")
    ToolRegistry.register("robots_generator", RobotsGeneratorTool, name="Robots.txt Generator", credits=1, public=True, category="seo")
    ToolRegistry.register("keyword_density", KeywordDensityTool, name="Keyword Density Checker", credits=1, public=True, category="seo")
    ToolRegistry.register("backlink_checker", BacklinkCheckerTool, name="Backlink Checker", credits=2, public=True, category="seo")
    ToolRegistry.register("page_speed_analyzer", PageSpeedAnalyzerTool, name="Page Speed Analyzer", credits=2, public=True, category="seo")
    ToolRegistry.register("schema_markup", SchemaMarkupGeneratorTool, name="Schema Markup Generator", credits=1, public=True, category="seo")
    ToolRegistry.register("opengraph_generator", OpenGraphGeneratorTool, name="Open Graph Generator", credits=1, public=True, category="seo")
    ToolRegistry.register("twitter_card_generator", TwitterCardGeneratorTool, name="Twitter Card Generator", credits=1, public=True, category="seo")
    ToolRegistry.register("canonical_url_generator", CanonicalURLGeneratorTool, name="Canonical URL Generator", credits=1, public=True, category="seo")
    
    # Data Tools
    ToolRegistry.register("csv_to_json", CSVToJSONTool, name="CSV to JSON", credits=1, public=True, category="data")
    ToolRegistry.register("json_to_yaml", JSONToYAMLTool, name="JSON to YAML", credits=1, public=True, category="data")
    ToolRegistry.register("yaml_to_json", YAMLToJSONTool, name="YAML to JSON", credits=1, public=True, category="data")
    ToolRegistry.register("xml_to_json_converter", XMLToJSONTool, name="XML to JSON", credits=1, public=True, category="data")
    ToolRegistry.register("data_validator", DataValidatorTool, name="Data Validator", credits=1, public=True, category="data")
    ToolRegistry.register("data_compressor", DataCompressorTool, name="Data Compressor", credits=1, public=True, category="data")
    ToolRegistry.register("diff_checker", DiffCheckerTool, name="Text Diff Checker", credits=1, public=True, category="data")
    ToolRegistry.register("duplicate_remover", DuplicateRemoverTool, name="Duplicate Remover", credits=1, public=True, category="data")
    ToolRegistry.register("list_sorter", ListSorterTool, name="List Sorter", credits=1, public=True, category="data")
    ToolRegistry.register("random_selector", RandomSelectorTool, name="Random Selector", credits=1, public=True, category="data")
    
    # Network Tools
    ToolRegistry.register("ssl_checker", SSLCheckerTool, name="SSL Certificate Checker", credits=1, public=True, category="network")
    ToolRegistry.register("dns_lookup", DNSLookupTool, name="DNS Lookup", credits=1, public=True, category="network")
    ToolRegistry.register("whois_lookup", WHOISLookupTool, name="WHOIS Lookup", credits=1, public=True, category="network")
    ToolRegistry.register("port_scanner", PortScannerTool, name="Port Scanner", credits=2, public=True, category="network")
    ToolRegistry.register("ping_tool", PingToolTool, name="Ping Tool", credits=1, public=True, category="network")
    ToolRegistry.register("traceroute", TraceRouteTool, name="Traceroute", credits=1, public=True, category="network")
    ToolRegistry.register("subnet_calculator", SubnetCalculatorTool, name="Subnet Calculator", credits=1, public=True, category="network")
    ToolRegistry.register("mac_lookup", MACAddressLookupTool, name="MAC Address Lookup", credits=1, public=True, category="network")
    ToolRegistry.register("http_header_analyzer", HTTPHeaderAnalyzerTool, name="HTTP Header Analyzer", credits=1, public=True, category="network")
    ToolRegistry.register("certificate_decoder", CertificateDecoderTool, name="Certificate Decoder", credits=1, public=True, category="network")
    
    # SaaS Document Tools
    ToolRegistry.register("pdf_page_extractor", PDFPageExtractorTool, name="PDF Page Extractor", credits=2, public=True, category="saas_document")
    ToolRegistry.register("pdf_password_protect", PDFPasswordProtectTool, name="PDF Password Protect", credits=2, public=True, category="saas_document")
    ToolRegistry.register("pdf_watermark", PDFWatermarkTool, name="PDF Watermark", credits=2, public=True, category="saas_document")
    ToolRegistry.register("pdf_page_rotate", PDFPageRotateTool, name="PDF Page Rotate", credits=1, public=True, category="saas_document")
    ToolRegistry.register("pdf_page_reorder", PDFPageReorderTool, name="PDF Page Reorder", credits=2, public=True, category="saas_document")
    ToolRegistry.register("pdf_bookmark_add", PDFBookmarkAddTool, name="PDF Bookmark Add", credits=1, public=True, category="saas_document")
    ToolRegistry.register("pdf_form_filler", PDFFormFillerTool, name="PDF Form Filler", credits=2, public=True, category="saas_document")
    ToolRegistry.register("document_comparison", DocumentComparisonTool, name="Document Comparison", credits=2, public=True, category="saas_document")
    ToolRegistry.register("document_translate", DocumentTranslateTool, name="Document Translate", credits=3, public=True, category="saas_document")
    ToolRegistry.register("document_summarizer", DocumentSummarizerTool, name="Document Summarizer", credits=2, public=True, category="saas_document")
    
    # SaaS Image Tools
    ToolRegistry.register("image_crop", ImageCropTool, name="Image Crop", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_rotate", ImageRotateTool, name="Image Rotate", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_flip", ImageFlipTool, name="Image Flip", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_brightness", ImageBrightnessAdjustTool, name="Image Brightness Adjust", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_contrast", ImageContrastAdjustTool, name="Image Contrast Adjust", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_saturation", ImageSaturationAdjustTool, name="Image Saturation Adjust", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_blur", ImageBlurTool, name="Image Blur", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_sharpen", ImageSharpenTool, name="Image Sharpen", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_grayscale", ImageGrayscaleTool, name="Image Grayscale", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_sepia", ImageSepiaTool, name="Image Sepia", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_border", ImageBorderAddTool, name="Image Border Add", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_text_overlay", ImageTextOverlayTool, name="Image Text Overlay", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_thumbnail", ImageThumbnailGeneratorTool, name="Image Thumbnail Generator", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_format_advanced", ImageFormatConverterAdvancedTool, name="Image Format Converter", credits=1, public=True, category="saas_image")
    ToolRegistry.register("image_exif", ImageExifDataTool, name="Image EXIF Data", credits=1, public=True, category="saas_image")
    
    # SaaS Video Tools
    ToolRegistry.register("video_trim_advanced", VideoTrimAdvancedTool, name="Video Trim", credits=3, public=True, category="saas_video")
    ToolRegistry.register("video_speed_adjust", VideoSpeedAdjustTool, name="Video Speed Adjust", credits=2, public=True, category="saas_video")
    ToolRegistry.register("video_reverse", VideoReversePlayTool, name="Video Reverse", credits=3, public=True, category="saas_video")
    ToolRegistry.register("video_rotate_advanced", VideoRotateAdvancedTool, name="Video Rotate", credits=2, public=True, category="saas_video")
    ToolRegistry.register("video_volume_adjust", VideoVolumeAdjustTool, name="Video Volume Adjust", credits=1, public=True, category="saas_video")
    ToolRegistry.register("video_mute", VideoMuteTool, name="Video Mute", credits=1, public=True, category="saas_video")
    ToolRegistry.register("video_subtitle_add", VideoSubtitleAddTool, name="Video Add Subtitles", credits=2, public=True, category="saas_video")
    ToolRegistry.register("video_watermark_add", VideoWatermarkAddTool, name="Video Add Watermark", credits=2, public=True, category="saas_video")
    ToolRegistry.register("video_filter_apply", VideoFilterApplyTool, name="Video Apply Filter", credits=2, public=True, category="saas_video")
    ToolRegistry.register("video_thumbnail_extract", VideoThumbnailExtractTool, name="Video Extract Thumbnail", credits=1, public=True, category="saas_video")
    
    # SaaS Audio Tools
    ToolRegistry.register("audio_trim_advanced", AudioTrimAdvancedTool, name="Audio Trim", credits=2, public=True, category="saas_audio")
    ToolRegistry.register("audio_speed_change", AudioSpeedChangeTool, name="Audio Speed Change", credits=2, public=True, category="saas_audio")
    ToolRegistry.register("audio_pitch_change", AudioPitchChangeTool, name="Audio Pitch Change", credits=2, public=True, category="saas_audio")
    ToolRegistry.register("audio_normalize", AudioNormalizeVolumeTool, name="Audio Normalize Volume", credits=1, public=True, category="saas_audio")
    ToolRegistry.register("audio_fade", AudioFadeInOutTool, name="Audio Fade In/Out", credits=1, public=True, category="saas_audio")
    ToolRegistry.register("audio_reverse", AudioReversePlayTool, name="Audio Reverse", credits=2, public=True, category="saas_audio")
    ToolRegistry.register("audio_split_channels", AudioSplitChannelsTool, name="Audio Split Channels", credits=1, public=True, category="saas_audio")
    ToolRegistry.register("audio_merge_channels", AudioMergeChannelsTool, name="Audio Merge Channels", credits=1, public=True, category="saas_audio")
    ToolRegistry.register("audio_voice_isolation", AudioVoiceIsolationTool, name="Audio Voice Isolation", credits=3, public=True, category="saas_audio")
    ToolRegistry.register("audio_bass_boost", AudioBassBoostTool, name="Audio Bass Boost", credits=1, public=True, category="saas_audio")
    
    # Business Calculators
    ToolRegistry.register("profit_margin", ProfitMarginCalculatorTool, name="Profit Margin Calculator", credits=1, public=True, category="business")
    ToolRegistry.register("break_even_advanced", BreakEvenAdvancedTool, name="Break Even Analysis", credits=1, public=True, category="business")
    ToolRegistry.register("payback_period", PaybackPeriodCalculatorTool, name="Payback Period Calculator", credits=1, public=True, category="business")
    ToolRegistry.register("npv_calculator", NPVCalculatorTool, name="NPV Calculator", credits=2, public=True, category="business")
    ToolRegistry.register("irr_calculator", IRRCalculatorTool, name="IRR Calculator", credits=2, public=True, category="business")
    ToolRegistry.register("working_capital", WorkingCapitalTool, name="Working Capital Calculator", credits=1, public=True, category="business")
    ToolRegistry.register("inventory_turnover", InventoryTurnoverTool, name="Inventory Turnover", credits=1, public=True, category="business")
    ToolRegistry.register("debt_to_equity", DebtToEquityTool, name="Debt to Equity Ratio", credits=1, public=True, category="business")
    ToolRegistry.register("price_to_earnings", PriceToEarningsTool, name="P/E Ratio Calculator", credits=1, public=True, category="business")
    ToolRegistry.register("dividend_yield", DividendYieldTool, name="Dividend Yield Calculator", credits=1, public=True, category="business")
    
    # Crypto Tools
    ToolRegistry.register("crypto_portfolio", CryptoPortfolioTool, name="Crypto Portfolio Tracker", credits=2, public=True, category="crypto")
    ToolRegistry.register("crypto_converter", CryptoConverterTool, name="Crypto Converter", credits=1, public=True, category="crypto")
    ToolRegistry.register("crypto_profit_loss", CryptoProfitLossTool, name="Crypto Profit/Loss Calculator", credits=1, public=True, category="crypto")
    ToolRegistry.register("crypto_tax", CryptoTaxCalculatorTool, name="Crypto Tax Calculator", credits=2, public=True, category="crypto")
    ToolRegistry.register("wallet_validator", WalletAddressValidatorTool, name="Wallet Address Validator", credits=1, public=True, category="crypto")
    
    # Productivity Tools
    ToolRegistry.register("pomodoro_timer", PomodoroTimerTool, name="Pomodoro Timer", credits=1, public=True, category="productivity")
    ToolRegistry.register("task_prioritizer", TaskPrioritizerTool, name="Task Prioritizer", credits=1, public=True, category="productivity")
    ToolRegistry.register("meeting_cost", MeetingCostCalculatorTool, name="Meeting Cost Calculator", credits=1, public=True, category="productivity")
    ToolRegistry.register("reading_time_estimator", ReadingTimeEstimatorTool, name="Reading Time Estimator", credits=1, public=True, category="productivity")
    ToolRegistry.register("goal_tracker", GoalTrackerTool, name="Goal Progress Tracker", credits=1, public=True, category="productivity")
    
    # Lifestyle Tools
    ToolRegistry.register("biorhythm", BiorhythmCalculatorTool, name="Biorhythm Calculator", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("lucky_numbers", LuckNumberGeneratorTool, name="Lucky Number Generator", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("zodiac_compatibility", ZodiacCompatibilityTool, name="Zodiac Compatibility", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("numerology", NumerologyCalculatorTool, name="Numerology Calculator", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("dream_interpreter", DreamInterpreterTool, name="Dream Interpreter", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("recipe_scaler", RecipeScalerTool, name="Recipe Scaler", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("cocktail_generator", CocktailRecipeGeneratorTool, name="Cocktail Recipe Generator", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("pet_age_calculator", PetAgeCalculatorTool, name="Pet Age Calculator", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("travel_budget", TravelBudgetCalculatorTool, name="Travel Budget Calculator", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("fitness_calorie", FitnessCalorieTrackerTool, name="Fitness Calorie Tracker", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("body_water", BodyWaterCalculatorTool, name="Body Water Calculator", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("carbon_footprint", CarbonFootprintCalculatorTool, name="Carbon Footprint Calculator", credits=1, public=True, category="lifestyle")
    ToolRegistry.register("team_generator", RandomTeamGeneratorTool, name="Random Team Generator", credits=1, public=True, category="lifestyle")

# Import Business, Crypto, Productivity tools
from .business_calculators import *
from .crypto_tools import *
from .productivity_tools import *
from .lifestyle_tools import *
