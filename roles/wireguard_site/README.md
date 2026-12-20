# wireguard_site

Connects the router to a remote WireGuard endpoint, such as a FRITZ!Box, so the LAN can reach the network behind it.

## Rationale

**Dials out, only for the remote subnets.**
The router is a client and routes just the remote subnets into the tunnel, so its default route and everything else stay as they are, even when the endpoint's own client profile claims all traffic.

**One-way.**
The LAN reaches the remote site, masqueraded as the router's tunnel address, which the endpoint already accepts as a peer.
Nothing from the remote site is forwarded in, and the road-warrior tunnel is not bridged to it.

**Own interface.**
Separate from the road-warrior endpoint, so the two keys, zones and peer lists never mix.

**Keys supplied, not generated**, since the endpoint issues the key pair and the preshared key.

**Subnets must differ.**
The role refuses to run if a remote subnet overlaps the LAN, since the route would shadow it.
