# Hardware and Linux Environment

## Overview

The homelab uses two Linux laptops with different roles.

The primary machine handles AI inference and self-hosted services, while the secondary machine is intended for portable remote access.

## Primary Machine: Acer Nitro V15

- CPU: Intel Core i7-13620H
- GPU: NVIDIA RTX 5060 Laptop GPU
- VRAM: 8GB
- RAM: 16GB DDR4
- Storage: 512GB SSD
- Operating System: Omarchy Linux

## Secondary Machine: Lenovo IdeaPad 100S

- Operating System: antiX Linux
- Role: Lightweight remote client
- Connectivity: Tailscale and SSH

## Why Two Machines?

The Acer provides the computing resources required for local AI inference and additional services.

The Lenovo provides a lightweight and portable way to access those resources remotely.

This avoids requiring the less powerful machine to run the AI models itself.

## Operating Systems

Omarchy Linux is used on the primary machine.

antiX Linux was selected for the Lenovo because of its lightweight resource requirements and suitability for older hardware.

## Future Development

- Dedicated NAS.
- Expanded storage capacity.
- Additional self-hosted services.
- Improved remote access.
