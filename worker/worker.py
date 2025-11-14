
import json
import time
import pika

RABBITMQ_HOST = "rabbitmq"
QUEUE_NAME = "notifications"

def callback(ch, method, properties, body):
    data = json.loads(body)
    print("----- NEW NOTIFICATION -----")
    print(f"User: {data['user_id']}")
    print(f"Channel: {data['channel']}")
    print(f"Message: {data['message']}")
    print("----------------------------")
    time.sleep(1)
    ch.basic_ack(delivery_tag=method.delivery_tag)

def main():
    print("Worker starting, waiting for messages...")
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME, durable=True)
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback)
    channel.start_consuming()

if __name__ == "__main__":
    main()
