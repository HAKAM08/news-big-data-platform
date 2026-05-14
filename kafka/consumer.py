from kafka import KafkaConsumer
import json
import os
from datetime import datetime


# =========================================
# Kafka Consumer
# =========================================

consumer = KafkaConsumer(
    "news-topic",

    bootstrap_servers="localhost:9092",

    auto_offset_reset="earliest",

    enable_auto_commit=True,

    group_id="news-group",

    value_deserializer=lambda x:
        json.loads(x.decode("utf-8"))
)

print("Kafka Consumer Started...")


# =========================================
# Output Directory
# =========================================

today = datetime.now().strftime("%Y-%m-%d")

output_dir = os.path.join(
    "data-lake",
    "bronze",
    "streaming",
    today
)

os.makedirs(output_dir, exist_ok=True)

output_file = os.path.join(
    output_dir,
    "stream_articles.json"
)


# =========================================
# Consume Messages
# =========================================

for message in consumer:

    article = message.value

    print(f"\nReceived: {article['title']}")

    # Append JSON line
    with open(
        output_file,
        "a",
        encoding="utf-8"
    ) as f:

        json.dump(
            article,
            f,
            ensure_ascii=False
        )

        f.write("\n")

    print("Saved to Bronze Layer")