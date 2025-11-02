# ToolHub AI - Professional SaaS Platform

🚀 **225+ Production-Ready Tools** for file conversion, calculations, and AI-powered operations.

## 🌟 Features

### Tool Categories (225 Tools)
- **Calculators (55+)**: Financial, Health, Academic, Engineering, Chemistry
- **SaaS Tools (45)**: PDF/Image/Video/Audio editing with professional features
- **SEO Tools (10)**: Meta tags, Sitemaps, Keywords, Schema markup
- **Data Tools (10)**: CSV/JSON/YAML/XML conversion and validation
- **Network Tools (10)**: SSL, DNS, WHOIS, Port scanning
- **Business Tools (15)**: ROI, NPV, Profit margin calculators
- **Crypto Tools (10)**: Portfolio tracking, P&L, Tax calculators
- **Lifestyle Tools (13)**: Recipe scaler, Pet age, Travel budget
- **Productivity Tools (5)**: Pomodoro, Task prioritizer
- **Universal Converter**: 2000+ file format support

### Platform Features
- ✅ JWT Authentication with role-based access
- ✅ Subscription plans (Free, Pro, Business, Enterprise)
- ✅ Admin dashboard with pricing management
- ✅ Credit-based usage system
- ✅ Beautiful, modern UI with Tailwind CSS
- ✅ Fully responsive design
- ✅ API-based architecture

## 📋 Prerequisites

- **Node.js** 18+ and Yarn
- **Python** 3.10+
- **MongoDB** 4.4+
- **Supervisor** (for process management)

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone <your-repo-url>
cd toolhub-ai
```

### 2. Backend Setup
```bash
cd backend
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your MongoDB URL and secrets
```

### 3. Frontend Setup
```bash
cd frontend
yarn install

# Create .env file
cp .env.example .env
# Set REACT_APP_BACKEND_URL to your backend URL
```

### 4. Run Development

**Backend:**
```bash
cd backend
uvicorn server:app --reload --host 0.0.0.0 --port 8001
```

**Frontend:**
```bash
cd frontend
yarn start
```

**MongoDB:**
```bash
mongod --dbpath ./data/db
```

### 5. Access Application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8001
- API Docs: http://localhost:8001/docs

## 🔧 Configuration

### Backend Environment Variables (.env)
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=toolhub
JWT_SECRET_KEY=your-super-secret-key-change-this
EMERGENT_LLM_KEY=your-emergent-key  # Optional for AI tools
```

### Frontend Environment Variables (.env)
```env
REACT_APP_BACKEND_URL=http://localhost:8001
```

## 🏗️ Production Deployment

### Using Docker (Recommended)
```bash
# Build images
docker-compose build

# Start services
docker-compose up -d
```

### Manual Deployment

**Backend:**
```bash
cd backend
gunicorn server:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8001
```

**Frontend:**
```bash
cd frontend
yarn build
# Serve build/ folder with nginx or any static server
```

## 📚 API Documentation

Once running, visit `/docs` for interactive API documentation.

### Key Endpoints
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/tools/list` - List all 225 tools
- `POST /api/tools/execute` - Execute any tool
- `GET /api/admin/pricing/tools` - Get tool pricing (admin)

## 🛠️ Tool Usage Example

```python
import requests

# Execute mortgage calculator
response = requests.post(
    'http://localhost:8001/api/tools/execute',
    json={
        'tool_id': 'mortgage_calculator',
        'params': {
            'principal': 300000,
            'annual_rate': 5,
            'years': 30
        }
    }
)

result = response.json()
print(result['result'])  # {'monthly_payment': 1610.46, ...}
```

## 🎨 UI Pages

- `/` - Landing page
- `/calculators` - 55+ graphical calculators
- `/converter` - Universal file converter
- `/tools/all` - All tools organized
- `/admin` - Admin dashboard
- `/pricing` - Subscription plans

## 🔐 Security

- JWT tokens with secure secret keys
- Password hashing with bcrypt
- Input validation on all endpoints
- Rate limiting (configure in production)
- CORS configuration

## 📦 Tech Stack

**Backend:**
- FastAPI (Python web framework)
- MongoDB (Database)
- PyJWT (Authentication)
- Motor (Async MongoDB driver)

**Frontend:**
- React 18
- Tailwind CSS
- Framer Motion (Animations)
- Axios (HTTP client)
- React Router

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📝 License

MIT License - See LICENSE file for details

## 💬 Support

For issues and questions:
- Create an issue on GitHub
- Email: support@toolhub.ai

## 🚀 Roadmap

- [ ] Real-time file conversion with FFmpeg
- [ ] AWS S3 integration for file storage
- [ ] Stripe payment integration
- [ ] User dashboard with analytics
- [ ] Mobile app (React Native)
- [ ] API rate limiting and quotas
- [ ] Webhook support
- [ ] Multi-language support

---

**Built with ❤️ for developers and creators**
