# simulation.py

import random

def simulate_user_session(avg_tokens_per_minute=5):
    duration = random.randint(5, 30)
    tokens_used = duration * avg_tokens_per_minute

    return {
        "duration": duration,
        "tokens_used": tokens_used
    }


if __name__ == "__main__":
    for i in range(5):
        session = simulate_user_session()
        print(session)
