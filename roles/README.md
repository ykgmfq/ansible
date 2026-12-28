# Roles

Each role's README holds its purpose and rationale; `roles/CLAUDE.md` holds the conventions.

- **hostname**: hostname on every headless host.
- **zfspool**: ZFS pool management, snapshots and replication.
- **container**: container helper units and firewall.
- **home**: Home Assistant integration prerequisites.
- **systempub**: publishes ZFS and systemd state to the MQTT broker.
- **ssh_keys**: extra root SSH keys on every host, from the personal repo.
- **dyndns**: IPv6 reachability for the host.
- **router_login**, **router_wan**, **router_firewall**, **router_lan**, **router_led**, **router_ddns**: OpenWRT router base configuration.
- **router_upgrade**: unattended OpenWRT firmware and package upgrades.
- **wwan**: mobile-broadband uplink through a USB modem.
- **wifi_ap**: Wi-Fi access point on the router LAN.
- **wireguard**: road-warrior endpoint on the router.
- **wireguard_client**: tunnel client on the backup host.
- **wireguard_site**: router tunnel to a remote WireGuard endpoint, such as a FRITZ!Box.
- **homeserver_passthrough**: inbound web and SSH to the homeserver through the router.
- **https_dns_proxy**: encrypted DNS for the router.
