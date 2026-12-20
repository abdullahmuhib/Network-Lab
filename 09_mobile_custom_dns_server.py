# Install: python -m pip install dnslib
# Change WEBSITE_IP to the SERVER PC's Wi-Fi IPv4 address (e.g. 192.168.1.5).
from dnslib import RR, A, QTYPE
from dnslib.server import DNSServer, BaseResolver

WEBSITE_IP = "192.168.0.115"  # CHANGE THIS to your PC's IPv4 address
DOMAIN = "www.cseseven.com."

class CustomResolver(BaseResolver):
    def resolve(self, request, handler):
        reply = request.reply()
        domain = str(request.q.qname).lower()
        if request.q.qtype == QTYPE.A and domain == DOMAIN:
            reply.add_answer(RR(domain, QTYPE.A, rdata=A(WEBSITE_IP), ttl=60))
            print(f"{domain} -> {WEBSITE_IP}")
        return reply

dns = DNSServer(CustomResolver(), address="0.0.0.0", port=53)
print("Custom DNS running on UDP port 53.")
print("Set your phone's Wi-Fi DNS 1 to this PC's IPv4 address.")
dns.start()
