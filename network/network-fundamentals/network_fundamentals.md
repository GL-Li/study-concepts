Source: https://learn.microsoft.com/en-us/training/modules/network-fundamentals/1-introduction

## Network types and topologies to use when you design a network
A network is a collection of network-enabled devices.

### Network types
#### personal area network (PAN)
PAN provides networking needs around an individual.
- example devices: laptop, smarkphone, smartwatch
- typically connected through bluetootch

#### local area network (LAN)
LAN provides networking needs around a single location, such as an office, a school, and a university.
- typically privately owned and requires authentication and authoriation
- most commonly used network type

#### Metropolitan area network (MAN)
MAN provides networking capabilities between different location with a large area such city and metropolitan area.
- MAN is scope label, not a required tier, that is, LAN can directly connect to WAN without MAN.

#### wide area network (WAN)
WAN provides networking capabilities between different geographical locations locally or worldwide.
- LANs join a WAN through ISP, internet service provider

### Network topologies
A network topoloy describes the physical composition of a network.

#### bus
In a bus topology, each network device is connected to a single network cable.

#### ring
In a ring toplogy, each network device is connected to its neighbore to form a  ring.

#### mesh
**Physical mesh**: each network device connects to **every** other device in the network.

**Logical mesh**: each device can see any other device in the network by using network **protocals**

#### star
Each device connects to a centralized hub or switch. The most commonly used topology.

### Ethernet
Ethernet is the networking standard that is synonymous with wire-based LAN networks, and is also used in MAN and WAN networks.


## Types of network devices to use when you build a network
https://learn.microsoft.com/en-us/training/modules/network-fundamentals/3-network-infrastructure

### Network standards
Network standards provide a framework that enables the interoperability between devices.

The 802 family of standards.

### Network infrastructure

#### MAC (media access control) address
MAC address is a unique identifier assigned to every network-enabled device at the time of manufacture, also called
- burned-in address
- ethernet hardward address, or
- physical address

#### repeater
Signal amplifier

#### bridge
A bridge divides a network into network segments and can filter and forward data packets between these segments.

#### hub
A hub acts as a multiport repeater on a network.

#### switch
A switch combines the functionality of a bridge and a hub.

#### router
Routers link networkds with different rangeed addresses together. 
- also called gateway
- config router with a default gateway IP address, usually `192.168.1.1`


## Network protocols to use when you implement a network
https://learn.microsoft.com/en-us/training/modules/network-fundamentals/4-network-protocols

### Network protocols
A network protocol is a set of conditions and rules that specify how network devices communicate on a given network.

### Network address
A network address is a unique identifier that identifies a network-enabled device.

**MAC**: media access control address that identifies the network interface on the hardware level.

**IP**: internet protocol address that identifies the network interface on the software level.

### Data packet
A data packet is a unit that is used to describe the message that two devices on a network send each other.

### datagram
A datagram is a data packet of a unreliable service, where delivery cannot be guaranteed.

### routing
Routing refers to the mechanism used to make sure that data packets follow the correct delivery path between the seidning and receiving devices on the networks.

### Protocol categories
Three categories:
- network communication protocols
- network security protocols
- network management protocols

### Network communication protocols
Communication protocols focus on establishing and maintaining a connection between devices.

**Three fundamental protocols** of all internet-based networks:
- Transmission control protocol (TCP): TCP devides data into data packets.
- Internet protocol (IP): IP encapsulates the data packet to be delivered and adds an address header.
- User datagrapm protocol (UDP): UDP is a connectionless protocol that offers a low-latency and loss-tolerant implementation.

**Other protocols** based on a type of application
- Hypertext transfer protocol (HTTP): uses TCP/IP to deliver web page content and download/upload files from remote servers
- File transfer protocol (FTP): transfer files between different computers on a network
- Post office protocol 3 (POP3): uses TCP for the management and delivery of emails
- Simple mail transfer protocol (SMTP): another protocol for email
- Interactive Maile Access Protocol (IMAP): the most powerful of the three protocols for email

### Network security protocols
These protocols encrypt in-transmission messages between users, services, and applications.

**Secure Socket Layer (SSL)**: provide a secure and encrypted connection between your computer and the target server or device that you access over the internet.

**Transport Layer Security (TLS)**: stronger replacement of SSL

**Hypertext Transfer Protocol Secure (HTTPS)**: more secure version of HTTP by using TLS or SSL.

**Secure Shell (SSH)**: 

**Kerberos**: a validation protocol provides a robust authentication for client-server-based application through secret-key cryptography.

### Network management protocols
For network administrators to monitor their networks and any devices attached to them.

**Simple Network Management Protocol (SNMP)**: allow for connecton of data from devices on the network

**Internet Control Message Protocol (ICMP)**: allows network-connected devices to send warning and error message, along with operation information about the success and failure of a connection request, or if a service is unavailable.

### Ports
A port is a logical construct that allows the routing of incoming messages to specific processes.

**well-known port numbers**: first 1024 ports, reserved for the commonly used services
- 20: File Transfer Protocol for data transfer
- 21: FTP for commmand control
- 22: ssh for secure autentication
- 80: http for use in the web
- 443: HTTP secure HTTP over TLS/SSL

**ephemeral ports**: 1025 - 65535 for other uses

### Internet Protocol Suite (IPS)
A collection of communication protocols, also called a protocol stack


## IP address standards and services
https://learn.microsoft.com/en-us/training/modules/network-fundamentals/5-ip-tcp-basics

### What is TCP/IP
