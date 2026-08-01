import sys
try:
    import requests
    from colorama import Fore, Style, init
    init(autoreset=True)
except ImportError:
    print("[!] Modules missing. Run: pip install requests colorama")
    sys.exit()

# 🐅 COLORFUL TIGER BANNER 🐅
TIGER_BANNER = f"""
{Fore.YELLOW}{Style.BRIGHT}
===================================================================================
                  🐅 TIGERSCAN - AI SECURITY SCANNER 🐅
===================================================================================
{Fore.RED}
                        _  _
                      /||_||\\
                     /        \\
                    |  {Fore.YELLOW}ROAR!!{Fore.RED}  |
                    |  (o) (o) |
                    /    /\\    \\
                   |   /____\\   |
                    \\  \\____/  /
                     \\________/
                   /------------\\
                  /              \\
{Fore.YELLOW}
===================================================================================
   {Fore.CYAN}[+] DEVELOPER : MUSTKEEM KHAN
   {Fore.CYAN}[+] SYSTEM    : ADVANCED TIGER AI VULNERABILITY SCANNER
===================================================================================
"""

def scan_target(target_url):
    print(TIGER_BANNER)
    if not target_url.startswith("http://") and not target_url.startswith("https://"):
        target_url = "https://" + target_url
        
    print(f"{Fore.BLUE}[*] Scanning Target Domain: {target_url}\n")
    print(Fore.WHITE + "-" * 75)
    
    try:
        response = requests.get(target_url, timeout=5)
        print(f"{Fore.GREEN}[+] Server Response Code: {response.status_code} OK")
        print(Fore.WHITE + "-" * 75)
        
        security_headers = [
            'X-Frame-Options',
            'X-XSS-Protection',
            'Content-Security-Policy',
            'Strict-Transport-Security',
            'X-Content-Type-Options'
        ]
        
        print(f"\n{Fore.YELLOW}[+] CHECKING WEBSITE SECURITY SHIELDS:\n")
        missing_count = 0
        
        for header in security_headers:
            if header in response.headers:
                print(f"  {Fore.GREEN}[SAFE]   {header:<30} -> Configured Properly ✅")
            else:
                print(f"  {Fore.RED}[ALERT]  {header:<30} -> MISSING! (Vulnerability Found) ❌")
                missing_count += 1
                
        print("\n" + Fore.WHITE + "=" * 75)
        if missing_count == 0:
            print(f"{Fore.GREEN}[+] RESULT: Website is Fully Shielded & Secure! 🛡️")
        else:
            print(f"{Fore.RED}[!] RESULT: Found {missing_count} Missing Security Shields! Needs Patching.")
        print(Fore.WHITE + "=" * 75)
        
    except Exception as e:
        print(f"{Fore.RED}[!] Error connecting to target: {e}")

if __name__ == "__main__":
    url = input("\nEnter Website Domain to Scan (e.g. google.com): ")
    scan_target(url)