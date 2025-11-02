# 🚀 ToolHub AI - Complete Deployment Guide

## 📦 What You Have

**225 Production-Ready Tools** organized in a complete SaaS platform:
- Modern React frontend with Tailwind CSS
- FastAPI backend with MongoDB
- JWT authentication & authorization
- Admin dashboard with pricing management
- Universal file converter (2000+ formats)
- Professional calculators (Financial, Health, Academic, Engineering, Chemistry)
- SaaS editing tools (PDF, Image, Video, Audio)

---

## 🎯 Deployment Options

### Option 1: Deploy to GitHub (Recommended)

1. **Initialize Git Repository**
```bash
cd /app
git init
git add .
git commit -m "Initial commit: ToolHub AI with 225 tools"
```

2. **Create GitHub Repository**
   - Go to https://github.com/new
   - Create repository (e.g., `toolhub-ai`)
   - Don't initialize with README (we have one)

3. **Push to GitHub**
```bash
git remote add origin https://github.com/YOUR_USERNAME/toolhub-ai.git
git branch -M main
git push -u origin main
```

4. **Share Repository**
   - Repository is now on GitHub
   - Others can clone with: `git clone https://github.com/YOUR_USERNAME/toolhub-ai.git`

---

### Option 2: Use ZIP File

**Download Location:** `/app/toolhub-ai-production.zip`

**To Extract and Run:**
```bash
unzip toolhub-ai-production.zip -d toolhub-ai
cd toolhub-ai
bash deploy.sh
```

---

## 🔧 Local Development Setup

### Prerequisites
- Node.js 18+
- Python 3.10+
- MongoDB 4.4+
- Yarn package manager

### Step-by-Step Installation

1. **Install Backend Dependencies**
```bash
cd backend
pip install -r requirements.txt
```

2. **Configure Backend**
```bash
cp .env.example .env
# Edit .env file:
# - Set MONGO_URL
# - Set JWT_SECRET_KEY (use strong random string)
# - Optional: Set EMERGENT_LLM_KEY for AI tools
```

3. **Install Frontend Dependencies**
```bash
cd frontend
yarn install
```

4. **Configure Frontend**
```bash
cp .env.example .env
# Edit .env:
# - Set REACT_APP_BACKEND_URL=http://localhost:8001
```

5. **Start MongoDB**
```bash
# Create data directory
mkdir -p data/db

# Start MongoDB
mongod --dbpath data/db
```

6. **Start Backend**
```bash
cd backend
uvicorn server:app --reload --host 0.0.0.0 --port 8001
```

7. **Start Frontend**
```bash
cd frontend
yarn start
```

8. **Access Application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8001
   - API Docs: http://localhost:8001/docs

---

## 🐳 Docker Deployment (Easiest)

1. **Install Docker & Docker Compose**

2. **Configure Environment**
```bash
# Copy environment files
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Edit backend/.env with your settings
```

3. **Build and Start**
```bash
docker-compose up -d
```

4. **Check Status**
```bash
docker-compose ps
docker-compose logs -f
```

5. **Stop Services**
```bash
docker-compose down
```

---

## ☁️ Cloud Deployment

### Deploy to AWS EC2

1. **Launch EC2 Instance**
   - Ubuntu 22.04 LTS
   - t3.medium or larger
   - Open ports: 80, 443, 8001, 3000

2. **SSH into Instance**
```bash
ssh -i your-key.pem ubuntu@your-ec2-ip
```

3. **Install Dependencies**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# Install Python
sudo apt install -y python3.10 python3-pip

# Install MongoDB
wget -qO - https://www.mongodb.org/static/pgp/server-7.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/7.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list
sudo apt update
sudo apt install -y mongodb-org
sudo systemctl start mongod
sudo systemctl enable mongod

# Install Yarn
npm install -g yarn
```

4. **Deploy Application**
```bash
# Clone or upload your code
git clone https://github.com/YOUR_USERNAME/toolhub-ai.git
cd toolhub-ai

# Run deployment script
bash deploy.sh

# Configure environment
nano backend/.env
nano frontend/.env
```

5. **Setup Process Manager**
```bash
# Install PM2
npm install -g pm2

# Start backend
cd backend
pm2 start "uvicorn server:app --host 0.0.0.0 --port 8001" --name toolhub-backend

# Build and serve frontend
cd ../frontend
yarn build
pm2 serve build 3000 --name toolhub-frontend --spa

# Save PM2 configuration
pm2 save
pm2 startup
```

6. **Setup Nginx (Optional - for production domain)**
```bash
sudo apt install -y nginx

# Configure Nginx
sudo nano /etc/nginx/sites-available/toolhub

# Add configuration:
server {
    listen 80;
    server_name yourdomain.com;

    # Frontend
    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:8001;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}

# Enable site
sudo ln -s /etc/nginx/sites-available/toolhub /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

7. **Setup SSL (Let's Encrypt)**
```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d yourdomain.com
```

---

### Deploy to Vercel (Frontend) + Railway (Backend)

**Frontend to Vercel:**
```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
cd frontend
vercel
```

**Backend to Railway:**
1. Visit https://railway.app
2. Connect GitHub repository
3. Add MongoDB service
4. Configure environment variables
5. Deploy automatically

---

## 🔐 Production Configuration

### Security Checklist

- [ ] Change JWT_SECRET_KEY to strong random string
- [ ] Use environment variables for all secrets
- [ ] Enable HTTPS/SSL
- [ ] Configure CORS properly
- [ ] Set up rate limiting
- [ ] Enable MongoDB authentication
- [ ] Use strong MongoDB passwords
- [ ] Configure firewall rules
- [ ] Regular security updates

### Environment Variables

**Backend (.env):**
```env
MONGO_URL=mongodb://user:pass@host:27017/toolhub
DB_NAME=toolhub
JWT_SECRET_KEY=<generate-strong-random-key>
ENVIRONMENT=production
EMERGENT_LLM_KEY=<your-key-if-using-ai>
```

**Frontend (.env):**
```env
REACT_APP_BACKEND_URL=https://api.yourdomain.com
REACT_APP_ENV=production
```

---

## 📊 Monitoring & Maintenance

### Check Application Health

**Backend:**
```bash
curl http://localhost:8001/docs
```

**MongoDB:**
```bash
mongosh
use toolhub
db.users.countDocuments()
db.tools.countDocuments()
```

### View Logs

**PM2:**
```bash
pm2 logs toolhub-backend
pm2 logs toolhub-frontend
```

**Docker:**
```bash
docker-compose logs backend
docker-compose logs frontend
```

### Backup Database

```bash
mongodump --db=toolhub --out=/backup/$(date +%Y%m%d)
```

---

## 🛠️ Customization

### Add Your Own API Keys

Edit `backend/.env`:
```env
# Payment
STRIPE_SECRET_KEY=sk_live_...
RAZORPAY_KEY=rzp_live_...

# Email
SMTP_SERVER=smtp.gmail.com
SMTP_USER=your@email.com
SMTP_PASSWORD=app-password

# AI Services
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

### Modify Pricing

1. Access admin dashboard: `/admin`
2. Go to "Pricing" tab
3. Edit tool prices and subscription plans
4. Changes apply immediately

---

## 🐛 Troubleshooting

### Backend Won't Start

```bash
# Check if MongoDB is running
sudo systemctl status mongod

# Check Python dependencies
cd backend
pip install -r requirements.txt

# View errors
python3 -c "from tools.registry import *"
```

### Frontend Build Fails

```bash
cd frontend
rm -rf node_modules
yarn install
yarn build
```

### Can't Connect to Backend

```bash
# Verify backend is running
curl http://localhost:8001/docs

# Check CORS settings in backend/server.py
# Ensure REACT_APP_BACKEND_URL matches backend URL
```

---

## 📞 Support

- **GitHub Issues**: https://github.com/YOUR_USERNAME/toolhub-ai/issues
- **Documentation**: See README.md
- **API Docs**: http://your-domain/docs

---

## 🎉 You're Ready!

Your ToolHub AI platform is now:
- ✅ 225 tools ready to use
- ✅ Production-ready codebase
- ✅ Deployable to any platform
- ✅ Fully documented
- ✅ Easy to customize

**Next Steps:**
1. Deploy to your chosen platform
2. Add your own API keys
3. Customize branding
4. Launch to users!

---

**Built with ❤️ - Happy Deploying!**
