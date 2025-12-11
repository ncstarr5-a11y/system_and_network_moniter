import psutil
import socket

# Network Module for Network Operations
try:
    import netifaces
    _HAS_NETIFACES = True
except Exception:
    _HAS_NETIFACES = False

def get_interfaces():
    """
    Return a list of interface names. Use netifaces if available,
    otherwise fall back to psutil.net_if_addrs().
    """
    if _HAS_NETIFACES:
        return list(netifaces.interfaces())
    return list(psutil.net_if_addrs().keys())

def get_connections():
    return psutil.net_connections()

def test_latency(host="8.8.8.8", port=53, timeout=2):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect((host, port))
        return "reachable"
    except Exception as e:
        return f"unreachable: {e}"
    finally:
        s.close()

if __name__ == "__main__":
    print("netifaces available:", _HAS_NETIFACES)
    print("Interfaces:", get_interfaces())
    print("Connections (first 5):", get_connections()[:5])
    print("Latency test:", test_latency())

