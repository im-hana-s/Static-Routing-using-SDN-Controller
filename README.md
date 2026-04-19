#  Static Routing using SDN Controller (POX + Mininet)

---

##  Problem Statement

Implement **static routing paths using an SDN controller** by manually installing OpenFlow flow rules. The solution must demonstrate controller–switch interaction, flow rule design (match–action), and correct packet forwarding behavior.

---

##  Objective

* Implement static routing using an SDN controller
* Install flow rules manually (no learning switch)
* Demonstrate controller–switch interaction
* Validate packet delivery
* Perform failure and regression testing

---

## Concept Overview

In Software Defined Networking (SDN), the **control plane** (controller) decides how packets should flow, while the **data plane** (switches) executes those rules.

This project uses:

* **POX Controller** → installs flow rules
* **Mininet** → emulates network topology
* **OpenFlow** → protocol for communication

Each switch is programmed with **static match–action rules**:

* **Match:** incoming port (`in_port`)
* **Action:** forward to a specific output port

---

##  Network Topology

```
h1 ── s1 ── s2 ── s3 ── h2
```

* h1 and h2 are hosts
* s1, s2, s3 are OpenFlow switches
* Controller installs static routing rules across switches

---

##  Setup Instructions

### 1. Install Mininet

```bash
sudo apt update
sudo apt install mininet -y
```

---

### 2. Clone POX Controller

```bash
cd ~
git clone https://github.com/noxrepo/pox.git
```

---

### 3. Project Structure

```
SDN-Static-Routing/
│── topology.py
│── static_pox.py
│── screenshots/
│── README.md
```

---

## Execution Steps

### Step 1: Run Controller

```bash
cd ~/pox
./pox.py log.level --DEBUG openflow.of_01 static_pox
```

---

### Step 2: Run Mininet Topology

```bash
cd ~/sdn-project
sudo mn -c
sudo mn --custom topology.py --topo static --controller=remote,ip=127.0.0.1,port=6633
```

---

### Step 3: Verify Connectivity

```bash
pingall
```

Expected Output:

```
0% dropped
```

---

##  Flow Rule Implementation

Each switch is configured with static flow rules:

Example:

```
in_port=1 → output:2
in_port=2 → output:1
```

These rules ensure deterministic packet forwarding without dynamic learning.

---

##  Viewing Flow Tables

Run (while Mininet is running):

```bash
sh ovs-ofctl dump-flows s1
sh ovs-ofctl dump-flows s2
sh ovs-ofctl dump-flows s3
```

---

## Test Scenarios

###  Test Case 1: Normal Communication

```bash
pingall
```

Result: **0% packet loss**

---

###  Test Case 2: Failure Scenario

```bash
sh ovs-ofctl del-flows s2
pingall
```

Result: **Packet loss occurs**

---

###  Test Case 3: Regression Test

* Restart controller
* Re-run Mininet
* Run `pingall`

Result: **Connectivity restored**

---

## Proof of Execution

Screenshots included in `/screenshots`:

* `ping.png` → Successful communication
* `flow_s1.png` → Flow rules in switch s1
* `flow_s2.png` → Flow rules in switch s2
* `flow_s3.png` → Flow rules in switch s3
* `failure.png` → Packet drop after deleting flows
* `regression.png` → Restart mininet and run pingall
* `wireshark.png` → Wireshark output of OFPT FLOW MOD
* `controller` → decides how packets should be forwarded
* `exit_mininet.png` → Exit from mininet
* `failure.png` → Packet drop after deleting flows
* `dump_flow.png` → shows how the switch is forwarding packets
* `mininet.png` → shows mininet activation

---

##  Key Observations

* Flow rules are **installed by the controller**, not learned dynamically
* Packet forwarding strictly follows defined rules
* Removing flow rules disrupts communication
* Reinstalling rules restores network behavior

---

##  Conclusion

This project successfully demonstrates **static routing using SDN principles**.
The controller explicitly defines network behavior using OpenFlow rules, ensuring predictable and controlled packet forwarding. Testing confirms both correctness and robustness of the implementation.
