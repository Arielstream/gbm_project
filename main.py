from pygbm import GBMSimulator
import matplotlib.pyplot as plt

sim = GBMSimulator(1.0, 0.05, 0.2)
t, y = sim.simulate_path(1.0, 100)

plt.plot(t, y)
plt.xlabel("Time")
plt.ylabel("Y(t)")
plt.title("Simulated GBM Path")
plt.show()
