#!/usr/bin/env python3
"""
Test weak password policies by attempting to bind to Active Directory with a
dictionary of weak passwords. Only use on lab systems you have permission to test.
"""

import argparse
from ldap3 import Server, Connection, ALL

def get_usernames(conn, base_dn):
    """Retrieve all sAMAccountName values under the given base DN."""
    conn.search(base_dn, '(objectClass=user)', attributes=['sAMAccountName'])
    return [entry.sAMAccountName.value for entry in conn.entries]

def test_passwords(server_addr, domain, usernames, passwords):
    """Attempt NTLM binds for each username/password combination."""
    for user in usernames:
        for pwd in passwords:
            user_creds = f"{domain}\\{user}"
            try:
                with Connection(Server(server_addr), user=user_creds,
                                password=pwd, authentication='NTLM', auto_bind=True):
                    print(f"[!] Weak password found: {user} / {pwd}")
                    break  # stop testing other passwords for this user
            except Exception:
                continue

def main():
    parser = argparse.ArgumentParser(
        description="Check for weak AD passwords via LDAP binds (NTLM).")
    parser.add_argument("--server", required=True,
                        help="IP or hostname of the domain controller")
    parser.add_argument("--domain", required=True,
                        help="NetBIOS domain name (e.g., LAB)")
    parser.add_argument("--base-dn", required=True,
                        help="Base DN for user search (e.g., DC=lab,DC=local)")
    parser.add_argument("--passwords-file", default="weak_passwords.txt",
                        help="File containing weak passwords to test")
    parser.add_argument("--admin-user", default="Administrator",
                        help="Domain admin username for the initial LDAP bind")
    parser.add_argument("--admin-pass", default="Passw0rd!",
                        help="Domain admin password for the initial LDAP bind")
    args = parser.parse_args()

    # Connect as admin to fetch usernames
    server = Server(args.server, get_info=ALL)
    admin_conn = Connection(server,
                            user=f"{args.domain}\\{args.admin_user}",
                            password=args.admin_pass,
                            authentication='NTLM')
    if not admin_conn.bind():
        print("[-] Failed to bind as admin. Check credentials.")
        return
    print("[+] Connected to AD as admin.")
    usernames = get_usernames(admin_conn, args.base_dn)
    print(f"[+] Found {len(usernames)} user objects.")
    # Load weak passwords
    with open(args.passwords_file, 'r') as f:
        passwords = [line.strip() for line in f if line.strip()]
    print(f"[+] Loaded {len(passwords)} weak passwords.")
    # Test each user/password
    test_passwords(args.server, args.domain, usernames, passwords)

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
"""
Test weak password policies by attempting to bind to Active Directory with a
dictionary of weak passwords. Only use on lab systems you have permission to test.
"""

import argparse
from ldap3 import Server, Connection, ALL

def get_usernames(conn, base_dn):
    """Retrieve all sAMAccountName values under the given base DN."""
    conn.search(base_dn, '(objectClass=user)', attributes=['sAMAccountName'])
    return [entry.sAMAccountName.value for entry in conn.entries]

def test_passwords(server_addr, domain, usernames, passwords):
    """Attempt NTLM binds for each username/password combination."""
    for user in usernames:
        for pwd in passwords:
            user_creds = f"{domain}\\{user}"
            try:
                with Connection(Server(server_addr), user=user_creds,
                                password=pwd, authentication='NTLM', auto_bind=True):
                    print(f"[!] Weak password found: {user} / {pwd}")
                    break  # stop testing other passwords for this user
            except Exception:
                continue

def main():
    parser = argparse.ArgumentParser(
        description="Check for weak AD passwords via LDAP binds (NTLM).")
    parser.add_argument("--server", required=True,
                        help="IP or hostname of the domain controller")
    parser.add_argument("--domain", required=True,
                        help="NetBIOS domain name (e.g., LAB)")
    parser.add_argument("--base-dn", required=True,
                        help="Base DN for user search (e.g., DC=lab,DC=local)")
    parser.add_argument("--passwords-file", default="weak_passwords.txt",
                        help="File containing weak passwords to test")
    parser.add_argument("--admin-user", default="Administrator",
                        help="Domain admin username for the initial LDAP bind")
    parser.add_argument("--admin-pass", default="Passw0rd!",
                        help="Domain admin password for the initial LDAP bind")
    args = parser.parse_args()

    # Connect as admin to fetch usernames
    server = Server(args.server, get_info=ALL)
    admin_conn = Connection(server,
                            user=f"{args.domain}\\{args.admin_user}",
                            password=args.admin_pass,
                            authentication='NTLM')
    if not admin_conn.bind():
        print("[-] Failed to bind as admin. Check credentials.")
        return
    print("[+] Connected to AD as admin.")
    usernames = get_usernames(admin_conn, args.base_dn)
    print(f"[+] Found {len(usernames)} user objects.")
    # Load weak passwords
    with open(args.passwords_file, 'r') as f:
        passwords = [line.strip() for line in f if line.strip()]
    print(f"[+] Loaded {len(passwords)} weak passwords.")
    # Test each user/password
    test_passwords(args.server, args.domain, usernames, passwords)

if __name__ == "__main__":
    main()
