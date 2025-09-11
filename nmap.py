import nmap

nm = nmap.PortScanner()

def scan_nmap(hostf,argumentsf):
    try:    
        nm.scan(hosts=hostf, arguments=argumentsf, sudo=True)
        open_ports = []
        closed_ports = []
        services = []
        up_hosts = []
        
        for host in nm.all_hosts():
            if nm[host].state() == 'up':
                up_hosts.append(host)
                
            for proto in nm[host].all_protocols():
                for port, info in nm[host][proto].items():
                    port_str = f"{proto.upper()}/{port}"
                    
                    if info['state'] == 'open':
                        open_ports.append(port_str)
                        services.append(f"{info['name']} ({port})")
                    else:
                        closed_ports.append(port_str)
        
        return {
            'up_hosts': up_hosts,
            'open_ports': open_ports,
            'closed_ports': closed_ports,
            'services': services
            }
        
    except Exception as e:
        print(f"Ошибка: {e}")
        return None

