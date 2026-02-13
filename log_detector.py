import re
from collections import defaultdict
from config import FAILD_LOGIN_THRESHOLD


def detect_suspicious_activity(file_path):
    ip_counter = defaultdict(int)
    suspicious_ips = set()
    
    with open(file_path, "r") as file:
        lines = file.readlines()
        
    for line in lines:
        match = re.search(r"Failed login from (\d+\.\d+\.\d+\.\d+)", line)
        if match:
            ip = match.group(1)
            ip_counter[ip] += 1 
            
            
    for ip, count in ip_counter.items():
        if count >= FAILD_LOGIN_THRESHOLD:
            suspicious_ips.append((ip, count))
            
    return suspicious_ips