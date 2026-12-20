COMPUTER NETWORK LAB - VS CODE QUICK GUIDE

Requirements:
1. Install Python and VS Code.
2. In VS Code install the Microsoft Python extension.
3. Open this folder in VS Code.
4. Open Terminal > New Terminal.
5. Run a file with: python filename.py (or py filename.py).

Experiments:
01 + 02: Open two terminals. Run 01_socket_server.py first, then 02_socket_client.py.
03: Run 03_socket_server.py in terminal 1 and 03_socket_client.py in terminal 2.
04: Run 04_multithread_server.py once. Run 04_multithread_client.py in two or more terminals.
05: Run 05_simple_http_server.py, then browse to http://localhost:8000
06: Run 06_localhost_only_server.py, then browse to http://127.0.0.1:8001
07: Run 07_web_interaction_server.py, then browse to http://127.0.0.1:8002

DNS dependency:
python -m pip install dnslib

08: Run 08_simple_dns_server.py. Test with:
nslookup -port=5353 example.test 127.0.0.1

09 (mobile DNS):
- Connect phone and PC to the same Wi-Fi/hotspot.
- Find PC IPv4 using ipconfig.
- Put that address in WEBSITE_IP in 09_mobile_custom_dns_server.py.
- Run the DNS server. UDP port 53 may require Administrator privileges and a Windows Firewall inbound rule.
- On phone's Wi-Fi network settings, set DNS 1 to the PC IPv4 address (if manual DNS is supported); disable Android Private DNS for this test.
- Open www.cseseven.com. DNS only resolves the name; to display a page, also run a web server on the PC and use a web server listening on port 80, or visit http://www.cseseven.com:8000 if using port 8000.
- Restore DNS to Automatic after the experiment.

10: Edit DOMAIN_IP entries with your desired names and real LAN IPv4 addresses.
Test from PC (if DNS server is on port 53):
nslookup www.cseseven.com 127.0.0.1

Important:
- Use only on your own lab network and devices.
- DNS scripts 09 and 10 bind to all network interfaces (0.0.0.0).
- If port 53 is already occupied, stop the other DNS service or use a different port for local testing.
- For another device, replace 127.0.0.1 in client code with the server PC's LAN IPv4 address.
