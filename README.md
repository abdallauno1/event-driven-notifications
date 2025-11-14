📘 Event-Driven Notification System — Day 1

A minimal event-driven architecture built using FastAPI, RabbitMQ, and a background Worker service.
This project demonstrates how to decouple the API layer from processing logic using message queues — a common pattern in scalable backend systems.

🚀 Day 1 — What’s Implemented

Today’s work establishes the foundation of the system:

✅ FastAPI Producer

/notifications endpoint

Publishes a message to a RabbitMQ queue

Fully containerized

✅ RabbitMQ Queue

Durable queue

Handles incoming events asynchronously

Accessible via management UI at http://localhost:15672 (guest/guest)

✅ Worker Service (Consumer)

Listens for messages

Logs notifications as they are processed

Simulates sending an email/SMS

✅ Docker Compose

One command starts the full stack:

docker compose up --build

🧱 Architecture Overview (Day 1)
Client → FastAPI → RabbitMQ → Worker → (Simulated Notification)


A diagram illustrating the flow is included in the repository (./docs/day1-diagram.png) and attached in the project details.

📬 Test the System

Send a sample notification:

curl -X POST "http://localhost:8000/notifications" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user-123",
    "channel": "email",
    "message": "Hello from the event-driven system!"
  }'


Expected worker output:

----- NEW NOTIFICATION -----
User: user-123
Channel: email
Message: Hello from the event-driven system!
----------------------------

🗂 Project Structure
event-driven-notifications/
│
├── api/                  
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── worker/               
│   ├── worker.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml    
└── README.md

🔧 Tech Stack

Python 3.11

FastAPI

RabbitMQ

Docker & Docker Compose

🎯 Why Event-Driven?

The API doesn’t wait for long-running operations

The system becomes more reliable under load

Worker services can scale horizontally

This architecture is widely used for:

Email/SMS services

Background jobs

Payment processing

Logging and audit pipelines

⏭️ Next Steps (Day 2 → Day 4 Roadmap)
Day 2

Retry logic

Structured logging

Message TTL + DLX configuration

Day 3

Full DLQ implementation

Simulated failures

Worker error-handling improvements

Day 4

Multi-channel support (email, sms, push)

Clean handler structure

Channel-based routing

👨‍💻 Author

Abdalla Mady
Software Developer & DevOps Engineer
GitHub: https://github.com/abdallauno1

📄 License

MIT License.