#!/usr/bin/env python3
from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.topo import Topo
from mininet.cli import CLI
from mininet.link import TCLink
from mininet.log import setLogLevel, info

def create_topology():
    net = Mininet(controller=RemoteController, link=TCLink, switch=OVSSwitch)
    info("*** Creating nodes\n")
    h1 = net.addHost("h1", ip="10.0.1.1/24")
    h2 = net.addHost("h2", ip="10.0.2.2/24")

    s1 = net.addSwitch("s1")
    s2 = net.addSwitch("s2")

    info("*** Creating links\n")
    net.addLink(h1, s1)
    net.addLink(s1, s2)  # primary
    net.addLink(s1, s2)  # backup
    net.addLink(s2, h2)

    info("*** Starting network\n")
    net.start()

    info("*** Running basic tests\n")
    net.pingAll()

    CLI(net)
    net.stop()

if __name__ == "__main__":
    setLogLevel("info")
    create_topology()
