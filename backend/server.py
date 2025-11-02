from fastapi import FastAPI, APIRouter, Depends, HTTPException, status, UploadFile, File, Form, Request
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import List, Optional, Dict, Any
import uuid
from datetime import datetime, timezone, timedelta
from passlib.context import CryptContext
from jose import JWTError, jwt
import base64
import io
from PIL import Image
import cv2
import numpy as np
from PyPDF2 import PdfReader, PdfWriter
import aiofiles
from emergentintegrations.llm.chat import LlmChat, UserMessage
from emergentintegrations.llm.openai.image_generation import OpenAIImageGeneration

# Import modular tool system
try:
    from tools.registry import ToolRegistry, init_tool_registry
    init_tool_registry()
    TOOLS_LOADED = True
except Exception as e:
    print(f"Tools module not loaded: {e}")
    TOOLS_LOADED = False

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Sync tools from ToolRegistry to database
async def sync_tools_to_database():
    """Sync all tools from ToolRegistry to MongoDB"""
    if not TOOLS_LOADED:
        return
    
    try:
        all_tool_ids = ToolRegistry.list_tools()
        print(f"📊 Syncing {len(all_tool_ids)} tools to database...")
        
        for tool_id in all_tool_ids:
            try:
                tool = ToolRegistry.get_tool(tool_id)
                tool_doc = {
                    "id": tool_id,
                    "name": tool.name,
                    "credits": tool.credits,
                    "public": getattr(tool, 'public', True),
                    "category": getattr(tool, 'category', 'uncategorized'),
                    "description": getattr(tool, 'description', ''),
                    "enabled": True
                }
                
                await db.tools.update_one(
                    {"id": tool_id},
                    {"$set": tool_doc},
                    upsert=True
                )
            except Exception as e:
                print(f"Error syncing tool {tool_id}: {e}")
        
        count = await db.tools.count_documents({})
        print(f"✅ Database sync complete: {count} tools in database")
    except Exception as e:
        print(f"❌ Tool sync failed: {e}")

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

# JWT settings
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 1440))
EMERGENT_LLM_KEY = os.getenv("EMERGENT_LLM_KEY")
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "/tmp/toolhub_uploads")
Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)

# Create the main app
app = FastAPI()
api_router = APIRouter(prefix="/api")


@app.on_event("startup")
async def startup_event():
    """Initialize database and sync tools on startup"""
    await sync_tools_to_database()


# ========== MODELS ==========

class User(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: EmailStr
    full_name: str
    plan_id: str = "free"
    language: str = "en"
    country: str = "US"
    credits: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class Plan(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    name: str
    price: float
    features: List[str]
    limits: Dict[str, Any]
    monthly_credits: int

class ToolUsage(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    tool_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    credits_used: int
    status: str

class Tool(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str
    name: str
    category: str
    description: str
    free_available: bool
    premium_required: bool

class AdminStats(BaseModel):
    total_users: int
    active_users: int
    total_tools_used: int
    revenue: float
    api_usage: Dict[str, int]

# ========== AUTH HELPERS ==========

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        token_data = TokenData(email=email)
    except JWTError:
        raise credentials_exception
    
    user = await db.users.find_one({"email": token_data.email}, {"_id": 0})
    if user is None:
        raise credentials_exception
    return User(**user)

async def get_user_plan(user: User) -> Plan:
    plan = await db.plans.find_one({"id": user.plan_id}, {"_id": 0})
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    return Plan(**plan)

# Plan-based API routing logic
async def check_user_access(user: User, tool_name: str, credits_required: int = 1):
    plan = await get_user_plan(user)
    
    # Check if user has enough credits
    if user.credits < credits_required:
        raise HTTPException(
            status_code=403,
            detail="Insufficient credits. Please upgrade your plan or purchase more credits."
        )
    
    return plan

async def deduct_credits(user: User, credits: int, tool_name: str):
    # Deduct credits
    await db.users.update_one(
        {"email": user.email},
        {"$inc": {"credits": -credits}}
    )
    
    # Log usage
    usage = ToolUsage(
        user_id=user.id,
        tool_name=tool_name,
        credits_used=credits,
        status="success"
    )
    await db.tool_usage.insert_one(usage.model_dump())

# ========== AUTH ROUTES ==========

@api_router.post("/auth/register", response_model=User)
async def register(user_data: UserCreate):
    # Check if user exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create user
    hashed_password = get_password_hash(user_data.password)
    user = User(
        email=user_data.email,
        full_name=user_data.full_name,
        plan_id="free",
        credits=50  # Free tier gets 50 credits
    )
    
    user_dict = user.model_dump()
    user_dict["hashed_password"] = hashed_password
    user_dict["created_at"] = user_dict["created_at"].isoformat()
    
    await db.users.insert_one(user_dict)
    return user

@api_router.post("/auth/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = await db.users.find_one({"email": form_data.username})
    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": user["email"]})
    return {"access_token": access_token, "token_type": "bearer"}

@api_router.get("/auth/me", response_model=User)
async def get_me(current_user: User = Depends(get_current_user)):
    return current_user

# ========== PLANS ROUTES ==========

@api_router.get("/plans", response_model=List[Plan])
async def get_plans():
    plans = await db.plans.find({}, {"_id": 0}).to_list(100)
    return plans

@api_router.post("/plans/upgrade")
async def upgrade_plan(plan_id: str, current_user: User = Depends(get_current_user)):
    plan = await db.plans.find_one({"id": plan_id}, {"_id": 0})
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")
    
    # Update user plan
    await db.users.update_one(
        {"email": current_user.email},
        {"$set": {"plan_id": plan_id}, "$inc": {"credits": plan["monthly_credits"]}}
    )
    
    return {"message": "Plan upgraded successfully", "plan": plan}

# ========== AI TOOLS ROUTES ==========

@api_router.post("/tools/image/generate")
async def generate_image(
    prompt: str = Form(...),
    current_user: User = Depends(get_current_user)
):
    plan = await check_user_access(current_user, "image_generation", credits_required=5)
    
    try:
        # Use advanced API for premium users
        if plan.id != "free":
            image_gen = OpenAIImageGeneration(api_key=EMERGENT_LLM_KEY)
            images = await image_gen.generate_images(
                prompt=prompt,
                model="gpt-image-1",
                number_of_images=1
            )
            
            if images and len(images) > 0:
                image_base64 = base64.b64encode(images[0]).decode('utf-8')
                await deduct_credits(current_user, 5, "image_generation")
                return {"image_base64": image_base64, "model": "gpt-image-1", "tier": "premium"}
        else:
            # Free tier - return mock response
            await deduct_credits(current_user, 1, "image_generation")
            return {
                "message": "Free tier: Image generation limited. Upgrade to Pro for AI-powered generation.",
                "tier": "free",
                "upgrade_url": "/plans"
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Image generation failed: {str(e)}")

@api_router.post("/tools/image/remove-background")
async def remove_background(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):
    plan = await check_user_access(current_user, "background_removal", credits_required=3)
    
    try:
        contents = await file.read()
        
        if plan.id != "free":
            # Premium: AI-powered background removal (mocked)
            nparr = np.frombuffer(contents, np.uint8)
            img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            # Mock processing
            _, buffer = cv2.imencode('.png', img)
            result_base64 = base64.b64encode(buffer).decode('utf-8')
            
            await deduct_credits(current_user, 3, "background_removal")
            return {"image_base64": result_base64, "tier": "premium"}
        else:
            # Free tier
            await deduct_credits(current_user, 1, "background_removal")
            return {
                "message": "Free tier: Basic processing only. Upgrade for AI background removal.",
                "tier": "free"
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/tools/image/enhance")
async def enhance_image(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):
    plan = await check_user_access(current_user, "image_enhance", credits_required=2)
    
    try:
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if plan.id != "free":
            # Premium: Advanced AI enhancement
            enhanced = cv2.detailEnhance(img, sigma_s=10, sigma_r=0.15)
        else:
            # Free: Basic enhancement
            enhanced = cv2.convertScaleAbs(img, alpha=1.2, beta=10)
        
        _, buffer = cv2.imencode('.png', enhanced)
        result_base64 = base64.b64encode(buffer).decode('utf-8')
        
        await deduct_credits(current_user, 2 if plan.id != "free" else 1, "image_enhance")
        return {"image_base64": result_base64, "tier": plan.id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/tools/pdf/merge")
async def merge_pdfs(
    files: List[UploadFile] = File(...),
    current_user: User = Depends(get_current_user)
):
    plan = await check_user_access(current_user, "pdf_merge", credits_required=2)
    
    try:
        pdf_writer = PdfWriter()
        
        for file in files:
            contents = await file.read()
            pdf_reader = PdfReader(io.BytesIO(contents))
            for page in pdf_reader.pages:
                pdf_writer.add_page(page)
        
        output = io.BytesIO()
        pdf_writer.write(output)
        output.seek(0)
        
        result_base64 = base64.b64encode(output.read()).decode('utf-8')
        await deduct_credits(current_user, 2, "pdf_merge")
        
        return {"pdf_base64": result_base64, "message": "PDFs merged successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/tools/pdf/split")
async def split_pdf(
    file: UploadFile = File(...),
    pages: str = Form(...),
    current_user: User = Depends(get_current_user)
):
    plan = await check_user_access(current_user, "pdf_split", credits_required=2)
    
    try:
        contents = await file.read()
        pdf_reader = PdfReader(io.BytesIO(contents))
        
        page_ranges = [int(p.strip()) for p in pages.split(",")]
        pdf_writer = PdfWriter()
        
        for page_num in page_ranges:
            if 0 <= page_num < len(pdf_reader.pages):
                pdf_writer.add_page(pdf_reader.pages[page_num])
        
        output = io.BytesIO()
        pdf_writer.write(output)
        output.seek(0)
        
        result_base64 = base64.b64encode(output.read()).decode('utf-8')
        await deduct_credits(current_user, 2, "pdf_split")
        
        return {"pdf_base64": result_base64, "message": "PDF split successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/tools/text/ai-chat")
async def ai_chat(
    message: str = Form(...),
    current_user: User = Depends(get_current_user)
):
    plan = await check_user_access(current_user, "ai_chat", credits_required=1)
    
    try:
        if plan.id != "free":
            # Premium: GPT-4o
            chat = LlmChat(
                api_key=EMERGENT_LLM_KEY,
                session_id=f"user_{current_user.id}",
                system_message="You are a helpful AI assistant for ToolHub AI."
            ).with_model("openai", "gpt-4o")
        else:
            # Free: GPT-4o-mini
            chat = LlmChat(
                api_key=EMERGENT_LLM_KEY,
                session_id=f"user_{current_user.id}",
                system_message="You are a helpful AI assistant for ToolHub AI."
            ).with_model("openai", "gpt-4o-mini")
        
        user_message = UserMessage(text=message)
        response = await chat.send_message(user_message)
        
        await deduct_credits(current_user, 1, "ai_chat")
        return {"response": response, "model": "gpt-4o" if plan.id != "free" else "gpt-4o-mini"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.post("/tools/calculator/scientific")
async def scientific_calculator(
    expression: str = Form(...),
    current_user: User = Depends(get_current_user)
):
    plan = await check_user_access(current_user, "calculator", credits_required=1)
    
    try:
        # Safe evaluation
        allowed_chars = set("0123456789+-*/().^ ")
        if not all(c in allowed_chars for c in expression):
            raise HTTPException(status_code=400, detail="Invalid expression")
        
        result = eval(expression.replace("^", "**"))
        await deduct_credits(current_user, 1, "calculator")
        
        return {"result": result, "expression": expression}
    except Exception as e:
        raise HTTPException(status_code=400, detail="Invalid calculation")

# ========== TOOLS CATALOG ==========


# ========== MODULAR TOOL SYSTEM ==========

@api_router.post("/tools/{tool_id}/execute")
async def execute_modular_tool(
    tool_id: str,
    request: Request,
    file: Optional[UploadFile] = File(None),
    files: Optional[List[UploadFile]] = File(None)
):
    """Universal tool execution endpoint for modular tools"""
    if not TOOLS_LOADED:
        raise HTTPException(status_code=503, detail="Tool system not available")
    
    # Get current user if token is provided
    current_user = None
    auth_header = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]
        try:
            payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
            email: str = payload.get("sub")
            if email:
                user_data = await db.users.find_one({"email": email}, {"_id": 0})
                if user_data:
                    current_user = User(**user_data)
        except:
            pass
    
    try:
        # Get tool instance
        tool = ToolRegistry.get_tool(tool_id)
        
        # Check access
        if not tool.public and not current_user:
            raise HTTPException(status_code=401, detail="Authentication required for this tool")
        
        if not tool.public and current_user:
            if not tool.validate_access(current_user.plan_id):
                raise HTTPException(status_code=403, detail="Upgrade plan to access this tool")
            
            # Check credits
            if current_user.credits < tool.credits:
                raise HTTPException(status_code=403, detail="Insufficient credits")
        
        # Get form data
        form_data = await request.form()
        params = {k: v for k, v in form_data.items() if k not in ['file', 'files']}
        
        # Execute tool
        if files:
            result = await tool.execute(files=files, **params)
        elif file:
            result = await tool.execute(file=file, **params)
        else:
            result = await tool.execute(**params)
        
        # Deduct credits if authenticated
        if current_user:
            await db.users.update_one(
                {"email": current_user.email},
                {"$inc": {"credits": -tool.credits}}
            )
            
            # Log usage
            await db.tool_usage.insert_one({
                "id": str(uuid.uuid4()),
                "user_id": current_user.id,
                "tool_id": tool_id,
                "tool_name": tool.name,
                "credits_used": tool.credits,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "status": "success"
            })
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@api_router.get("/tools/list")
async def list_modular_tools(request: Request):
    """List all modular tools"""
    if not TOOLS_LOADED:
        return {"tools": [], "message": "Tool system not loaded"}
    
    # Get current user if token is provided in headers
    current_user = None
    auth_header = request.headers.get("Authorization")
    if auth_header and auth_header.startswith("Bearer "):
        token = auth_header.split(" ")[1]
        try:
            payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
            email: str = payload.get("sub")
            if email:
                user_data = await db.users.find_one({"email": email}, {"_id": 0})
                if user_data:
                    current_user = User(**user_data)
        except:
            pass  # Invalid token, continue as unauthenticated user
    
    all_tools = ToolRegistry.list_tools()
    tools_info = []
    
    for tool_id in all_tools:
        try:
            tool = ToolRegistry.get_tool(tool_id)
            tools_info.append({
                "id": tool_id,
                "name": tool.name,
                "credits": tool.credits,
                "public": tool.public,
                "has_access": tool.public or (current_user and current_user.plan_id in ['pro', 'business', 'enterprise'])
            })
        except:
            pass
    
    return {"tools": tools_info, "total": len(tools_info)}


@api_router.get("/tools", response_model=List[Tool])
async def get_tools():
    tools = await db.tools.find({}, {"_id": 0}).to_list(1000)
    return tools

# ========== USER DASHBOARD ==========

@api_router.get("/dashboard/usage")
async def get_user_usage(current_user: User = Depends(get_current_user)):
    usage = await db.tool_usage.find(
        {"user_id": current_user.id},
        {"_id": 0}
    ).sort("timestamp", -1).to_list(100)
    
    return {"usage": usage, "credits_remaining": current_user.credits}

@api_router.get("/dashboard/stats")
async def get_user_stats(current_user: User = Depends(get_current_user)):
    total_usage = await db.tool_usage.count_documents({"user_id": current_user.id})
    plan = await get_user_plan(current_user)
    
    return {
        "total_tools_used": total_usage,
        "credits_remaining": current_user.credits,
        "plan": plan.model_dump(),
        "member_since": current_user.created_at
    }

# ========== ADMIN ROUTES ==========

@api_router.get("/admin/stats", response_model=AdminStats)
async def get_admin_stats(current_user: User = Depends(get_current_user)):
    # Check if admin (for MVP, we'll skip role check)
    total_users = await db.users.count_documents({})
    total_usage = await db.tool_usage.count_documents({})
    
    # Get API usage breakdown
    pipeline = [
        {"$group": {"_id": "$tool_name", "count": {"$sum": 1}}}
    ]
    usage_breakdown = await db.tool_usage.aggregate(pipeline).to_list(100)
    api_usage = {item["_id"]: item["count"] for item in usage_breakdown}
    
    return AdminStats(
        total_users=total_users,
        active_users=total_users,
        total_tools_used=total_usage,
        revenue=0.0,
        api_usage=api_usage
    )

@api_router.get("/admin/users")
async def get_all_users(current_user: User = Depends(get_current_user)):
    users = await db.users.find({}, {"_id": 0, "hashed_password": 0}).to_list(1000)
    return {"users": users}

@api_router.post("/admin/tools/toggle")
async def toggle_tool(
    tool_id: str = Form(...),
    enabled: bool = Form(...),
    current_user: User = Depends(get_current_user)
):
    await db.tools.update_one(
        {"id": tool_id},
        {"$set": {"enabled": enabled}}
    )
    return {"message": "Tool status updated"}


# ========== ADMIN PRICING MANAGEMENT ==========

class ToolPricing(BaseModel):
    tool_id: str
    tool_name: str
    credits: int = 1
    custom_price_usd: Optional[float] = None
    custom_price_inr: Optional[float] = None
    enabled: bool = True
    category: str = "general"

class PlanPricing(BaseModel):
    plan_id: str
    plan_name: str
    monthly_price_usd: float
    yearly_price_usd: float
    monthly_price_inr: float
    yearly_price_inr: float
    credits: int
    features: List[str]
    enabled: bool = True

@api_router.get("/admin/pricing/tools")
async def get_all_tool_pricing(current_user: User = Depends(get_current_user)):
    """Get pricing for all tools"""
    # Get all registered tools
    all_tools = ToolRegistry.list_tools()
    
    tool_pricing_list = []
    for tool_id in all_tools:
        # Get tool from registry
        try:
            tool = ToolRegistry.get_tool(tool_id)
            # Check if custom pricing exists in DB
            custom_pricing = await db.tool_pricing.find_one({"tool_id": tool_id}, {"_id": 0})
            
            if custom_pricing:
                tool_pricing_list.append(custom_pricing)
            else:
                # Return default pricing
                tool_pricing_list.append({
                    "tool_id": tool_id,
                    "tool_name": tool.name,
                    "credits": tool.credits,
                    "custom_price_usd": None,
                    "custom_price_inr": None,
                    "enabled": True,
                    "category": getattr(tool, 'category', 'general')
                })
        except:
            continue
    
    return {"tools": tool_pricing_list, "total": len(tool_pricing_list)}

@api_router.put("/admin/pricing/tool/{tool_id}")
async def update_tool_pricing(
    tool_id: str,
    pricing: ToolPricing,
    current_user: User = Depends(get_current_user)
):
    """Update pricing for a specific tool"""
    # Update or insert tool pricing
    await db.tool_pricing.update_one(
        {"tool_id": tool_id},
        {"$set": pricing.dict()},
        upsert=True
    )
    
    return {"message": f"Pricing updated for {tool_id}", "pricing": pricing.dict()}

@api_router.get("/admin/pricing/plans")
async def get_all_plan_pricing(current_user: User = Depends(get_current_user)):
    """Get all subscription plan pricing"""
    plans = await db.plans.find({}, {"_id": 0}).to_list(100)
    return {"plans": plans}

@api_router.put("/admin/pricing/plan/{plan_id}")
async def update_plan_pricing(
    plan_id: str,
    pricing: PlanPricing,
    current_user: User = Depends(get_current_user)
):
    """Update pricing for a specific plan"""
    await db.plans.update_one(
        {"id": plan_id},
        {"$set": pricing.dict()},
        upsert=True
    )
    
    return {"message": f"Plan pricing updated for {plan_id}", "pricing": pricing.dict()}

@api_router.post("/admin/pricing/country-rates")
async def update_country_rates(
    country_rates: dict,
    current_user: User = Depends(get_current_user)
):
    """Update currency conversion rates for country-based pricing"""
    await db.settings.update_one(
        {"key": "country_rates"},
        {"$set": {"key": "country_rates", "rates": country_rates}},
        upsert=True
    )
    
    return {"message": "Country rates updated", "rates": country_rates}

@api_router.get("/admin/pricing/country-rates")
async def get_country_rates(current_user: User = Depends(get_current_user)):
    """Get currency conversion rates"""
    rates = await db.settings.find_one({"key": "country_rates"}, {"_id": 0})
    
    if not rates:
        # Default rates
        default_rates = {
            "USD": 1.0,
            "INR": 83.0,
            "EUR": 0.92,
            "GBP": 0.79,
            "CAD": 1.36
        }
        return {"rates": default_rates}
    
    return {"rates": rates.get("rates", {})}


# ========== INITIALIZE DATA ==========

@api_router.post("/admin/init-data")
async def initialize_data():
    # Initialize plans
    plans = [
        {
            "id": "free",
            "name": "Free",
            "price": 0.0,
            "features": ["50 MB/day limit", "Basic tools", "Watermark", "Community support"],
            "limits": {"daily_mb": 50, "ai_requests": 10},
            "monthly_credits": 50
        },
        {
            "id": "pro",
            "name": "Pro",
            "price": 9.99,
            "features": ["10 GB storage", "Full AI tools", "No watermark", "Priority support"],
            "limits": {"storage_gb": 10, "ai_requests": 1000},
            "monthly_credits": 500
        },
        {
            "id": "business",
            "name": "Business",
            "price": 29.99,
            "features": ["100 GB storage", "All tools", "Team accounts", "Fast compute"],
            "limits": {"storage_gb": 100, "ai_requests": 10000},
            "monthly_credits": 2000
        },
        {
            "id": "enterprise",
            "name": "Enterprise",
            "price": 99.99,
            "features": ["Unlimited", "White-label", "API access", "SLA support"],
            "limits": {"storage_gb": -1, "ai_requests": -1},
            "monthly_credits": 10000
        }
    ]
    
    for plan in plans:
        await db.plans.update_one({"id": plan["id"]}, {"$set": plan}, upsert=True)
    
    # Initialize tools
    tools = [
        {"id": "img_gen", "name": "AI Image Generator", "category": "image", "description": "Generate images with AI", "free_available": False, "premium_required": True},
        {"id": "bg_remove", "name": "Background Remover", "category": "image", "description": "Remove backgrounds from images", "free_available": True, "premium_required": False},
        {"id": "img_enhance", "name": "Image Enhancer", "category": "image", "description": "Enhance image quality", "free_available": True, "premium_required": False},
        {"id": "pdf_merge", "name": "PDF Merger", "category": "document", "description": "Merge multiple PDFs", "free_available": True, "premium_required": False},
        {"id": "pdf_split", "name": "PDF Splitter", "category": "document", "description": "Split PDF pages", "free_available": True, "premium_required": False},
        {"id": "ai_chat", "name": "AI Chat Assistant", "category": "ai", "description": "Chat with AI", "free_available": True, "premium_required": False},
        {"id": "calculator", "name": "Scientific Calculator", "category": "utility", "description": "Advanced calculations", "free_available": True, "premium_required": False},
    ]
    
    for tool in tools:
        await db.tools.update_one({"id": tool["id"]}, {"$set": tool}, upsert=True)
    
    return {"message": "Data initialized successfully"}

# ========== ROOT ROUTES ==========

@api_router.get("/")
async def root():
    return {"message": "ToolHub AI API", "version": "1.0.0"}

@api_router.get("/health")
async def health_check():
    return {"status": "healthy"}

# Include router
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()