
### 2. `writeup.md`

```markdown
# Active Directory Attack Lab – Walk‑through

This guide explains how to set up the lab, describes each attack technique, and demonstrates how to use the provided scripts.

## Lab environment

We provision a **Samba v4 Active Directory Domain Controller** inside a Docker container.  Samba acts as a Domain Controller, offering LDAP and Kerberos services.  The Compose file defines variables such as domain name (`LAB`), realm (`LAB.LOCAL`) and administrator password.  After running `docker-compose up -d`, you can manage the domain using standard AD tools (e.g., `Active Directory Users and Computers` from a Windows VM).

You may join a Windows 10 client VM to the domain (not included here) for more realistic testing.  A misconfigured AD environment with weak policies can enable attacks like Kerberoasting, AS‑REP roasting and DCSync:contentReference[oaicite:2]{index=2}.

## Weak password policy test

Many AD breaches begin with weak passwords.  The script `weak_password_policy_test.py` binds to LDAP and iterates through a list of known weak passwords (`weak_passwords.txt`) for each user object.  If a bind succeeds, the account/password pair is printed.  Adjust the list of passwords and the base DN as needed.  Use this script to verify whether your domain enforces strong password policies.

## Kerberoasting

Kerberoasting targets service accounts with Service Principal Names (SPNs).  When you request a service ticket for such an account, the ticket is encrypted with the account’s password hash.  You can extract and crack this hash offline.  Impacket’s `GetUserSPNs.py` script performs this request:contentReference[oaicite:3]{index=3}.  Our wrapper script `kerberoast.py` accepts domain credentials and writes the resulting hashes to a file.  Crack them with a tool like `hashcat` using the `-m 13100` mode.

### Steps:
1. Ensure you have a valid domain user account.
2. Run the script:
   ```bash
   python scripts/kerberoast.py LAB.LOCAL username password --dc-ip 192.168.0.5 -o hashes.txt
