import nmap
import json
import asyncio

class AsyncNmapScanner:
    def __init__(self):
        self.nm = nmap.PortScanner()

    async def scan_async(self, hosts, arguments, ports):
        """Async nmap scan with results processing"""
        try:
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(
                None, 
                lambda: self.nm.scan(hosts=hosts, arguments=arguments, ports=ports, sudo=True)
            )
            return self._get_scan_results()
        except Exception as e:
            return f"Error: {e}"

    def _get_scan_results(self):
        """Process and return scan results in JSON format"""
        results = {
            'hosts': [],
            'open_ports': [],
            'services': []
        }
        
        for host in self.nm.all_hosts():
            host_info = {
                'ip': host,
                'status': self.nm[host].state(),
                'ports': []
            }
            
            if self.nm[host].state() == 'up':
                for proto in self.nm[host].all_protocols():
                    for port, info in self.nm[host][proto].items():
                        port_info = {
                            'protocol': proto,
                            'port': port,
                            'state': info['state'],
                            'service': info['name']
                        }
                        
                        host_info['ports'].append(port_info)
                        
                        if info['state'] == 'open':
                            results['open_ports'].append(f"{proto.upper()}/{port}")
                            results['services'].append(f"{info['name']} ({port})")
            
            results['hosts'].append(host_info)
        
        return json.dumps(results, indent=2)

async def main():
    scanner = AsyncNmapScanner()
    
    hosts = input('Enter hosts: ')
    arguments = input('Enter arguments (default: -sS -T4): ') or '-sS -T4'
    ports = input('Enter ports (default: 1-1000): ') or '1-1000'
    
    print(f"\nScanning {hosts}...")
    result = await scanner.scan_async(hosts, arguments, ports)
    print(result)

if __name__ == "__main__":
    asyncio.run(main())