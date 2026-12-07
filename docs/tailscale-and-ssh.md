# Tailscale and SSH Remote Access

## Overview

Tailscale and SSH provide private connectivity and remote terminal access between the two laptops.

The intention is to access the Acer's resources from the Lenovo without exposing SSH directly to the public internet.

## Tailscale

Tailscale was installed on both machines.

It establishes private connectivity between devices through a shared network.

Useful commands:

    tailscale status

    tailscale ip -4

## SSH

SSH was configured to allow remote terminal access.

Key-based authentication was implemented, with password authentication disabled.

Connection example:

    ssh username@TAILSCALE_IP

## File Transfers

SCP allows files to be transferred securely.

Download a file:

    scp username@TAILSCALE_IP:/path/to/file ~/Downloads/

Upload a file:

    scp ~/Documents/file.pdf username@TAILSCALE_IP:/path/

SSHFS can also mount a remote directory locally, allowing files to be browsed over the connection.

## Operating Scenarios

1. Use the Acer directly.
2. Leave the Acer at home and access it remotely
   from the Lenovo.

The Acer must remain powered on and reachable for remote access to work.

## Security

- Private connectivity through Tailscale.
- SSH key-based authentication.
- Password authentication disabled.
- No public SSH port forwarding required.
