import os
import platform
import threading
import time

# Colors and Branding
PINK = '\033[95m'
YELLOW = '\033[93m'
RESET = '\033[0m'

TITLE = f"{PINK}IP Pacemaker {YELLOW}by Caleb Drawhorn{RESET}"

def pulse(target):
    """Sends a single ping and prints the status."""
    # Determine the operating system for the correct flag
    param = '-n' if platform.system().lower() == 'windows' else '-c'
    
    # Executing ping command
    # We redirect output to devnull to keep the 'live feed' clean
    response = os.system(f"ping {param} 1 {target} > {'nul' if platform.system().lower() == 'windows' else '/dev/null'} 2>&1")

    if response == 0:
        print(f"{PINK}[HEARTBEAT]{RESET} {YELLOW}Packet delivered to {target}{RESET}")
    else:
        print(f"{PINK}[FLATLINED]{RESET} {YELLOW}Target: {target} is unresponsive{RESET}")

def start_pacemaker():
    print(TITLE)
    target_ip = input("Enter IP or Domain to pace: ").strip()
    
    # Control the speed: higher thread count = faster pings
    print(f"Starting high-speed feed on {target_ip}...\n")
    
    try:
        while True:
            # Spawning threads for maximum speed
            thread = threading.Thread(target=pulse, args=(target_ip,))
            thread.daemon = True
            thread.start()
            
            # This delay controls the 'pulse' rate. 
            # 0.05 is extremely fast. Adjust to 0.01 for absolute maximum.
            time.sleep(0.05) 
            
    except KeyboardInterrupt:
        print(f"\n{YELLOW}Pacemaker stopped. Patient status: Unknown.{RESET}")

if __name__ == "__main__":
    start_pacemaker()