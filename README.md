# Todo App

A feature-rich to-do list web application with three task modes: classic, stopwatch, and timer.

## Features

- **Classic mode**: Standard task management with manual completion
- **Stopwatch mode**: Track time spent on tasks with multiple sessions
- **Timer mode**: Set planned durations with countdown and overtime tracking

## Tech Stack

- **Frontend**: React + TypeScript + Tailwind CSS + Framer Motion
- **Backend**: FastAPI + SQLAlchemy + Pydantic
- **Database**: PostgreSQL

## Project Structure

```
├── backend/           # FastAPI backend
│   ├── app/
│   │   ├── models/    # SQLAlchemy models
│   │   ├── schemas/   # Pydantic schemas
│   │   ├── routers/   # API routers
│   │   └── ...
│   └── requirements.txt
├── frontend/          # React frontend
│   ├── src/
│   │   ├── api/       # API client
│   │   ├── components/# React components
│   │   ├── hooks/     # Custom hooks
│   │   ├── types/     # TypeScript types
│   │   └── utils/     # Utility functions
│   └── package.json
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL

### Backend Setup

1. Create a PostgreSQL database:
   ```bash
   createdb todo_app
   ```

2. Navigate to backend directory:
   ```bash
   cd backend
   ```

3. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and configure:
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

5. Run Alembic migrations:
   ```bash
   alembic upgrade head
   ```

6. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000` with docs at `http://localhost:8000/docs`.

### Frontend Setup

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

4. Start the development server:
   ```bash
   npm run dev
   ```

The app will be available at `http://localhost:5173`.

## API Endpoints

### Tasks

- `POST /tasks` - Create a new task
- `GET /tasks` - List all tasks (with filtering)
- `GET /tasks/{id}` - Get a single task with sessions
- `PUT /tasks/{id}` - Update a task
- `DELETE /tasks/{id}` - Delete a task

### Sessions

- `POST /tasks/{id}/sessions/start` - Start a session for a task
- `POST /sessions/{id}/end` - End an active session

## Task Modes

### Classic
Simple task with title and description. Mark as done manually.

### Stopwatch
Track time spent working on a task. Can start/stop multiple sessions. Total time is the sum of all sessions.

### Timer
Set a planned duration upfront. Counts down while working. If time runs out, enters "overtime" state (visually indicated in red) and continues counting up.

## License

MIT
