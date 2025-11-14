📘 Event-Driven Notification System

A minimal event-driven architecture built with FastAPI, RabbitMQ, and a background Worker service.
This project demonstrates how to decouple an API from processing logic using a message queue — the same pattern used in production systems for email sending, push notifications, background jobs, and high-volume event pipelines.

🚀 Architecture Overview
Client → FastAPI → RabbitMQ → Worker → Notification Channel


FastAPI service (Producer)
Accepts incoming notification requests and publishes them to RabbitMQ.

RabbitMQ Queue (Broker)
Buffers notifications and decouples API from the worker.

Worker service (Consumer)
Listens for messages and processes them (simulated email/SMS sending).

🧱 Project Structure
event-driven-notifications/
│
├── api/                  # FastAPI producer service
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── worker/               # Consumer worker
│   ├── worker.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker-compose.yml    # Local orchestration
└── README.md

🐳 Run Locally with Docker

Make sure Docker is installed, then:

docker compose up --build


This will start:

Service	URL / Port	Description
API	http://localhost:8000
	FastAPI producer
RabbitMQ	http://localhost:15672
	RabbitMQ admin panel (guest/guest)
Worker	—	Background consumer
📬 Send a test notification
curl -X POST "http://localhost:8000/notifications" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user-123",
    "channel": "email",
    "message": "Hello from the event-driven system!"
  }'


Expected API response:

{
  "status": "queued",
  "notification": {
    "user_id": "user-123",
    "channel": "email",
    "message": "Hello from the event-driven system!"
  }
}


Worker output will show:

----- NEW NOTIFICATION -----
User: user-123
Channel: email
Message: Hello from the event-driven system!
----------------------------

🛠️ Tech Stack

Python 3.11

FastAPI

RabbitMQ

Docker

Docker Compose

📌 Why Event-Driven?

Decouples API from heavy processing

Increases reliability with message buffering

Scales horizontally (multiple workers)

Used in real systems for:

Email sending

SMS

Payment events

Audit logs

Async processing pipelines

🔜 Next Steps

Add retry mechanism

Add DLQ (Dead Letter Queue)

Add Redis or Postgres for persistence

Add real email/SMS providers (SendGrid / Twilio)

Add metrics (Prometheus) & logs enrichment

🧑‍💻 Author

Abdalla Mady
Software Developer & DevOps Engineer
GitHub: https://github.com/abdallauno1

📄 License

MIT License.