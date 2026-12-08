from intent import intents
from response import responses
import random
import re

def recognize_intent(tokens):

    text = " ".join(tokens)
    for intent, keywords in intents.items():

        for keyword in keywords:

            pattern = r"\b" + re.escape(keyword) + r"\b"
            if re.search(pattern, text):
                return intent

    return "unknown"


def generate_response(intent):
    possible_responses = responses.get(
        intent,
        responses["unknown"]
    )

    return random.choice(possible_responses)