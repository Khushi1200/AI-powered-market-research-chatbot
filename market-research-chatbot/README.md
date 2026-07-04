# AI-Powered Market Research Chatbot

A full-stack chatbot application built with **React.js** and **Python (FastAPI)** to help analyze market trends, competitor positioning, and customer sentiment. Integrates the **OpenAI API** for intelligent, context-aware responses and stores conversation history in **MongoDB**. Includes an analytics dashboard to visualize query trends and usage patterns.

## Features

- Conversational AI chatbot for market research queries (trends, competitor analysis, sentiment)
- Persistent conversation history stored in MongoDB with optimized schema (separate `conversations` and `messages` collections)
- Context-aware responses using recent conversation history
- Analytics dashboard: total conversations/messages, category-wise query breakdown, 7-day query volume trend
- Dockerized backend for consistent deployment

## Tech Stack

**Frontend:** React.js, React Router, Recharts, Axios
**Backend:** Python, FastAPI, Motor (async MongoDB driver)
**Database:** MongoDB
**AI:** OpenAI API (GPT-4o-mini)
**DevOps:** Docker, Docker Compose

## Project Structure

```
market-research-chatbot/
├── backend/
│   ├── routes/            # chat, conversations, analytics endpoints
│   ├── models/             # Pydantic schemas
│   ├── database.py         # MongoDB connection
│   ├── main.py              # FastAPI app entrypoint
│   ├── Dockerfile
│   └── docker-compose.yml
└── frontend/
    ├── src/
    │   ├── components/     # Sidebar, ChatWindow, Dashboard
    │   ├── App.js
    │   └── api.js
```

## Getting Started

### Backend

```bash
cd backend
cp .env.example .env    # add your OPENAI_API_KEY and MongoDB URI
pip install -r requirements.txt
uvicorn main:app --reload
```

Or run with Docker (includes MongoDB):

```bash
cd backend
export OPENAI_API_KEY=your_key_here
docker-compose up --build
```

### Frontend

```bash
cd frontend
npm install
npm start
```

App runs at `http://localhost:3000`, backend API at `http://localhost:8000`.

## API Endpoints

| Method | Endpoint                      | Description                          |
|--------|--------------------------------|----------------------------------------|
| POST   | `/api/chat/message`            | Send a message, get AI response       |
| GET    | `/api/chat/history/{id}`       | Get full history of a conversation    |
| GET    | `/api/conversations/`          | List all conversations                |
| DELETE | `/api/conversations/{id}`      | Delete a conversation                 |
| GET    | `/api/analytics/summary`       | Get dashboard analytics summary       |

## Author

Khushi Singh
