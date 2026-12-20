# Install: python -m pip install dnslib
# Replace the sample IPs with the IPv4 address of your PC or other LAN devices.
from dnslib import RR, A, QTYPE
from dnslib.server import DNSServer, BaseResolver

DOMAIN_IP = {
    "www.cseseven.com.": "192.168.1.5",
    "www.mylab.test.": "192.168.1.5",
    "www.pythonlab.test.": "192.168.1.10",
}

class MultiDomainResolver(BaseResolver):
    def resolve(self, request, handler):
        reply = request.reply()
        domain = str(request.q.qname).lower()
        if request.q.qtype == QTYPE.A and domain in DOMAIN_IP:
            ip = DOMAIN_IP[domain]
            reply.add_answer(RR(domain, QTYPE.A, rdata=A(ip), ttl=60))
            print(f"{domain} -> {ip}")
        else:
            print("Domain not found:", domain)
        return reply

dns = DNSServer(MultiDomainResolver(), address="0.0.0.0", port=53)
print("Multiple-domain DNS server running on UDP port 53.")
dns.start()
