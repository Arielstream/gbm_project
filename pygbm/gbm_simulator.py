import numpy as np

class GBMSimulator:
    def __init__(self, y0, mu, sigma):
        self.y0 = y0
        self.mu = mu
        self.sigma = sigma

    def simulate_path(self, T, N):
        dt = T / N
        t = np.linspace(0, T, N + 1)
        B = np.random.normal(0, np.sqrt(dt), N).cumsum()
        Y = self.y0 * np.exp((self.mu - 0.5 * self.sigma**2) * t[1:] + self.sigma * B)  # GBM solution
        return t[1:], Y
