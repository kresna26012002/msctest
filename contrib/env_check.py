import os

BASELINE_URL = os.environ.get("ENV_BASELINE", "baseline")

def load_baseline():
    with open("contrib/baseline.txt") as f:
        return f.read().strip()

if __name__ == "__main__":
    print("environment baseline:", load_baseline() or BASELINE_URL)
