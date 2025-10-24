# Active Directory Attack Lab

This repository contains infrastructure and automation scripts for building a small lab to explore offensive security techniques against Active Directory (AD).  **Use these materials only in an environment you own or explicitly control.** Unauthorized testing against production systems is illegal and unethical.

The lab deploys a Samba-based Active Directory Domain Controller via Docker, then provides Python scripts to:

- **Test weak password policies** by attempting LDAP binds with a list of weak passwords.
- **Perform Kerberoasting** (requesting service tickets for accounts with SPNs and extracting their hashes).
- **Enumerate privilege escalation paths** by listing privileged groups and accounts with unconstrained delegation.

A detailed write‑up in `writeup.md` explains each attack and how to use the lab.

## Getting started

1. **Install Docker Compose** and ensure your host supports privileged containers.
2. Clone this repository and change into the directory.
3. Configure `docker-compose.yml` as needed (domain, realm, admin password).
4. Run `docker-compose up -d` to start the AD Domain Controller.
5. Install Python dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
