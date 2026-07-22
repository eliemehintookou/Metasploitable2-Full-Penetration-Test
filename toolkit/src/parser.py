import xml.etree.ElementTree as ET


def parse_nmap(xml_file):
    """
    Parse an Nmap XML file and return a list of hosts with open ports.
    """

    tree = ET.parse(xml_file)
    root = tree.getroot()

    hosts = []

    for host in root.findall("host"):

        address = host.find("address")

        if address is None:
            continue

        host_info = {
            "ip": address.attrib["addr"],
            "ports": []
        }

        ports = host.find("ports")

        if ports is not None:

            for port in ports.findall("port"):

                state = port.find("state")

                if state is None:
                    continue

                if state.attrib["state"] != "open":
                    continue

                service = port.find("service")

                port_info = {
                    "port": port.attrib["portid"],
                    "protocol": port.attrib["protocol"],
                    "service": "",
                    "product": "",
                    "version": ""
                }

                if service is not None:

                    port_info["service"] = service.attrib.get("name", "")
                    port_info["product"] = service.attrib.get("product", "")
                    port_info["version"] = service.attrib.get("version", "")

                host_info["ports"].append(port_info)

        hosts.append(host_info)

    return hosts
