#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CSK DEVICE INFO - Professional System Information Tool
Author: CSK Development
Version: 2.0.0
Description: Cross-platform device information tool with beautiful terminal output
"""

import os
import sys
import platform
import socket
import subprocess
import datetime
import json
import time
from pathlib import Path
from typing import Dict, Any, List, Optional

# Required modules installation check
required_modules = ['psutil', 'colorama']
missing_modules = []

for module in required_modules:
    try:
        __import__(module)
    except ImportError:
        missing_modules.append(module)

if missing_modules:
    print("\n" + "="*60)
    print(" MISSING DEPENDENCIES ".center(60, '#'))
    print("="*60)
    print(f"\nThe following modules are required: {', '.join(missing_modules)}")
    print("\nInstalling missing modules...")
    
    for module in missing_modules:
        print(f"Installing {module}...")
        result = os.system(f"{sys.executable} -m pip install {module}")
        if result != 0:
            print(f"Failed to install {module}. Please install manually:")
            print(f"pip install {module}")
            sys.exit(1)
    
    print("\n✓ All modules installed successfully!")
    print("Please run the script again.")
    sys.exit(0)

# Now import after ensuring installation
import psutil
from colorama import init, Fore, Back, Style

# Initialize colorama for cross-platform colored output
init(autoreset=True)

# ========================== ASCII BANNERS ==========================
BANNER = f"""
{Fore.CYAN}{Style.BRIGHT}
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║     ██████  ███████ ██   ██     ██████  ███████ ██    ██                    ║
║    ██      ██      ██  ██      ██   ██ ██      ██    ██                    ║
║    ██      █████   █████       ██   ██ █████   ██    ██                    ║
║    ██      ██      ██  ██      ██   ██ ██      ██    ██                    ║
║     ██████ ███████ ██   ██     ██████  ███████  ██████                     ║
║                                                                              ║
║                         {Fore.YELLOW}DEVICE INFORMATION TOOL{Fore.CYAN}                              ║
║                         {Fore.GREEN}Version 2.0.0{Fore.CYAN}                                          ║
║                                                                              ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                  {Fore.WHITE}Windows • Linux • Termux (Android){Fore.CYAN}                           ║
╚══════════════════════════════════════════════════════════════════════════════╝
{Style.RESET_ALL}"""

SECTION_HEADER = """
{color}┌{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}┐{reset}
{color}│{reset} {color}{title:^50}{reset} {color}│{reset}
{color}└{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}─{0}┘{reset}"""

# ========================== UTILITY FUNCTIONS ==========================
def clear_screen():
    """Clear terminal screen"""
    os.system('cls' if platform.system() == 'Windows' else 'clear')

def is_termux() -> bool:
    """Check if running in Termux environment"""
    return 'com.termux' in os.environ.get('PREFIX', '') or os.path.exists('/data/data/com.termux')

def print_section(title: str, color: str = Fore.GREEN) -> None:
    """Print formatted section header"""
    print(SECTION_HEADER.format('─', title=title.upper(), color=color, reset=Style.RESET_ALL))

def print_key_value(key: str, value: Any, key_color: str = Fore.YELLOW, value_color: str = Fore.WHITE) -> None:
    """Print key-value pair with colors"""
    print(f"  {key_color}▶{Style.RESET_ALL} {key_color}{key}:{Style.RESET_ALL} {value_color}{value}{Style.RESET_ALL}")

def print_subheader(text: str, color: str = Fore.CYAN) -> None:
    """Print subheader"""
    print(f"  {color}┌─ {text}{Style.RESET_ALL}")

def print_subitem(key: str, value: Any) -> None:
    """Print subitem with proper indentation"""
    print(f"  {Fore.CYAN}│{Style.RESET_ALL}  {Fore.YELLOW}{key}:{Style.RESET_ALL} {Fore.WHITE}{value}{Style.RESET_ALL}")

def format_bytes(bytes: int) -> str:
    """Convert bytes to human readable format"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024.0:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024.0
    return f"{bytes:.2f} PB"

def get_public_ip() -> str:
    """Get public IP address"""
    try:
        import urllib.request
        with urllib.request.urlopen('https://api.ipify.org', timeout=3) as response:
            return response.read().decode('utf-8')
    except:
        return "Not Available"

# ========================== SYSTEM INFORMATION FUNCTIONS ==========================
def get_os_info() -> Dict[str, str]:
    """Get operating system information"""
    info = {}
    try:
        info['system'] = platform.system()
        info['release'] = platform.release()
        info['version'] = platform.version()
        info['architecture'] = platform.machine()
        info['hostname'] = socket.gethostname()
        info['python_version'] = platform.python_version()
        
        if is_termux():
            info['environment'] = "Termux on Android"
            try:
                result = subprocess.run(['getprop', 'ro.build.version.release'], 
                                      capture_output=True, text=True)
                info['android_version'] = result.stdout.strip() or "Unknown"
            except:
                info['android_version'] = "Unknown"
    except Exception as e:
        info['error'] = str(e)
    return info

def get_device_info() -> Dict[str, str]:
    """Get device hardware information"""
    info = {}
    
    if is_termux():
        # Termux/Android specific info
        props = [
            ('manufacturer', 'ro.product.manufacturer'),
            ('model', 'ro.product.model'),
            ('android_version', 'ro.build.version.release'),
            ('serial', 'ro.serialno'),
            ('brand', 'ro.product.brand'),
            ('device', 'ro.product.device'),
            ('hardware', 'ro.hardware')
        ]
        
        for key, prop in props:
            try:
                result = subprocess.run(['getprop', prop], capture_output=True, text=True)
                info[key] = result.stdout.strip() or "Unknown"
            except:
                info[key] = "Unknown"
    else:
        # Windows/Linux generic device info
        try:
            if platform.system() == 'Windows':
                try:
                    result = subprocess.run(['wmic', 'csproduct', 'get', 'name,vendor,identifyingnumber'], 
                                          capture_output=True, text=True, shell=True)
                    lines = result.stdout.strip().split('\n')
                    if len(lines) > 1:
                        data = lines[1].split()
                        if len(data) >= 3:
                            info['model'] = data[0]
                            info['manufacturer'] = data[1]
                            info['serial'] = data[2]
                except:
                    info['manufacturer'] = "Unknown"
                    info['model'] = "Unknown"
                    info['serial'] = "Not available"
            else:
                # Linux
                try:
                    with open('/sys/devices/virtual/dmi/id/product_name', 'r') as f:
                        info['model'] = f.read().strip()
                except:
                    info['model'] = "Unknown"
                
                try:
                    with open('/sys/devices/virtual/dmi/id/sys_vendor', 'r') as f:
                        info['manufacturer'] = f.read().strip()
                except:
                    info['manufacturer'] = "Unknown"
                
                try:
                    with open('/sys/devices/virtual/dmi/id/product_serial', 'r') as f:
                        info['serial'] = f.read().strip()
                except:
                    info['serial'] = "Not available"
        except:
            info['manufacturer'] = "Unknown"
            info['model'] = "Unknown"
            info['serial'] = "Not available"
    
    return info

def get_cpu_info() -> Dict[str, Any]:
    """Get CPU information"""
    info = {}
    try:
        info['physical_cores'] = psutil.cpu_count(logical=False)
        info['logical_cores'] = psutil.cpu_count(logical=True)
        info['cpu_usage'] = psutil.cpu_percent(interval=1)
        
        freq = psutil.cpu_freq()
        if freq:
            info['cpu_frequency'] = f"{freq.current:.0f} MHz"
            if freq.max > 0:
                info['max_frequency'] = f"{freq.max:.0f} MHz"
        else:
            info['cpu_frequency'] = "Unknown"
        
        # Get CPU name if possible
        if platform.system() == 'Linux':
            try:
                with open('/proc/cpuinfo', 'r') as f:
                    for line in f:
                        if 'model name' in line:
                            info['cpu_name'] = line.split(':')[1].strip()
                            break
            except:
                info['cpu_name'] = "Unknown"
        elif platform.system() == 'Windows':
            try:
                result = subprocess.run(['wmic', 'cpu', 'get', 'name'], 
                                      capture_output=True, text=True, shell=True)
                lines = result.stdout.strip().split('\n')
                if len(lines) > 1:
                    info['cpu_name'] = lines[1].strip()
            except:
                info['cpu_name'] = "Unknown"
        
        # Per-core usage
        info['per_core_usage'] = psutil.cpu_percent(interval=0.5, percpu=True)
        
    except Exception as e:
        info['error'] = str(e)
    
    return info

def get_memory_info() -> Dict[str, Any]:
    """Get memory information"""
    info = {}
    try:
        mem = psutil.virtual_memory()
        info['total'] = format_bytes(mem.total)
        info['available'] = format_bytes(mem.available)
        info['used'] = format_bytes(mem.used)
        info['percentage'] = f"{mem.percent}%"
        info['free'] = format_bytes(getattr(mem, 'free', 0))
        
        # Swap memory
        swap = psutil.swap_memory()
        info['swap_total'] = format_bytes(swap.total)
        info['swap_used'] = format_bytes(swap.used)
        info['swap_percentage'] = f"{swap.percent}%"
    except Exception as e:
        info['error'] = str(e)
    
    return info

def get_storage_info() -> List[Dict[str, Any]]:
    """Get storage partition information"""
    partitions = []
    try:
        for partition in psutil.disk_partitions():
            try:
                usage = psutil.disk_usage(partition.mountpoint)
                partition_info = {
                    'device': partition.device,
                    'mountpoint': partition.mountpoint,
                    'fstype': partition.fstype,
                    'total': format_bytes(usage.total),
                    'used': format_bytes(usage.used),
                    'free': format_bytes(usage.free),
                    'percentage': f"{usage.percent}%"
                }
                partitions.append(partition_info)
            except PermissionError:
                continue
    except Exception as e:
        print(f"  {Fore.RED}Error getting storage info: {e}{Style.RESET_ALL}")
    
    return partitions

def get_battery_info() -> Dict[str, Any]:
    """Get battery information"""
    info = {}
    
    if is_termux():
        # Termux battery status
        try:
            result = subprocess.run(['termux-battery-status'], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                battery_data = json.loads(result.stdout)
                info['percentage'] = f"{battery_data.get('percentage', 'Unknown')}%"
                info['status'] = battery_data.get('status', 'Unknown').capitalize()
                info['health'] = battery_data.get('health', 'Unknown').capitalize()
                info['temperature'] = f"{battery_data.get('temperature', 'Unknown')}°C"
                info['plugged'] = "Yes" if battery_data.get('plugged', '') else "No"
                info['current'] = battery_data.get('current', 'Unknown')
            else:
                info['error'] = "Termux battery status not available"
        except:
            info['error'] = "Run: pkg install termux-api"
    else:
        # Windows/Linux battery info
        try:
            battery = psutil.sensors_battery()
            if battery:
                info['percentage'] = f"{battery.percent}%"
                info['plugged'] = "Yes" if battery.power_plugged else "No"
                
                if battery.secsleft != -1:
                    hours = battery.secsleft // 3600
                    minutes = (battery.secsleft % 3600) // 60
                    info['time_left'] = f"{hours}h {minutes}m"
                else:
                    info['time_left'] = "Unknown"
                    
                # Try to get additional battery info on Windows
                if platform.system() == 'Windows':
                    try:
                        result = subprocess.run(['powercfg', '/batteryreport'], 
                                              capture_output=True, text=True, shell=True)
                        info['health'] = "Check battery report"
                    except:
                        pass
            else:
                info['error'] = "No battery detected"
        except:
            info['error'] = "Battery information unavailable"
    
    return info

def get_network_info() -> Dict[str, Any]:
    """Get network information"""
    info = {}
    try:
        # Get hostname
        info['hostname'] = socket.gethostname()
        
        # Get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(('8.8.8.8', 1))
            info['local_ip'] = s.getsockname()[0]
        except:
            info['local_ip'] = "127.0.0.1"
        finally:
            s.close()
        
        # Get public IP
        info['public_ip'] = get_public_ip()
        
        # Get network interfaces
        interfaces = []
        for interface_name, interface_addresses in psutil.net_if_addrs().items():
            for addr in interface_addresses:
                if addr.family == socket.AF_INET and not addr.address.startswith('127.'):
                    info['active_interface'] = interface_name
                    info['ip_address'] = addr.address
                    info['netmask'] = addr.netmask
                elif addr.family == psutil.AF_LINK:
                    interfaces.append(f"{interface_name}: {addr.address}")
        
        if interfaces:
            info['mac_addresses'] = interfaces
        
        # Network stats
        net_io = psutil.net_io_counters()
        info['bytes_sent'] = format_bytes(net_io.bytes_sent)
        info['bytes_recv'] = format_bytes(net_io.bytes_recv)
        info['packets_sent'] = net_io.packets_sent
        info['packets_recv'] = net_io.packets_recv
        
    except Exception as e:
        info['error'] = str(e)
    
    return info

def get_system_uptime() -> str:
    """Get system uptime"""
    try:
        boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
        current_time = datetime.datetime.now()
        uptime = current_time - boot_time
        
        days = uptime.days
        hours = uptime.seconds // 3600
        minutes = (uptime.seconds % 3600) // 60
        seconds = uptime.seconds % 60
        
        parts = []
        if days > 0:
            parts.append(f"{days}d")
        if hours > 0:
            parts.append(f"{hours}h")
        if minutes > 0:
            parts.append(f"{minutes}m")
        parts.append(f"{seconds}s")
        
        return " ".join(parts)
    except:
        return "Unknown"

def get_process_count() -> int:
    """Get number of running processes"""
    try:
        return len(psutil.pids())
    except:
        return 0

def get_users_info() -> List[str]:
    """Get logged in users"""
    users = []
    try:
        for user in psutil.users():
            users.append(f"{user.name} ({user.terminal})")
    except:
        users = ["Unknown"]
    return users

# ========================== REPORT GENERATION ==========================
def save_report():
    """Save report to file"""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"CSK_Device_Info_{timestamp}.txt"
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 70 + "\n")
            f.write("CSK DEVICE INFORMATION REPORT\n")
            f.write(f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"System: {platform.system()} {platform.release()}\n")
            f.write("=" * 70 + "\n\n")
            
            # Get all info
            os_info = get_os_info()
            device_info = get_device_info()
            cpu_info = get_cpu_info()
            memory_info = get_memory_info()
            storage = get_storage_info()
            battery = get_battery_info()
            network = get_network_info()
            
            # Write OS Info
            f.write("OPERATING SYSTEM\n")
            f.write("-" * 40 + "\n")
            for key, value in os_info.items():
                f.write(f"{key.replace('_', ' ').title()}: {value}\n")
            f.write("\n")
            
            # Write Device Info
            f.write("DEVICE INFORMATION\n")
            f.write("-" * 40 + "\n")
            for key, value in device_info.items():
                f.write(f"{key.replace('_', ' ').title()}: {value}\n")
            f.write("\n")
            
            # Write CPU Info
            f.write("CPU INFORMATION\n")
            f.write("-" * 40 + "\n")
            for key, value in cpu_info.items():
                if key != 'per_core_usage':
                    f.write(f"{key.replace('_', ' ').title()}: {value}\n")
            f.write("\n")
            
            # Write Memory Info
            f.write("MEMORY INFORMATION\n")
            f.write("-" * 40 + "\n")
            for key, value in memory_info.items():
                f.write(f"{key.replace('_', ' ').title()}: {value}\n")
            f.write("\n")
            
            # Write Storage Info
            f.write("STORAGE INFORMATION\n")
            f.write("-" * 40 + "\n")
            for i, part in enumerate(storage, 1):
                f.write(f"Partition {i}: {part['device']}\n")
                f.write(f"  Mount: {part['mountpoint']}\n")
                f.write(f"  Type: {part['fstype']}\n")
                f.write(f"  Total: {part['total']}\n")
                f.write(f"  Used: {part['used']} ({part['percentage']})\n")
                f.write(f"  Free: {part['free']}\n")
            f.write("\n")
            
            # Write Battery Info
            f.write("BATTERY INFORMATION\n")
            f.write("-" * 40 + "\n")
            for key, value in battery.items():
                f.write(f"{key.replace('_', ' ').title()}: {value}\n")
            f.write("\n")
            
            # Write Network Info
            f.write("NETWORK INFORMATION\n")
            f.write("-" * 40 + "\n")
            for key, value in network.items():
                if key != 'mac_addresses':
                    f.write(f"{key.replace('_', ' ').title()}: {value}\n")
            f.write("\n")
            
            # Write System Status
            f.write("SYSTEM STATUS\n")
            f.write("-" * 40 + "\n")
            f.write(f"Uptime: {get_system_uptime()}\n")
            f.write(f"Processes: {get_process_count()}\n")
            f.write(f"Users: {', '.join(get_users_info())}\n")
        
        print(f"\n  {Fore.GREEN}✓ Report saved to: {filename}{Style.RESET_ALL}")
        return filename
    except Exception as e:
        print(f"\n  {Fore.RED}✗ Error saving report: {e}{Style.RESET_ALL}")
        return None

# ========================== MAIN DISPLAY FUNCTION ==========================
def display_info():
    """Display all device information"""
    
    # Show loading message
    print(f"\n  {Fore.CYAN}Collecting system information...{Style.RESET_ALL}")
    
    # Get all information
    os_info = get_os_info()
    device_info = get_device_info()
    cpu_info = get_cpu_info()
    memory_info = get_memory_info()
    storage = get_storage_info()
    battery = get_battery_info()
    network = get_network_info()
    
    clear_screen()
    print(BANNER)

    # Operating System Info
    print_section("Operating System", Fore.CYAN)
    print_key_value("OS", f"{os_info.get('system', 'Unknown')} {os_info.get('release', '')}")
    if 'android_version' in os_info:
        print_key_value("Android", os_info['android_version'])
    print_key_value("Version", os_info.get('version', 'Unknown')[:50] + "..." if len(os_info.get('version', '')) > 50 else os_info.get('version', 'Unknown'))
    print_key_value("Architecture", os_info.get('architecture', 'Unknown'))
    print_key_value("Hostname", os_info.get('hostname', 'Unknown'))
    print_key_value("Python", os_info.get('python_version', 'Unknown'))

    # Device Info
    print_section("Device Information", Fore.MAGENTA)
    print_key_value("Manufacturer", device_info.get('manufacturer', 'Unknown'))
    print_key_value("Model", device_info.get('model', 'Unknown'))
    print_key_value("Serial", device_info.get('serial', 'Not available'))
    if 'brand' in device_info:
        print_key_value("Brand", device_info['brand'])
    if 'hardware' in device_info:
        print_key_value("Hardware", device_info['hardware'])

    # CPU Info
    print_section("CPU Information", Fore.YELLOW)
    if 'cpu_name' in cpu_info:
        print_key_value("CPU", cpu_info['cpu_name'])
    print_key_value("Physical Cores", cpu_info.get('physical_cores', 'Unknown'))
    print_key_value("Logical Cores", cpu_info.get('logical_cores', 'Unknown'))
    print_key_value("Usage", f"{cpu_info.get('cpu_usage', 'Unknown')}%")
    print_key_value("Frequency", cpu_info.get('cpu_frequency', 'Unknown'))
    if 'max_frequency' in cpu_info:
        print_key_value("Max Frequency", cpu_info['max_frequency'])
    
    # Per-core usage
    if 'per_core_usage' in cpu_info:
        core_usage = [f"{x:.1f}%" for x in cpu_info['per_core_usage']]
        print_key_value("Per Core", " | ".join(core_usage))

    # Memory Info
    print_section("Memory Information", Fore.BLUE)
    print_key_value("Total RAM", memory_info.get('total', 'Unknown'))
    print_key_value("Used RAM", memory_info.get('used', 'Unknown'))
    print_key_value("Available", memory_info.get('available', 'Unknown'))
    print_key_value("RAM Usage", memory_info.get('percentage', 'Unknown'))
    
    # Progress bar for memory usage
    try:
        percent = float(memory_info.get('percentage', '0%').strip('%'))
        bar_length = 20
        filled = int(bar_length * percent // 100)
        bar = '█' * filled + '░' * (bar_length - filled)
        print(f"  {Fore.YELLOW}▶{Style.RESET_ALL} {Fore.YELLOW}Memory Bar:{Style.RESET_ALL} {Fore.CYAN}[{bar}]{Style.RESET_ALL} {percent:.1f}%")
    except:
        pass
    
    print_key_value("Swap Total", memory_info.get('swap_total', 'Unknown'))
    print_key_value("Swap Used", memory_info.get('swap_used', 'Unknown'))
    print_key_value("Swap Usage", memory_info.get('swap_percentage', 'Unknown'))

    # Storage Info
    print_section("Storage Information", Fore.GREEN)
    if storage:
        for i, part in enumerate(storage, 1):
            print_subheader(f"Partition {i}: {part['device']}")
            print_subitem("Mount", part['mountpoint'])
            print_subitem("Type", part['fstype'])
            print_subitem("Total", part['total'])
            print_subitem("Used", f"{part['used']} ({part['percentage']})")
            print_subitem("Free", part['free'])
            
            # Progress bar for storage
            try:
                percent = float(part['percentage'].strip('%'))
                bar_length = 15
                filled = int(bar_length * percent // 100)
                bar = '█' * filled + '░' * (bar_length - filled)
                print(f"  {Fore.CYAN}│{Style.RESET_ALL}  {Fore.YELLOW}Usage:{Style.RESET_ALL} {Fore.CYAN}[{bar}]{Style.RESET_ALL} {percent:.1f}%")
            except:
                pass
            
            if i < len(storage):
                print()
    else:
        print_key_value("Storage", "No storage information available")

    # Battery Info
    print_section("Battery Information", Fore.RED)
    if 'error' in battery:
        print_key_value("Status", battery['error'], value_color=Fore.RED)
    else:
        print_key_value("Percentage", battery.get('percentage', 'Unknown'))
        print_key_value("Charging", battery.get('plugged', 'Unknown'))
        if 'status' in battery:
            print_key_value("Status", battery['status'])
        if 'health' in battery:
            print_key_value("Health", battery['health'])
        if 'temperature' in battery:
            print_key_value("Temperature", battery['temperature'])
        if 'time_left' in battery:
            print_key_value("Time Left", battery['time_left'])
        
        # Battery progress bar
        try:
            percent = float(battery.get('percentage', '0%').strip('%'))
            bar_length = 20
            filled = int(bar_length * percent // 100)
            bar = '█' * filled + '░' * (bar_length - filled)
            color = Fore.GREEN if percent > 20 else Fore.RED
            print(f"  {Fore.YELLOW}▶{Style.RESET_ALL} {Fore.YELLOW}Battery Bar:{Style.RESET_ALL} {color}[{bar}]{Style.RESET_ALL} {percent:.1f}%")
        except:
            pass

    # Network Info
    print_section("Network Information", Fore.CYAN)
    print_key_value("Hostname", network.get('hostname', 'Unknown'))
    print_key_value("Local IP", network.get('local_ip', 'Unknown'))
    print_key_value("Public IP", network.get('public_ip', 'Unknown'))
    if 'active_interface' in network:
        print_key_value("Active Interface", network['active_interface'])
    if 'mac_addresses' in network:
        for mac in network['mac_addresses'][:2]:  # Show first 2 MACs
            print_key_value("MAC", mac)
    print_key_value("Data Sent", network.get('bytes_sent', 'Unknown'))
    print_key_value("Data Received", network.get('bytes_recv', 'Unknown'))

    # System Status
    print_section("System Status", Fore.YELLOW)
    print_key_value("Uptime", get_system_uptime())
    print_key_value("Processes", f"{get_process_count():,}")
    users = get_users_info()
    print_key_value("Logged Users", ", ".join(users[:2]) + ("..." if len(users) > 2 else ""))
    print_key_value("Date/Time", datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# ========================== MAIN FUNCTION ==========================
def main():
    """Main function"""
    try:
        while True:
            display_info()
            
            # Footer with options
            print(f"\n{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            print(f"  {Fore.GREEN}[S]{Style.RESETALL} Save Report    {Fore.BLUE}[R]{Style.RESET_ALL} Refresh    {Fore.RED}[Q]{Style.RESET_ALL} Quit")
            print(f"{Fore.CYAN}{'═' * 60}{Style.RESET_ALL}")
            
            choice = input(f"\n{Fore.CYAN}Enter choice: {Style.RESET_ALL}").strip().upper()
            
            if choice == 'S':
                filename = save_report()
                if filename:
                    print(f"\n  {Fore.GREEN}Press Enter to continue...{Style.RESET_ALL}")
                    input()
            elif choice == 'R':
                continue
            elif choice == 'Q':
                print(f"\n{Fore.GREEN}Thank you for using CSK DEVICE INFO!{Style.RESET_ALL}")
                print(f"{Fore.CYAN}Exiting...{Style.RESET_ALL}")
                break
            else:
                print(f"\n  {Fore.RED}Invalid choice! Press Enter to continue...{Style.RESET_ALL}")
                input()
                
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Exiting CSK DEVICE INFO...{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}An error occurred: {e}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}Please report this issue{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    main()
