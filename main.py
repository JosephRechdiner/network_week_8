from core.utils import get_user_input, convert_any_to_int_list, get_ip_class, get_network_address, get_broadcast_address, get_number_of_hosts, get_CIDR, save


def main():
    ip_address, subnet_mask = get_user_input()

    ip_int_list = convert_any_to_int_list(ip_address)
    subnet_mask_int_list = convert_any_to_int_list(subnet_mask)
    
    class_type = get_ip_class(ip_int_list, subnet_mask_int_list)
    network_address = get_network_address(ip_int_list, subnet_mask_int_list)
    broadcast_address = get_broadcast_address(ip_int_list, subnet_mask_int_list)
    number_of_hosts = get_number_of_hosts(subnet_mask_int_list)
    cidr_mask = get_CIDR(subnet_mask_int_list)

    save(ip_address, subnet_mask, class_type, network_address, broadcast_address, number_of_hosts, cidr_mask)
    


if __name__ == "__main__":
    main()