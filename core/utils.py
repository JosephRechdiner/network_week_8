from enum import Enum
from core.output_string import format_input_ip, format_subnet_mask, format_classful_status, format_network_address, format_broadcast_address, format_num_hosts, format_cidr_mask
import re

# ======================================================================================

# utils:

def dec_to_bin(num: int) -> str:
    result = ""
    while num > 0:
        result = str(num % 2) + result
        num //= 2
    return result

def address_to_bin(address: list[int]) -> list[str]:
    return [dec_to_bin(octate) for octate in address]

def represent_address_in_one_str(address: list[int]) -> str:
    result = ""
    for octate in address:
        result += dec_to_bin(octate)
    return result

def get_path_format(ip_address: str):
    return f"subnet_info_{ip_address}_213507742.txt"


# ======================================================================================

# input/output function

def get_user_input():
    ip_address = input("Enter IP address: ")
    while not validate_any_address(ip_address):
        print("Invalid ip address! Please enter a valid one\n")
        ip_address = input("Enter IP address: ")
    
    subnet_mask = input("Enter Subnet mask: ")
    while not validate_mask_address(subnet_mask):
        print("Invalid Subnet mask! Please enter a valid one\n")
        subnet_mask = input("Enter Subnet mask: ")

    return ip_address, subnet_mask

# ======================================================================================

# validate functions:

# convert any address to int list for easy work
def convert_any_to_int_list(address: str) -> list[int] | None:
    address_list = address.split(".")
    try:
        # validates there is no chars in any octate (try-exept for this problem)
        int_ip_list = [int(octate) for octate in address_list]
        return int_ip_list
    except:
        return False


# validate any address by range and length (ip or mask -> same conditions)
def validate_any_address(address: str) -> bool:
    int_list = convert_any_to_int_list(address)
    if not int_list:
        return False
    
    # validate the range of each octate
    octate_in_range = [0 <= octate <= 255 for octate in int_list]
    return False not in octate_in_range and len(int_list) == 4


# validate mask address consecutive 1 bits
def validate_mask_address(address: str) -> bool:
    # validate any address format
    valid_address = validate_any_address(address)
    if not valid_address:
        return False
    
    # validate mask format
    mask_int_list = convert_any_to_int_list(address)
    subnet_str = represent_address_in_one_str(mask_int_list)
    pattern = '^1*0*$'
    return re.match(pattern, subnet_str) is not None


# ======================================================================================

# analyzing functions:

def get_network_address(ip_address: list[int], subnet_mask: list[int]) -> str:
    # simple AND operator between ip and mask -> network address
    network_address = [ip_address[i] & subnet_mask[i] for i in range(4)]

    # convert to readable string
    return ".".join([str(octate) for octate in network_address])


def get_broadcast_address(ip_address: list[int], subnet_mask: list[int]) -> str:
    # simple OR operator between ip and mask (255 - ocatate = not octate) -> broadcast address
    broadcast_address = [ip_address[i] | (255 - subnet_mask[i]) for i in range(4)]

    # convert to readable string
    return ".".join([str(octate) for octate in broadcast_address])


def get_CIDR(subnet_mask: list[int]) -> int:
    # converting the mask to one long string to get amount of bits
    subnet_str = represent_address_in_one_str(subnet_mask)

    # counting bits
    return subnet_str.count("1")


def get_number_of_hosts(subnet_mask: list[int]) -> int:
    # getting cidr
    cidr = get_CIDR(subnet_mask)

    # claculating by simple math
    return (2 ** (32 - cidr)) - 2

# ======================================================================================

# calss calculation:

def get_ip_class(ip_address: list[int], subnet_mask: list[int]) -> str:
    # getting cidr for class calculation
    cidr = get_CIDR(subnet_mask)

    # checking matches
    if cidr == 8 and 1 <= ip_address[0] <= 126:
        return "Class A"
    if cidr == 16 and 128 <= ip_address[0] <= 191:
        return "Class B"
    if cidr == 24 and 192 <= ip_address[0] <= 223:
        return "Class C"
    return "Classless"


# ======================================================================================

# save to files:

def save(ip_str, mask_str, class_type, network_address, broadcast_address, num_hosts, cidr):
    # getting path py ip address + id number
    path = get_path_format(ip_str)
    
    with open(path, "w") as file:
        file.write(format_input_ip(ip_str))
        file.write(format_subnet_mask(mask_str))
        file.write(format_classful_status(class_type))
        file.write(format_network_address(network_address))
        file.write(format_broadcast_address(broadcast_address))
        file.write(format_num_hosts(num_hosts))
        file.write(format_cidr_mask(cidr))