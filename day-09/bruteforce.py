
# Day 9: SSH Authentication Log Analysis
# Detect possible brute-force login attempts

import re
from collections import Counter
from pathlib import Path

# Configuration
LOG_FILE = Path("data/auth.log")
LIMIT = 3

def analyze_logs():

    if not LOG_FILE.exists():
        print(f"[ERROR] Log file not found: {LOG_FILE}")
        print("Please create data/auth.log before running this script.")
        return

    log = LOG_FILE.read_text(encoding="utf-8")

    failed_logins = Counter(
        re.findall(
            r"Failed password for (?:invalid user )?\S+ from (\S+)",
            log
        )
    )

    successful_logins = Counter(
        re.findall(
            r"Accepted password for \S+ from (\S+)",
            log
        )
    )

    print("=" * 55)
    print("       SSH AUTHENTICATION LOG ANALYSIS")
    print("=" * 55)

    print(f"Total log lines       : {len(log.splitlines())}")
    print(f"Failed login attempts : {sum(failed_logins.values())}")
    print(f"Successful logins     : {sum(successful_logins.values())}")

    print("\nIP ADDRESS       FAILED   SUCCESSFUL   STATUS")
    print("-" * 55)

    all_ips = sorted(set(failed_logins) | set(successful_logins))

    for ip in all_ips:
        failed = failed_logins[ip]
        successful = successful_logins[ip]

        if failed >= LIMIT and failed > successful:
            status = "POSSIBLE BRUTE FORCE"
        else:
            status = "NORMAL"

        print(f"{ip:16} {failed:6} {successful:11}   {status}")

    print("-" * 55)
    print("Analysis completed.")


if __name__ == "__main__":
    analyze_logs()
