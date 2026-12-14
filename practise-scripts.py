#Def function
#1.Example:
def check_disk(server_name, disk_usage):
    if disk_usage > 90:
        print(f"Warning: {server_name} has high disk usage.")
    else:
        print(f"Info: {server_name} has normal disk usage.")
    if disk_usage > 80:
        print(f"Warning: {server_name} has moderate disk usage.")
    else:
        print(f"Info: {server_name} has normal disk usage.")

check_disk('webserver1', 95)
check_disk('appserver1', 85)