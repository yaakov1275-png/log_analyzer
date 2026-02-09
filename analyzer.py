from reader import *
def sensitive_port_list():
    full_log = log_list("network_traffic.log")
    return [ip for ip in full_log if ip[3] == "3389" or ip[3] == "23" or ip[3] == "22"]

def filter_by_size():
    full_log = log_list("network_traffic.log")
    return [ip for ip in full_log if int(ip[5]) >= 5000]

def traffic_labeling():
    full_log = log_list("network_traffic.log")
    return [ip + ["LARGE"] if int(ip[5]) >= 5000 else ip + ["NORMAL"] for ip in full_log]

