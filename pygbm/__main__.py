import argparse
from .gbm_simulator import GBMSimulator
import matplotlib.pyplot as plt
import os

def parse_args(argv=None):
    p = argparse.ArgumentParser(prog="pygbm")
    sub = p.add_subparsers(dest="cmd", required=True)
    sim = sub.add_parser("simulate", help="simulate GBM and save/plot result")
    sim.add_argument("--y0", type=float, default=1.0)
    sim.add_argument("--mu", type=float, default=0.05)
    sim.add_argument("--sigma", type=float, default=0.2)
    sim.add_argument("--T", type=float, default=1.0)
    sim.add_argument("--N", type=int, default=100)
    sim.add_argument("--output", type=str, default=None, help="output image filename (png)")
    return p.parse_args(argv)

def run_simulate(args):
    sim = GBMSimulator(args.y0, args.mu, args.sigma)
    t, y = sim.simulate_path(args.T, args.N)
    plt.figure(figsize=(8,6))
    plt.plot(t, y, label="GBM Path")
    plt.xlabel("Time")
    plt.ylabel("Y(t)")
    plt.title("Simulated GBM Path")
    plt.legend()
    if args.output:
        outdir = os.path.dirname(args.output)
        if outdir:
            os.makedirs(outdir, exist_ok=True)
        plt.savefig(args.output, bbox_inches="tight")
        print(f"Saved plot to {args.output}")
    else:
        plt.show()

def main(argv=None):
    args = parse_args(argv)
    if args.cmd == "simulate":
        run_simulate(args)

if __name__ == "__main__":
    main()
