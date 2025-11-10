#!/usr/bin/env python3
from mininet.net import Mininet
from time import sleep

def simulate_failure():
    print("Simulating link failure and monitoring reroute...")
    net = Mininet()
    net.start()
    print("Initial ping test:")
    net.pingAll()

    print("Bringing down link s1–s2 (primary)...")
    net.configLinkStatus("s1", "s2", "down")
    sleep(2)

    print("Rerouting should now occur via backup path.")
    net.pingAll()

    net.stop()

if __name__ == "__main__":
    simulate_failure()
