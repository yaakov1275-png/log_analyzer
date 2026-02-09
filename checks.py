from reader import *
def return_external_ip():
    full_log = log_list("network_traffic.log")
    return [ip  for ip in full_log if not (ip[1].startswith("192.168") or ip[1].startswith("10."))]
print(return_external_ip())