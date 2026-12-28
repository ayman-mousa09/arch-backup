import os
import platform
import shutil
import socket
import sys
import time

try:
    import psutil  # type: ignore
except ImportError:
    psutil = None


# ANSI color codes
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BOLD = "\033[1m"
RESET = "\033[0m"

LOGO = [
    f"{CYAN}      .---.        {RESET}",
    f"{CYAN}     /     \\       {RESET}",
    f"{CYAN}     \\.---./       {RESET}",
    f"{CYAN}     /     \\       {RESET}",
    f"{CYAN}   .'  .-.  '.     {RESET}",
    f"{CYAN}  /   /   \\   \\    {RESET}",
    f"{CYAN} |   |  {BOLD}{YELLOW}o{RESET}{CYAN}  |   |   {RESET}",
    f"{CYAN}  \\   \\___/   /    {RESET}",
    f"{CYAN}   '.       .'     {RESET}",
    f"{CYAN}     '-----'       {RESET}",
]


def format_bytes(num_bytes: int) -> str:
    value = float(num_bytes)
    for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
        if value < 1024.0:
            return f"{value:.1f} {unit}"
        value /= 1024.0
    return f"{value:.1f} PiB"


def get_uptime() -> str:
    if psutil is not None:
        seconds = max(0, int(time.time() - psutil.boot_time()))
    else:
        seconds = max(0, int(time.monotonic()))

    days, rem = divmod(seconds, 86400)
    hours, rem = divmod(rem, 3600)
    minutes, secs = divmod(rem, 60)

    parts = []
    if days:
        parts.append(f"{days}d")
    if hours:
        parts.append(f"{hours}h")
    if minutes:
        parts.append(f"{minutes}m")
    parts.append(f"{secs}s")
    return " ".join(parts)


def get_memory_info() -> str:
    if psutil is not None:
        mem = psutil.virtual_memory()
        return f"{format_bytes(mem.used)} / {format_bytes(mem.total)} ({mem.percent:.1f}%)"

    # Fallback using standard library where supported
    if hasattr(os, "sysconf") and "SC_PAGE_SIZE" in os.sysconf_names and "SC_PHYS_PAGES" in os.sysconf_names:
        total = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
        return f"{format_bytes(total)} total (install psutil for live usage)"

    return "Unavailable (install psutil)"


def get_disk_info() -> str:
    root_path = "C:\\" if os.name == "nt" else "/"
    usage = shutil.disk_usage(root_path)
    used_pct = (usage.used / usage.total * 100) if usage.total else 0.0
    return f"{format_bytes(usage.used)} / {format_bytes(usage.total)} ({used_pct:.1f}%)"

def main() -> None:
    # Enable ANSI colors on older Windows consoles if needed
    if os.name == "nt":
        os.system("")

    user = os.environ.get("USERNAME") or os.environ.get("USER") or "user"
    host = socket.gethostname()
    os_name = f"{platform.system()} {platform.release()}"
    arch = platform.machine() or "unknown"
    cpu = platform.processor() or "Unknown CPU"
    cores = os.cpu_count() or 1
    shell = os.environ.get("SHELL") or os.environ.get("COMSPEC") or "unknown"
    python_ver = platform.python_version()
    local_ip = get_local_ip()

    info_lines = [
        f"{BOLD}{BLUE}{user}@{host}{RESET}",
        f"{BLUE}{'-' * (len(user) + len(host) + 1)}{RESET}",
        f"{BOLD}{CYAN}OS:{RESET}       {os_name} ({arch})",
        f"{BOLD}{CYAN}Kernel:{RESET}   {platform.version()}",
        f"{BOLD}{CYAN}Uptime:{RESET}   {get_uptime()}",
        f"{BOLD}{CYAN}Shell:{RESET}    {os.path.basename(shell)}",
        f"{BOLD}{CYAN}CPU:{RESET}      {cpu} ({cores} threads)",
        f"{BOLD}{CYAN}Memory:{RESET}   {get_memory_info()}",
        f"{BOLD}{CYAN}Disk (/):{RESET} {get_disk_info()}",
        f"{BOLD}{CYAN}Local IP:{RESET} {local_ip}",
        f"{BOLD}{CYAN}Python:{RESET}   {python_ver} ({sys.executable})",
        f"{GREEN}███{BLUE}███{YELLOW}███{CYAN}███{RESET}",
    ]

    total_rows = max(len(LOGO), len(info_lines))
    logo_width = 19

    print()
    for i in range(total_rows):
        left = LOGO[i] if i < len(LOGO) else " " * logo_width
        right = info_lines[i] if i < len(info_lines) else ""
        print(f"{left}  {right}")
    print()


if __name__ == "__main__":
    main()

def get_cpu_model() -> str:
    cpu = platform.processor()
    if cpu:
        return cpu

    if os.path.exists("/proc/cpuinfo"):
        try:
            with open("/proc/cpuinfo", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    if line.startswith("model name"):
                        return line.split(":", 1)[1].strip()
        except OSError:
            pass

    return "Unknown CPU"