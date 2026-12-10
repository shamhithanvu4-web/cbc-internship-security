
# Day 2: Networks - IP, Ports and Services

What I built: Created a Python port scanner to check nine common ports on my own machine (127.0.0.1).

What it printed: Displayed the ports that were open and their associated services.

What I learned: An IP address identifies a machine, while ports identify communication endpoints. Port 8000 was open because my script started a local web server.

## Port observations

- 8000 - HTTP-alt: Open because the script started a local server.
- Other ports: No service was detected if they did not appear in the scan output.

## Why port awareness matters

Open ports can indicate services accepting network connections. Understanding them helps identify which services are running.

![output](output.png)
