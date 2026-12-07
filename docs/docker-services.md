# Docker and Self-Hosted Services

## Overview

Docker is used to deploy additional applications independently of the host operating system.

The objective is to expand the system beyond local AI into a general-purpose homelab.

## Jellyfin

Purpose: Self-hosted media streaming.

Deployment:

    docker volume create jellyfin-config
    docker volume create jellyfin-cache

    docker run -d \
      --name jellyfin \
      -p 8096:8096 \
      -v jellyfin-config:/config \
      -v jellyfin-cache:/cache \
      --restart unless-stopped \
      jellyfin/jellyfin:latest

Web interface:

    http://localhost:8096

## Nextcloud

Purpose: Private cloud storage and file management.

Deployment:

    docker volume create nextcloud-data

    docker run -d \
      --name nextcloud \
      -p 8082:80 \
      -v nextcloud-data:/var/www/html \
      --restart unless-stopped \
      nextcloud:apache

Web interface:

    http://localhost:8082

This is an initial demonstration deployment using Nextcloud's default SQLite configuration.

## Pi-hole

Purpose: DNS-based advertisement and tracker blocking.

Docker image:

    docker pull pihole/pihole:latest

The image has been downloaded, but the container and network-wide DNS configuration are not yet implemented.

## Docker Management

List containers:

    docker ps -a

List downloaded images:

    docker images

View container logs:

    docker logs CONTAINER_NAME

Stop a container:

    docker stop CONTAINER_NAME

Start a container:

    docker start CONTAINER_NAME

## Future Development

- Complete Pi-hole deployment.
- Configure network-wide DNS filtering.
- Configure Nextcloud for longer-term use.
- Add media libraries to Jellyfin.
- Expand storage through a dedicated NAS.
- Introduce additional self-hosted services.
