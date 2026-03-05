import random
from datetime import datetime

MESSAGES = [
    "Selam!",
    "Nasılsın?",
    "Bugün hava güzel."
]

def generate_message():
    return random.choice(MESSAGES)


def get_current_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")