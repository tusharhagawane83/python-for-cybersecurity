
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


def test_valid_port_boundaries():
    assert is_valid_port(1) is True
    assert is_valid_port(65535) is True


def test_invalid_ports():
    assert is_valid_port(0) is False
    assert is_valid_port(-1) is False
    assert is_valid_port(65536) is False


def test_known_services():
    assert get_services(22) == "SSH"
    assert get_services(443) == "HTTPS"
    assert get_services(53) == "DNS"


def test_unknown_service():
    assert get_services(12345) == "UNKNOWN"


test_valid_port_boundaries()
test_invalid_ports()
test_known_services()
test_unknown_service()

print("All 4 test groups passed!")
