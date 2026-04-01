# Coveyly POC - Modern Nonprofit Community Management Platform

## Overview
Coveyly is a multi-tenant SaaS platform for nonprofit organizations to manage their communities, events, volunteers, and operations.

## Tech Stack
- **Backend**: Python/FastAPI, SQLAlchemy, PostgreSQL
- **Frontend**: Next.js 14, React, TypeScript, Tailwind CSS
- **Database**: PostgreSQL with multi-tenant schemas
- **Cache**: Redis
- **Authentication**: JWT
- **Payments**: Stripe

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+
- Python 3.10+

### Setup Instructions

1. **Setup environment variables**
```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env.local
```

2. **Start with Docker Compose**
```bash
docker-compose up -d
```

3. **Install dependencies (for local development)**
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install
```

4. **Run locally without Docker**
```bash
# Backend
cd backend
uvicorn src.main:app --reload

# Frontend (new terminal)
cd frontend
npm run dev
```

5. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/docs

## Features
- Multi-tenant architecture with subdomain isolation
- Event management with calendar view
- Volunteer coordination
- Member management
- Authentication & authorization
- Billing integration with Stripe
- Mobile-responsive design

## License
MIT
