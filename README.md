
# Event-Driven Notification System

This project demonstrates a minimal event-driven architecture using:
- FastAPI (producer)
- RabbitMQ (message broker)
- Worker service (consumer)

## Run locally

```bash
docker compose up --build
```

Then test:

```bash
curl -X POST "http://localhost:8000/notifications" -H "Content-Type: application/json" -d '{
  "user_id": "user-123",
  "channel": "email",
  "message": "Hello!"
}'
```
