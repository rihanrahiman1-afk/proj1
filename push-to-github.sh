#!/bin/bash

# 🚀 ToolHub AI - GitHub Push Script

echo "📦 Preparing ToolHub AI for GitHub..."

# Initialize git if not already done
if [ ! -d ".git" ]; then
    git init
    echo "✅ Git repository initialized"
fi

# Configure git (update with your details)
echo "⚙️  Configuring git..."
read -p "Enter your GitHub username: " github_user
read -p "Enter your email: " github_email
read -p "Enter repository name (default: toolhub-ai): " repo_name
repo_name=${repo_name:-toolhub-ai}

git config user.name "$github_user"
git config user.email "$github_email"

# Remove sensitive data
echo "🔒 Removing sensitive data..."
rm -f backend/.env frontend/.env 2>/dev/null || true
rm -rf data/ uploads/ *.log 2>/dev/null || true

# Add all files
echo "📝 Adding files to git..."
git add .

# Create commit
echo "💾 Creating commit..."
git commit -m "feat: ToolHub AI with 225 production-ready tools

- 55+ Calculators (Financial, Health, Academic, Engineering, Chemistry)
- 45 SaaS Tools (PDF/Image/Video/Audio editing)
- 30 SEO & Marketing Tools
- 20 Data & Network Tools
- 15 Business Calculators
- 13 Lifestyle Tools
- 10 Crypto Tools
- 5 Productivity Tools
- Universal File Converter (2000+ formats)

Features:
- JWT Authentication
- Admin Dashboard
- Subscription Management
- Credit-based System
- Modern UI with Tailwind CSS
- Docker Support
- Production Ready"

# Add remote
echo "🌐 Adding GitHub remote..."
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$github_user/$repo_name.git"

echo ""
echo "✅ Repository prepared!"
echo ""
echo "📋 Next steps:"
echo "1. Create repository on GitHub: https://github.com/new"
echo "   - Repository name: $repo_name"
echo "   - Don't initialize with README"
echo ""
echo "2. Push to GitHub:"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. Your repository will be at:"
echo "   https://github.com/$github_user/$repo_name"
echo ""
echo "🎉 Ready to push!"
