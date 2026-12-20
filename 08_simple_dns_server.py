# Install dependency first: python -m pip install dnslib
from dnslib import DNSRecord, RR, A, QTYPE
from dnslib.server import DNSServer, BaseResolver

DOMAIN_IP = {"example.test.": "127.0.0.1"}

class MyResolver(BaseResolver):
    def resolve(self, request, handler):
        reply = request.reply()
        domain = str(request.q.qname).lower()
        if request.q.qtype == QTYPE.A and domain in DOMAIN_IP:
            reply.add_answer(RR(domain, QTYPE.A, rdata=A(DOMAIN_IP[domain]), ttl=60))
            print(f"Resolved {domain} -> {DOMAIN_IP[domain]}")
        else:
            print("No record for:", domain)
        return reply

server = DNSServer(MyResolver(), address="127.0.0.1", port=53)
print("Simple DNS server running on 127.0.0.1:53")
server.start()
