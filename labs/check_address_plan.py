from dataclasses import dataclass, replace
from ipaddress import IPv4Address, IPv4Network
from itertools import combinations
import unittest


@dataclass(frozen=True)
class Segment:
    name: str
    network: IPv4Network
    interface: IPv4Address
    required_other_hosts: int

    @property
    def usable_hosts(self) -> int:
        # Broadcast segments in this lab use prefixes shorter than /31.
        return self.network.num_addresses - 2


PLAN = (
    Segment("client-vlan", IPv4Network("192.0.2.0/26"), IPv4Address("192.0.2.1"), 50),
    Segment("service-vlan", IPv4Network("192.0.2.64/27"), IPv4Address("192.0.2.65"), 20),
    Segment("router-link", IPv4Network("198.51.100.0/30"), IPv4Address("198.51.100.1"), 1),
)


def check_plan(segments: tuple[Segment, ...]) -> list[str]:
    errors = []
    for segment in segments:
        network = segment.network
        if network.prefixlen > 30 or not (
            network.network_address < segment.interface < network.broadcast_address
        ):
            errors.append(f"{segment.name}: interface is not a usable address")
        if segment.required_other_hosts < 0 or (
            segment.required_other_hosts + 1 > segment.usable_hosts
        ):
            errors.append(f"{segment.name}: invalid host requirement or insufficient capacity")

    for left, right in combinations(segments, 2):
        if left.network.overlaps(right.network):
            errors.append(f"{left.name} and {right.name}: overlapping networks")

    return errors


class AddressPlanTests(unittest.TestCase):
    def test_example_plan_passes(self) -> None:
        self.assertEqual(check_plan(PLAN), [])

    def test_overlapping_networks_are_rejected(self) -> None:
        overlap = Segment(
            "extra-vlan", IPv4Network("192.0.2.32/27"), IPv4Address("192.0.2.33"), 10
        )
        self.assertIn("client-vlan and extra-vlan: overlapping networks", check_plan(PLAN + (overlap,)))

    def test_interface_cannot_be_a_network_broadcast_or_outside_address(self) -> None:
        for address in ("192.0.2.0", "192.0.2.63", "192.0.2.65"):
            with self.subTest(address=address):
                segment = replace(PLAN[0], interface=IPv4Address(address))
                self.assertIn("client-vlan: interface is not a usable address", check_plan((segment,)))

    def test_host_capacity_reserves_an_interface_address(self) -> None:
        segment = replace(PLAN[2], required_other_hosts=2)
        self.assertIn(
            "router-link: invalid host requirement or insufficient capacity",
            check_plan((segment,)),
        )


if __name__ == "__main__":
    for item in PLAN:
        print(
            f"{item.name:14} {str(item.network):17} interface={item.interface} "
            f"other_hosts={item.required_other_hosts}/{item.usable_hosts - 1}",
            flush=True,
        )
    unittest.main(verbosity=2)
