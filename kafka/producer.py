from kafka import KafkaProducer
import json
import time

# Kafka Producer
producer = KafkaProducer(
    bootstrap_servers='localhost:9092',

    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

# Load articles
with open(
    "../data-lake/bronze/hespress/2026-05-09/articles.json",
    "r",
    encoding="utf-8"
) as f:

    articles = json.load(f)

# Send articles
for article in articles:

    producer.send(
        "news-topic",
        article
    )

    print(f"Sent: {article['title']}")

    time.sleep(1)

producer.flush()

print("All articles sent")