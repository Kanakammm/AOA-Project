# =====================================================
# Greedy Algorithm for API Rate Limiting: Token Bucket
# =====================================================
import time
import random
import matplotlib.pyplot as plt

class TokenBucket:
    """A simple greedy rate limiter using the Token Bucket algorithm."""
    def __init__(self, rate, capacity):
        self.rate = rate                # tokens added per second
        self.capacity = capacity        # max tokens that can be stored
        self.tokens = capacity          # current tokens
        self.last_time = time.time()    # last refill time

    def allow(self):
        """Greedy decision: allow if a token is available."""
        now = time.time()
        elapsed = now - self.last_time
        # refill tokens based on elapsed time
        self.tokens = min(self.capacity, self.tokens + elapsed * self.rate)
        self.last_time = now

        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

# === Simulation ===
if __name__ == "__main__":
    bucket = TokenBucket(rate=5, capacity=10)
    accepted, rejected, times, tokens = [], [], [], []

    for i in range(100):
        allowed = bucket.allow()
        times.append(time.time())
        tokens.append(bucket.tokens)
        if allowed:
            accepted.append(i)
        else:
            rejected.append(i)
        # simulate random arrival delay
        time.sleep(random.uniform(0.05, 0.2))

    print(f"Accepted requests: {len(accepted)} | Rejected requests: {len(rejected)}")

    # Plot token levels
    plt.figure(figsize=(8,4))
    plt.plot(times, tokens, label="Tokens available")
    plt.xlabel("Time (s)")
    plt.ylabel("Tokens")
    plt.title("Greedy Token Bucket Rate Limiter Simulation")
    plt.grid(True)
    plt.legend()
    plt.show()
