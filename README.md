# simple_automatic_nmap
Nmap Scanner Wrapper
Python wrapper for python-nmap providing structured network scan results.

Features
            Host discovery & port scanning
            
            Service detection & version identification
            
            Full Nmap argument support
            
            Error handling

Quick Start
            bash
            pip install python-nmap
            python
            from nmap_scanner import scan_nmap
            result = scan_nmap("192.168.1.1", "-sS -p 1-1000")
            print(result['open_ports'])  # ['TCP/80', 'TCP/443']
            Usage
            python
            # Basic scan
            scan_nmap("target.com", "-sS")
            
            # Service detection  
            scan_nmap("target", "-sV")
            
            # Network range
            scan_nmap("192.168.1.0/24", "-sn")
            Requirements
            Python 3.6+

Nmap installed

            Root privileges for certain scans

Legal Notice
            Use only on networks you own or have explicit permission to scan. Unauthorized scanning may be illegal.

License
            MIT License - see LICENSE file for details.
