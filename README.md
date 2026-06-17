# WeIntegrity Project Management System

A full-stack project management application built with **Express.js** backend and **React** frontend.

## 🚀 **Tech Stack**

### **Backend**
- **Express.js** - Web framework
- **MongoDB** - Database with Mongoose ODM
- **JWT** - Authentication
- **Socket.io** - Real-time communication
- **Joi** - Input validation
- **bcryptjs** - Password hashing

### **Frontend**
- **React 19** - UI framework
- **TypeScript** - Type safety
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **React Router** - Navigation
- **Context API** - State management
- **Recharts** - Data visualization

## 📁 **Project Structure**

```
WeIntegrity-Ppm/
├── 🎨 FRONTEND
│   ├── components/          # Reusable UI components
│   ├── context/            # React Context providers
│   ├── hooks/              # Custom React hooks
│   ├── pages/              # Main application pages
│   ├── utils/              # Utilities & API service
│   ├── App.tsx             # Main app component
│   ├── types.ts            # TypeScript definitions
│   └── package.json        # Frontend dependencies
│
├── 🚀 BACKEND
│   ├── models/             # Mongoose schemas
│   ├── routes/             # Express route handlers
│   ├── middleware/         # Authentication middleware
│   ├── scripts/            # Database utilities
│   ├── server.js           # Express server
│   └── package.json        # Backend dependencies
│
└── 📋 CONFIG
    ├── .env.local          # Frontend environment
    ├── config.ts           # API configuration
    └── vite.config.ts      # Build configuration
```

## ✨ **Features**

### **🔐 Authentication & Authorization**
- JWT-based authentication
- Role-based access control (Admin, HR, TeamLead, Employee, ProductOwner)
- Protected routes and API endpoints
- Session management

### **👥 User Management**
- User registration and profile management
- Role assignment and team membership
- Employee directory with search and filters

### **🏢 Team Management**
- Create and manage teams
- Assign team leads and members
- Team-based project assignment

### **📋 Project Management**
- Create and track projects
- Project status management
- Team assignment to projects
- Project progress analytics

### **📝 Story/Task Management**
- Create and manage user stories
- Story states: Draft, Ready, In Progress, Test, Done, Blocked
- Priority levels: Critical, High, Moderate, Low
- Story assignment and tracking
- Epic and Sprint organization

### **💬 Real-time Communication**
- Story-level chat discussions
- Project-level team communication
- Real-time messaging with Socket.io
- Message editing and deletion with permissions

### **📊 Dashboard & Analytics**
- Project progress visualization
- Story distribution charts
- Team performance metrics
- Interactive data dashboards

### **🔔 Notifications**
- In-app notification system
- Toast messages for user feedback
- Real-time updates

### **⚙️ Settings & Configuration**
- Global application settings
- User preferences
- Access control management
- Maintenance mode

## 🚀 **Quick Start**

### **Prerequisites**
- Node.js 16+
- MongoDB (local or Atlas)
- npm or yarn

### **1. Clone Repository**
```bash
git clone <repository-url>
cd WeIntegrity-Ppm
```

### **2. Backend Setup**
```bash
cd backend
npm install

# Configure environment
cp .env.example .env
# Edit .env with your MongoDB URI and JWT secrets

# Seed database with test data
npm run seed

# Start backend server
npm run dev
```

### **3. Frontend Setup**
```bash
# From project root
npm install

# Start frontend development server
npm run dev
```

### **4. Access Application**
- **Frontend:** http://localhost:3000
- **Backend API:** http://127.0.0.1:8000/api
- **Health Check:** http://127.0.0.1:8000/api/health

## 🔑 **Test Credentials**

After running the seed script, use these credentials:

- **Admin:** admin@company.com / admin123
- **HR:** hr@company.com / hr123
- **Team Lead:** teamlead@company.com / lead123
- **Developer:** alice@company.com / alice123
- **Developer:** bob@company.com / bob123
- **Product Owner:** po@company.com / po123

## 🔧 **API Endpoints**

### **Authentication**
```
POST /api/auth/login/          # User login
POST /api/auth/register/       # User registration
POST /api/auth/refresh/        # Refresh access token
```

### **Resources**
```
GET|POST /api/users/           # Users management
GET|POST /api/teams/           # Teams management
GET|POST /api/projects/        # Projects management
GET|POST /api/stories/         # Stories management
GET|POST /api/epics/           # Epics management
GET|POST /api/sprints/         # Sprints management
GET|POST /api/notifications/   # Notifications
```

### **Real-time Chat**
```
GET|POST /api/story-chats/:storyId/     # Story discussions
GET|POST /api/project-chats/:projectId/ # Project communication
```

## 🌐 **Deployment**

### **Environment Variables**

**Backend (.env):**
```env
JWT_SECRET=your-jwt-secret
JWT_REFRESH_SECRET=your-refresh-secret
NODE_ENV=production
PORT=8000
MONGO_URI=your-mongodb-connection-string
MONGO_DBNAME=weintegrity
CORS_ORIGIN=https://your-frontend-domain.com
```

**Frontend (.env.production):**
```env
VITE_API_URL=https://your-backend-domain.com/api
VITE_WS_URL=wss://your-backend-domain.com/ws
```

### **Production Build**
```bash
# Backend
cd backend
npm install --production
npm start

# Frontend
npm run build
npm run preview
```

## 🧪 **Development**

### **Backend Development**
```bash
cd backend
npm run dev    # Starts with nodemon for auto-reload
```

### **Frontend Development**
```bash
npm run dev    # Starts Vite dev server with HMR
```

### **Database Management**
```bash
cd backend
npm run seed   # Seed database with test data
```

## 🤝 **Contributing**

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 **License**

This project is licensed under the MIT License.

## 🆘 **Support**

For support and questions, please open an issue in the repository.

---

**Built with ❤️ using Express.js and React**