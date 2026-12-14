from ipaddress import ip_address

def respond(ip):
    address = ip_address(ip)
    if address.is_loopback or address.is_unspecified:
        return "protected address: review only"
    return "simulated containment:review IP"


