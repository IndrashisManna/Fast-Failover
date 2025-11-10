#!/usr/bin/env python3
import os

def configure_switch():
    print("Configuring forwarding rules for failover test...")

    os.system('simple_switch_CLI --thrift-port 9090 < commands.txt')

if __name__ == "__main__":
    configure_switch()
