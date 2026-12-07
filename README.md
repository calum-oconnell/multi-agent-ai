**Personal Homelab & Local Multi-Agent AI System**

A personal homelab project exploring local AI deployment, remote computing, private file sharing and self-hosted services.

The project uses two Linux laptops with different roles: a powerful Acer Nitro V15 running local AI models and self-hosted services, and a lightweight Lenovo laptop acting as a portable remote client.

The goal is to create a flexible computing environment where the resources of a more powerful machine can be securely accessed from another device, without relying on paid cloud AI services.

---


**1. Project Overview**

The project originally started with an old Lenovo laptop that was no longer particularly useful.

Windows 10 was sluggish on its limited hardware, so I decided to install antiX Linux, a lightweight Linux distribution. This significantly improved its usability and gave the laptop a new purpose.

Rather than using it as a standalone machine, I decided to turn it into a portable client for my more powerful Acer Nitro V15.

The Acer would handle demanding workloads, including local AI inference and self-hosted applications, while the Lenovo would provide remote access.

This eventually developed into a broader homelab project.

Main Objectives

* Host and run AI models locally using Ollama.
* Develop a multi-agent AI application using Python.
* Access the main machine remotely through Tailscale and SSH.
* Transfer and access files between devices.
* Deploy additional self-hosted applications using Docker.
* Explore private cloud storage, media streaming and network services.
* Build towards a dedicated NAS and expanded storage environment.

---

**2. Hardware and Operating Systems**

**Primary Machine — Acer Nitro V15**

**CPU** - Intel Core i7-13620H
**GPU** - NVIDIA RTX 5060 Laptop GPU
**VRAM** - 8GB
**RAM** - 16GB DDR4
**Storage** - 512GB SSD
**OS** - Omarchy Linux

**AI** - Ollama
**Container** - Docker

The Acer acts as the main server, hosting the AI models and additional applications.

**Secondary Machine — Lenovo IdeaPad 100S**

**CPU** - Intel Atom Z3735F
**RAM** - 2GB DDR3
**OS** - antiX Linux

**Primary Role** - Remote client
**Connectivity**	- Tailscale & SSH

The Lenovo is intended to provide portable access to the Acer’s resources without needing to run demanding AI models locally.

---

3. **Network Architecture and Remote Access**

One of the main objectives was to make the Acer accessible remotely, rather than restricting its functionality to when I was physically using it.

**Tailscale**

Tailscale was installed on both laptops to establish private connectivity between them.

It creates a private network between devices, allowing them to communicate without requiring traditional public port forwarding.

**SSH**

SSH was configured to allow remote terminal access to the Acer.

Key-based authentication was implemented, with password authentication disabled.

This allows the Lenovo to connect to the Acer and execute commands remotely.

**File Transfer**

SSH also provides the foundation for transferring and accessing files between machines.

**Tools include:**

* **SCP**: Securely copies files and directories between devices.
* **SSHFS**: Mounts a remote directory locally, allowing files to be browsed over the connection.

**Two Operating Scenarios**

The system is designed around **two scenarios**:

1. **Primary machine available**: Use the Acer directly, accessing its local AI models and self-hosted services.
2. **Primary machine at home**: Use the Lenovo remotely to access the Acer’s computing resources and services.

The intention is to keep the demanding workloads on the Acer while allowing the Lenovo to act primarily as a lightweight interface.

---

4. Local AI Deployment

Ollama was installed on the Acer to host and run local language models.

Three models were selected, each assigned a different role within the multi-agent application.

**DeepSeek R1 - 7b** - Planning and reasoning
**Qwen2.5-Coder - 7b**- Code generation and corrections
**Qwen3 - 8b -** Code review and quality assurance

All three models run locally through Ollama.

Once the models and dependencies have been downloaded, inference can operate without an internet connection.

This provides an opportunity to experiment with AI development without relying on external APIs or subscription-based services.

---

5. **Multi-Agent AI Development Application**

A Python application was developed to coordinate the three models into a sequential development workflow.

Instead of relying on one model to complete an entire programming task, each model has a defined responsibility.

**Workflow**

1. The user submits a programming task.
2. DeepSeek R1 breaks down the task and creates a plan.
3. Qwen2.5-Coder generates the initial implementation.
4. Qwen3 reviews the generated code.
5. If problems are identified, feedback is returned to the coder.
6. The coder attempts to correct the implementation.
7. The final output is presented to the user.

**Configurable Complexity**

The application includes four complexity settings:


**Low** - Direct code generation without planning or review
**Medium**	- Planning and up to one review attempt
**High** - Planning and up to three review attempts
**Maximum** - Planning and up to five review attempts

This allows simpler tasks to avoid unnecessary processing while more demanding tasks receive additional planning and review.

**Persistent Project Memory**

A shared memory.txt file provides persistent project context.

The file is read by the Python application and included in the prompts sent to the agents.

It contains information about:

- Project objectives.
- Agent responsibilities.
- Coding preferences.
- Supported programming languages.
- Workflow instructions.
- Safety restrictions.

This provides continuity between sessions without requiring changes to the underlying model weights.

**Language Support**

The application is designed to be language-agnostic at the prompt level.

It is not restricted to Python and can be instructed to generate code in different languages and technologies.

Python and JavaScript generation have been tested.

**Potential applications include:**

- Python
- HTML and CSS
- JavaScript
- Rust
- C and C++
- C#
- GDScript / Godot
- PowerShell
- Bash
- SQL

Language-specific testing and validation are future development goals.

---

6. Self-Hosted Services and Docker

The project is expanding beyond AI into a broader homelab environment.

**Docker** is being used to deploy applications independently, keeping their dependencies and configurations separate from the host operating system.

**Jellyfin**

A self-hosted media server for organising and streaming personal media.

- Docker deployment.
- Web interface accessible on port 8096.
- Configuration and cache stored in Docker volumes.

**Nextcloud**

A private cloud platform for file storage and management.

- Docker deployment.
- Web interface accessible on port 8082.
- Persistent application data stored in   a Docker volume.

**Pi-hole**

A DNS-based network filtering application designed to block advertisements and trackers.

- Docker image downloaded.
- Container deployment and DNS configuration remain to be completed.

These services demonstrate how the same machine can host multiple independent applications alongside its local AI environment.

---

7. Installation and Setup

Requirements

* Linux machine.
* Python 3.
* Ollama.
* Docker (for self-hosted services).
* Sufficient storage and RAM for the selected models.

**Clone the Repository**

git clone YOUR_REPOSITORY_URL
cd multi-agent-ai

**Create a Python Virtual Environment**

python -m venv .venv
source .venv/bin/activate

**Install Dependencies**

pip install ollama

**Download the Models**

ollama pull deepseek-r1:7b
ollama pull qwen2.5-coder:7b
ollama pull qwen3:8b

**Run the Application**

python main.py

The application will prompt the user to select a complexity level and enter a task.

---

8. **Security Considerations**

Security and privacy are important considerations throughout the project.

**Current measures include:**

- Private device connectivity through Tailscale.
- SSH key-based authentication.
- SSH password authentication disabled.
- Local AI inference rather than external model APIs.
- Generated code is not automatically executed.
- Generated code does not automatically modify local files.

Additional security measures, access controls and safeguards will be considered as the system develops.

---

9. Future Development

**Planned improvements include:**

* Dedicated NAS with expanded storage capacity.
* Improved file synchronisation and private cloud capabilities.
* Fully configured network-wide DNS filtering.
* Expanded Docker-based services.
* Controlled filesystem access for AI agents.
* Permission-based terminal command execution.
* Automated code execution and testing in a controlled environment.
* Improved persistent agent memory.
* Expanded multi-agent collaboration and orchestration.
* Support for additional programming languages and development tools.

---

10. Project Status

This project is actively being developed.

The intention is to continue expanding it from a local multi-agent AI application into a more comprehensive self-hosted computing environment.

The repository will contain the application source code, configuration examples, setup instructions and technical documentation.

Contributions, suggestions and feedback are welcome.

