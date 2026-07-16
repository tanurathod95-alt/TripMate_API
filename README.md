# 🌍 TravelPlanner API
 
> A smart travel planning backend that ranks destinations by cost, popularity, safety, and weather — and generates AI-powered, day-wise itineraries and packing lists using Gemini.
 
Think of it as a data-driven travel agency: instead of a human agent, you get a REST API that scores destinations, surfaces trending picks, and lets an LLM build your trip plan for you.
 
---
 
## ✨ Features
 
| Category | Description |
|---|---|
| 🔐 **Authentication** | JWT-based signup/login with bcrypt password hashing and protected routes |
| 🗺️ **Destinations** | Full CRUD on destinations with admin-gated create/update |
| 📊 **Metrics & History** | Per-destination, year-wise metrics (cost, popularity, safety, weather) via relational joins |
| 📈 **Aggregation & Rankings** | Overall trending, region-wise rankings, and side-by-side destination comparisons using a weighted scoring model |
| 🤖 **AI Itinerary Generator** | Gemini-powered, day-wise trip plans tailored to traveler preferences |
| 🎒 **AI Packing List** | Context-aware packing suggestions based on destination, season, and trip type |
| 💾 **Saved Trips** | Logged-in users can save and revisit their generated itineraries |
| 📝 **Request Logging** | Lightweight middleware logging method, path, and response time for every request |
 
---
 
## 🛠️ Tech Stack
 
| Layer | Technology |
|---|---|
| Framework | [FastAPI](https://fastapi.tiangolo.com/) |
| Database | PostgreSQL + [SQLModel](https://sqlmodel.tiangolo.com/) |
| Auth | JWT (`python-jose`) + `passlib` (bcrypt) |
| HTTP Client | `httpx` (async external calls) |
| AI / LLM | Gemini API (`gemini-3.5-flash`) |
| Deployment | Render |
 
---
 
## 📁 Project Structure
 
```
travelplanner/
├── app/
│   ├── main.py               # App instance + router registration
│   ├── database.py           # Engine + session management
│   ├── config.py             # Environment variable loading
│   │
│   ├── models/                # SQLModel table definitions
│   │   ├── destination.py     # Destination, DestinationMetric
│   │   ├── user.py            # User
│   │   └── trip.py            # Trip
│   │
│   ├── schemas/                # Request/response models
│   │
│   ├── routers/                 # Route definitions
│   │   ├── destinations.py
│   │   ├── auth.py
│   │   ├── trending.py
│   │   ├── ai.py
│   │   └── trips.py
│   │
│   ├── services/                # Business logic layer
│   │   ├── auth_service.py
│   │   ├── dependencies.py
│   │   ├── trending_service.py
│   │   └── llm_service.py
│   │
│   ├── middlewares/
│   │   └── logging_middleware.py
│   │
│   └── seed/
│       ├── destinations_seed.csv
│       └── seed_runner.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```
 
---
 
## 🚀 Getting Started
 
### Prerequisites
- Python 3.10+
- PostgreSQL running locally (or a remote instance)
- A Gemini API key
 
### 1. Clone and set up a virtual environment
 
```bash
git clone <your-repo-url>
cd travelplanner
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # macOS/Linux
```
 
### 2. Install dependencies
 
```bash
pip install fastapi uvicorn sqlmodel psycopg2-binary python-dotenv
pip install python-jose[cryptography] passlib[bcrypt] python-multipart
pip install httpx google-genai
pip freeze > requirements.txt
```
 
### 3. Configure environment variables
 
Create a `.env` file in the project root:
 
```env
DB_USER=postgres
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=5432
DB_NAME=travelplanner_db
JWT_SECRET=your-secret-key
GEMINI_API_KEY=your-gemini-key
```
 
> ⚠️ Make sure `.env` is listed in `.gitignore` — never commit secrets.
 
### 4. Seed the database
 
Populate destinations and their metrics from the sample CSV:
 
```bash
python -m app.seed.seed_runner
```
 
### 5. Run the server
 
```bash
uvicorn app.main:app --reload
```
 
The API will be live at `http://127.0.0.1:8000`, with interactive docs at `http://127.0.0.1:8000/docs`.
 
---
 
## 📡 API Overview
 
### Auth
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/auth/signup` | Register a new user |
| `POST` | `/auth/login` | Log in and receive a JWT |
| `GET` | `/auth/profile` | Get current user profile *(protected)* |
 
### Destinations
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/destinations/` | List all destinations |
| `GET` | `/destinations/{id}` | Get a single destination |
| `POST` | `/destinations/` | Add a destination *(admin)* |
| `PUT` | `/destinations/{id}` | Update a destination *(admin)* |
| `GET` | `/destinations/{id}/seasons` | Season-wise metrics history |
 
### Trending & Comparison
| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/trending/` | Overall trending destinations |
| `GET` | `/trending/region/{region}` | Region-specific rankings |
| `GET` | `/trending/compare?dest1=...&dest2=...` | Side-by-side comparison |
 
### AI-Powered
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/ai/itinerary` | Generate a day-wise AI itinerary |
| `POST` | `/ai/packing-list` | Generate a personalized packing list |
 
### Saved Trips
| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/trips/` | Save a trip/itinerary *(protected)* |
| `GET` | `/trips/mine` | View my saved trips *(protected)* |
 
---
 
## 🧮 Trending Score Formula
 
Destinations are ranked using a weighted composite score computed across their historical metrics:
 
```
trend_score = (popularity × 0.40) + (weather × 0.25) + (safety × 0.20) − (cost × 0.15)
```
 
Higher popularity, better weather, and stronger safety scores boost ranking; higher average daily cost pulls it down.
 
---
 
## 🏗️ Architecture Notes
 
- **Routers** handle only request/response wiring — no business logic lives here.
- **Services** own all business logic (auth, aggregation, LLM calls), keeping routes thin and logic testable/reusable.
- **Models** define relational tables with SQLModel, including a one-to-many relationship between `Destination` and `DestinationMetric`.
- **Middleware** logs every request's method, path, and duration for basic observability.
- External LLM calls are wrapped in `try/except` so a Gemini outage or timeout returns a clean `502` instead of crashing the server.
 
---
 
## ☁️ Deployment (Render)
 
1. Push your code to GitHub (confirm `.env` is in `.gitignore`).
2. On Render: **New +** → **PostgreSQL** → create a database, copy the Internal Database URL.
3. On Render: **New +** → **Web Service** → connect your repo.
4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add all environment variables (DB credentials, `JWT_SECRET`, `GEMINI_API_KEY`) in the Render dashboard.
6. Deploy and verify `/docs` on your live URL.
 
---
 
## ✅ End-to-End Test Flow
 
```
signup → login → browse destinations → check trending → generate AI itinerary → save trip
```
 
---
 
## 📄 License
 
This project is available for personal and educational use. Add your preferred license here (MIT, Apache 2.0, etc.).