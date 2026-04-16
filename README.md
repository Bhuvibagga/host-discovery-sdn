# Host Discovery Service using SDN

##  Problem Statement

The objective of this project is to implement a Host Discovery Service in a Software Defined Network (SDN) using Mininet and POX controller. The system dynamically detects hosts and maintains a database mapping hosts to switch ports.

---

##  Technologies Used

* Mininet (Network Emulator)
* POX Controller
* OpenFlow Protocol
* Python

---

##  Setup & Execution Steps

### Step 1: Run Controller

```bash
./pox.py forwarding.l2_learning host_discovery
```

### Step 2: Run Mininet (2 Hosts)

```bash
sudo mn --controller=remote,port=6633 --topo single,2
```

### Step 3: Test Connectivity

```bash
pingall
```

---

##  Test Scenarios

### 1. Normal Scenario (2 Hosts)

* All hosts communicate successfully
* Output: 0% packet loss

### 2. Scalability Scenario (3 Hosts)

```bash
sudo mn --controller=remote,port=6633 --topo single,3
```

* More hosts added
* Output: 0% packet loss

### 3. Failure Scenario

```bash
link s1 h1 down
pingall
```

* Connectivity is partially lost
* Packet loss observed

---

##  Output

* Hosts are dynamically detected by the controller
* Host table is updated in real-time
* Logs show MAC address, switch ID, and port mapping

---

##  Proof of Execution

Screenshots included:

* normal.png (2 hosts)
* 3hosts.png (3 hosts)
* failure.png (link failure)
* logs.png (host discovery logs)

---

##  Conclusion

This project successfully demonstrates host discovery in an SDN environment. The controller dynamically detects hosts and maintains an updated host table, validating centralized control in SDN.

---

##  References

* Mininet Documentation
* POX Controller Documentation
