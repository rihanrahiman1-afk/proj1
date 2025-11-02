# 🚀 QUICK START - ToolHub AI

## Choose Your Method:

### 🌟 METHOD 1: GITHUB (BEST FOR SHARING)

```bash
cd /app
bash push-to-github.sh
# Follow prompts, then push to GitHub
```

### 📦 METHOD 2: ZIP FILE (BEST FOR OFFLINE)

**ZIP Location:** `/app/toolhub-ai-production.zip`

**Download, then:**
```bash
unzip toolhub-ai-production.zip
cd toolhub-ai
bash deploy.sh
```

### 🐳 METHOD 3: DOCKER (FASTEST)

```bash
cd /app
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env
# Edit .env files with your config
docker-compose up -d
```

**Access:** http://localhost:3000

---

## ⚡ Super Quick Local Run

```bash
# Terminal 1 - MongoDB
mongod --dbpath ./data/db

# Terminal 2 - Backend  
cd /app/backend
pip install -r requirements.txt
cp .env.example .env
uvicorn server:app --reload --port 8001

# Terminal 3 - Frontend
cd /app/frontend
yarn install
cp .env.example .env
yarn start
```

**Access:** http://localhost:3000

---

## 🔑 Required Environment Variables

**backend/.env:**
```env
MONGO_URL=mongodb://localhost:27017
JWT_SECRET_KEY=<generate-random-string>
```

**frontend/.env:**
```env
REACT_APP_BACKEND_URL=http://localhost:8001
```

---

## ✅ Verify It's Working

1. Visit: http://localhost:3000
2. Check API: http://localhost:8001/docs
3. Test calculator: http://localhost:3000/calculators
4. View all tools: http://localhost:3000/tools/all

---

## 📚 Full Documentation

- **PACKAGE_INFO.md** - Complete overview
- **DEPLOYMENT_GUIDE.md** - Detailed deployment steps
- **README.md** - Technical details

---

**That's it! You're ready to go! 🎉**
