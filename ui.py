#!/usr/bin/env python3
import os
import time

def main_menu():
    print("""
    ┌─────────────────────────────────────────────┐
    │  FAST FAILOVER in REDUNDANT PATH NETWORK   │
    ├─────────────────────────────────────────────┤
    │ 1. Compile P4 Program                      │
    │ 2. Launch Network Topology                 │
    │ 3. Configure Forwarding Rules              │
    │ 4. Simulate Link Failure                   │
    │ 5. Exit                                    │
    └─────────────────────────────────────────────┘
    """)

def run_command(choice):
    if choice == "1":
        print("Compiling fast_failover.p4 ...")
        os.system("p4c --target bmv2 --arch v1model fast_failover.p4 -o fast_failover.json")
    elif choice == "2":
        print("Starting topology...")
        os.system("sudo python3 run_topology.py")
    elif choice == "3":
        print("Configuring forwarding rules...")
        os.system("sudo python3 controller.py")
    elif choice == "4":
        print("Simulating failure...")
        os.system("sudo python3 send_failure.py")
    elif choice == "5":
        print("Exiting...")
        exit(0)
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    while True:
        main_menu()
        choice = input("Enter your choice: ")
        run_command(choice)
        time.sleep(1)
