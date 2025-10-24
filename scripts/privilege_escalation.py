#!/usr/bin/env python3
"""
Enumerate privileged groups and delegation settings to identify potential
privilege-escalation paths in Active Directory.
"""

import argparse
from ldap3 import Server, Connection, ALL

def list_privileged_groups(conn, base_dn):
    """List members of well-known privileged groups."""
    groups = ["Domain Admins", "Enterprise Admins", "Administrators"]
    for group in groups:
        conn.search(base_dn, f"(cn={group})", attributes=['member'])
        for entry in conn.entries:
            print(f"[*] Members of {group}:")
            for member in entry.member.values:
                print(f"    {member}")

def find_unconstrained_delegation(conn, base_dn):
    """
    Find accounts with unconstrained delegation (userAccountControl flag 0x100000 / 1048576).
    Such accounts can impersonate any user and are prime targets for escalation.
    """
    conn.search(base_dn,
                "(userAccountControl:1.2.840.113556.1.4.803:=524288)",
                attributes=['cn'])
    if conn.entries:
        print("[*] Accounts with unconstrained delegation:")
        for entry in conn.entries:
            print(f"    {entry.cn.value}")
    else:
        print("[*] No accounts with unconstrained delegation found.")

def main():
    parser = argparse.ArgumentParser(
        description="Enumerate privileged groups and delegation in Active Directory.")
    parser.add_argument("--server", required=True, help="Domain controller IP or hostname")
    parser.add_argument("--domain", required=True, help="NetBIOS domain name (e.g., LAB)")
    parser.add_argument("--base-dn", required=True, help="Base DN (e.g., DC=lab,DC=local)")
    parser.add_argument("--user", default="Administrator", help="Username for authentication")
    parser.add_argument("--password", default="Passw0rd!", help="Password for authentication")
    args = parser.parse_args()

    server = Server(args.server, get_info=ALL)
    conn = Connection(server,
                      user=f"{args.domain}\\{args.user}",
                      password=args.password,
                      authentication='NTLM')
    if not conn.bind():
        print("[-] Failed to bind to AD.  Check credentials.")
        return

    print("[+] Connected to AD.")
    list_privileged_groups(conn, args.base_dn)
    find_unconstrained_delegation(conn, args.base_dn)

if __name__ == "__main__":
    main()
