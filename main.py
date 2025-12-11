import system_module
import network_module
import control_module

# Main Application Logic
def main():
    print("=== System & Network Analyzer ===")
# System info
    print("\n[System Info]")
    print(system_module.get_system_info())
# CPU & Memory
    print("\n[CPU Info]")
    print(system_module.get_cpu_info())
    print("\n[Memory Info]")
    print(system_module.get_memory_info())
# Network
    print("\n[Network Interfaces]")
    print(network_module.get_interfaces())
    print("\n[Connections]")
    print(network_module.get_connections())
    print("\n[Latency Test]")
    print(network_module.test_latency())
# Example control
    print("\n[Control Example]")
    result = control_module.run_command("echo Hello from analyzer")
    print(result.stdout)
if __name__ == "__main__":
    main()
