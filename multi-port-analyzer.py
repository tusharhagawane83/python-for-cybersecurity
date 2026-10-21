
def is_valid_port(port):
    return 1 <= port <= 65535


def get_services(port):
    services = {
        21: "FTP",
        22: "SSH",
        53: "DNS",
        80: "HTTP",
        443: "HTTPS",
    }
    return services.get(port, "UNKNOWN")


def main():
    raw_ports = input("Enter ports separated by commas: ")
    ports = raw_ports.split(",")

    for item in ports:
        cleaned_item = item.strip()

        if not cleaned_item:
            print("Invalid input: empty item")
            continue

        try:
            current_port = int(cleaned_item)
        except ValueError:
            print("Invalid input:", cleaned_item)
            continue

        if is_valid_port(current_port):
            print("Port:", current_port, "→", get_services(current_port))
        else:
            print("Port:", current_port, "→ INVALID PORT")


if __name__ == "__main__":
    main()

