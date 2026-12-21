# Network Administration – Setup Guide

## Part 1: Lab 6-7 – Active Directory + DHCP   ·   Part 2: Linking Two PCs

**Platform:** Windows Server 2025 (HAX0R) + Windows Server 2025 (HAX0R2 as client)  
**Student:** Mohammed Rammal  
**Course / Module:** Network Administration

This document lists every step in order and says *where* each command is typed:

| Marker | Where |
|---|---|
| GUI | Server Manager / IIS Manager / ADUC / DHCP console |
| PS (Admin) | Windows PowerShell, Run as Administrator |
| CMD (Admin) | Command Prompt, Run as Administrator |
| CMD | Normal Command Prompt |
| Browser | Microsoft Edge |

---

# Part 1 – Lab 6-7: Active Directory and DHCP

## 0. Before you start (pre-flight)

1. **Snapshot the VM** in VMware (VM → Snapshot → Take Snapshot). This lab changes HAX0R into a domain controller.
2. **Static IP** (GUI: Win+R → `ncpa.cpl` → adapter → IPv4 → Properties):
   - IP `192.168.212.20`, mask `255.255.255.0`, gateway `192.168.212.2`, DNS `127.0.0.1`
   - Use an address outside VMware's NAT pool (usually `.128–.254`).
3. **Domain name to use:** `iutsaida.edu.lb` (NetBIOS `IUTSAIDA`).
4. **DSRM password:** complex, written down. It is only used for restore operations.
5. Note: HAX0R already has IIS from Labs 4–5. It still works after promotion, but ideally IIS runs on member servers, not on a DC.
6. Existing local accounts (`labuser3`, `jsmith`, `sales1`…) are migrated into the domain during promotion.

---

## 1. Install the AD DS role

**GUI:** Server Manager → Add roles and features → Role-based installation → select HAX0R → check **Active Directory Domain Services** → Install.

**PS (Admin):**
```powershell
Install-WindowsFeature AD-Domain-Services -IncludeManagementTools
```

When it finishes, Server Manager shows the yellow flag: **Promote this server to a domain controller**.

## 2. Promote HAX0R to a domain controller

**GUI:** click **Promote this server to a domain controller**:

1. Deployment Configuration → **Add a new forest** → Root domain name `iutsaida.edu.lb`
2. Domain Controller Options → keep the functional levels → check **DNS server** and **Global Catalog** → enter the **DSRM password**
3. DNS Options → a warning about delegation appears → **ignore it and click Next**
4. Additional Options → NetBIOS name `IUTSAIDA` (filled automatically)
5. Paths → keep the defaults (`C:\Windows\NTDS`, `C:\Windows\SYSVOL`)
6. Review Options → **Prerequisites Check** → **Install** → the server restarts by itself

**PS (Admin) – one-line equivalent:**
```powershell
Install-ADDSForest -DomainName "iutsaida.edu.lb" -DomainNetbiosName "IUTSAIDA" -InstallDns -SafeModeAdministratorPassword (Read-Host -AsSecureString)
```

After the restart, log in as **`IUTSAIDA\Administrator`** (not `HAX0R\Administrator`).

## 3. Verify Active Directory

- **GUI:** Server Manager → AD DS shows HAX0R and `iutsaida.edu.lb`; `Win+R` → `dsa.msc` (ADUC); `dnsmgmt.msc` (DNS Manager)
- **PS (Admin):**
```powershell
Get-ADDomain
dcdiag
whoami
```

## 4. Create a domain user

**GUI:** `dsa.msc` → right-click `Users` → New → User → first/last name, logon name `student1` → password → options (domain password policy applies: complexity, 42-day expiry).

Optional – profile and home folder (Profile tab of the user): Profile path `\\HAX0R\Profiles\%username%`, Home folder Connect `H:` to `\\HAX0R\Users\%username%` (share these folders first).

## 5. Install the DHCP Server role

**GUI:** Server Manager → Add roles → **DHCP Server** → Install → then **Complete DHCP configuration** (important: it creates the DHCP Administrators/Users groups).

**PS (Admin):**
```powershell
Install-WindowsFeature DHCP -IncludeManagementTools
```

## 6. Authorize the DHCP server in AD

**GUI:** `Win+R` → `dhcpmgmt.msc` → right-click `hax0r.iutsaida.edu.lb` → **Authorize** → refresh (the red down arrow becomes green).

**PS (Admin):**
```powershell
Add-DhcpServerInDC -DnsName hax0r.iutsaida.edu.lb -IPAddress 192.168.212.20
```

## 7. Create and activate a scope

**GUI:** DHCP console → IPv4 → right-click → **New Scope**:

| Wizard page | Value |
|---|---|
| Name | LAB-SCOPE |
| IP range | 192.168.212.100 – 192.168.212.199 |
| Subnet mask | 255.255.255.0 |
| Exclusions | any static addresses inside the range (none if .20 is outside) |
| Lease duration | 8 days |
| Router (gateway) | 192.168.212.2 |
| DNS server | 192.168.212.20 |
| WINS | empty |
| Activate scope | Yes |

## 8. Test with the client (HAX0R2)

Inside HAX0R2:

1. **GUI:** `ncpa.cpl` → adapter → IPv4 → *Obtain an IP address automatically*
2. **CMD:**
```cmd
ipconfig /release
ipconfig /renew
ipconfig /all
```
3. Check the output: `DHCP Enabled: Yes`, `DHCP Server: 192.168.212.20`, an address in `192.168.212.100–199`, the gateway and DNS options.

**PS (Admin) on HAX0R** – check the lease from the server side:
```powershell
Get-DhcpServerv4Scope
Get-DhcpServerv4Lease -ScopeId 192.168.212.0
```

## 9. Expected errors and fixes

| Error / symptom | Cause | Fix |
|---|---|---|
| Promotion fails: "network location cannot be reached", "no static IP" | NIC still on DHCP | Set the static IP first |
| "DNS delegation cannot be created" warning | No parent DNS zone | Ignore → Next |
| "The wizard cannot access the list of domains in the forest" | DNS points to VMware/router | DNS `127.0.0.1` |
| DSRM password rejected | Password complexity | 8+ chars, upper+lower+digit+symbol |
| Cannot log in after reboot | Using `HAX0R\Administrator` | Use `IUTSAIDA\Administrator` |
| `lusrmgr.msc` shows no local users | Normal on a DC | Use `dsa.msc` |
| Local accounts "disappeared" | Migrated into the domain | Find them in ADUC |
| Kerberos / login errors | Clock off by more than 5 minutes | `w32tm /resync` |
| DHCP red arrow, "not authorized" (event 1053) | Not authorized in AD | Authorize, restart the DHCP service |
| Authorize → access denied | Not a domain admin / post-install wizard skipped | Log in as domain admin, complete DHCP configuration |
| Client gets `169.254.x.x` | No DHCP reached | Same virtual network? scope active? firewall UDP 67/68? |
| Client gets `.128–.254` from VMware | VMware NAT has its own DHCP | Virtual Network Editor → uncheck *Use local DHCP service* |
| Duplicate IP addresses | Scope overlaps static addresses | Exclude gateway, server and printers |
| "Address range and mask contradict" | Wrong mask | `255.255.255.0` for `192.168.212.x` |
| IIS/FTP behaves differently after promotion | Accounts are now domain accounts | Log in as `IUTSAIDA\labuser3` |

## 10. Screenshot checklist

- [ ] Static IP configured
- [ ] AD DS role install + promote flag
- [ ] Deployment Configuration (new forest)
- [ ] DSRM password page
- [ ] DNS delegation warning
- [ ] Prerequisites check passed
- [ ] Login as domain Administrator + Server Manager
- [ ] ADUC with the domain user
- [ ] DNS Manager zone
- [ ] `dcdiag` / `Get-ADDomain`
- [ ] DHCP role installed + post-install
- [ ] Authorized server (green)
- [ ] New Scope wizard pages
- [ ] Activated scope + address lease
- [ ] `ipconfig /all` on HAX0R2

---

# Part 2 – Linking Two PCs (file sharing lab)

**Goal:** connect two Windows computers, give them IP addresses, ping each other, share a folder, open it with `\\IP`, map it as a drive, and hide it with `$`.

**Machines:** use HAX0R2 as PC1 and a second VM (or HAX0R) as PC2. If HAX0R is a domain controller, log in with a domain account – the sharing steps are identical.

## 1. Rename the computers

- **GUI (Windows 11/Server):** Settings → System → About → Rename this PC (Advanced) → Change → `PC1` / `PC2` → restart
- **Server 2025 alternative:** Server Manager → Local Server → computer name → Change

Renaming requires a restart.

## 2. Give each PC an IP address

**GUI:** `Win+R` → `ncpa.cpl` → right-click the adapter → Properties → IPv4 → Properties:

| PC | IP | Mask | Gateway (optional) |
|---|---|---|---|
| PC1 | 192.168.212.30 | 255.255.255.0 | 192.168.212.2 |
| PC2 | 192.168.212.31 | 255.255.255.0 | 192.168.212.2 |

Use addresses outside the DHCP scope if HAX0R is handing out `.100–.199`. Both VMs must be on the same VMware network.

**CMD** – verify:
```cmd
ipconfig
```

## 3. Ping each other

**CMD on PC1:**
```cmd
ping 192.168.212.31
```
and the reverse on PC2. Four replies = the link works.

If ping fails: allow *File and Printer Sharing (Echo Request – ICMPv4-In)* in the firewall, or turn the firewall off for the lab.

## 4. Share a folder

On PC2 (the machine hosting the files):

1. Create `C:\Shared` and put a test file inside.
2. **GUI:** right-click → Properties → Sharing → **Advanced Sharing** → check **Share this folder** → Permissions → give the other user Read (or Full Control) → OK
3. Turn on sharing: Settings → Network & internet → Advanced sharing settings → Private: *Network discovery* and *File and printer sharing* ON.

The shared folder shows a hand overlay (Windows 11 may hide it – check `net share` instead).

**CMD on PC2:**
```cmd
net share
```

## 5. Open the share from PC1

**GUI:** `Win+R` → `\\192.168.212.31` → Enter → if asked, log in with an account that exists on PC2 (`PC2\username` + password) → the share opens.

**CMD:**
```cmd
net use \\192.168.212.31\Shared
```

Copy a file from PC1 into the share and verify it appears on PC2.

## 6. Map the share as a drive

**GUI:** File Explorer → This PC → **Map network drive** → drive `Z:` → folder `\\192.168.212.31\Shared` → Finish.

**CMD:**
```cmd
net use Z: \\192.168.212.31\Shared /persistent:yes
```
Remove it later with `net use Z: /delete`.

## 7. Hidden share with `$`

On PC2: Advanced Sharing → change the share name to `Shared$` (or create a new share ending in `$`).

From PC1:
```
\\192.168.212.31\Shared$
```
The share no longer appears when browsing `\\192.168.212.31`, but can still be opened explicitly. (Windows already has built-in hidden shares: `C$`, `ADMIN$`, `IPC$` – see them with `net share`.)

## 8. Troubleshooting

| Symptom | Fix |
|---|---|
| Ping fails | Firewall (ICMP rule), wrong subnet, VM network mismatch |
| `\\IP` → "Windows cannot access" | File sharing off, network profile Public → set Private |
| Password prompt | Use an account from the target PC: `PC2\user`; easiest: same user+password on both |
| No hand icon | Normal on Windows 11 – verify with `net share` |
| Mapped drive error 53 | Typo in the path or share name |
| Hidden share invisible | Expected – type `\\IP\Shared$` explicitly |
| Access denied on the share | Share permissions or NTFS on C:\Shared |

## 9. Screenshot checklist

- [ ] Both computers renamed (PC1 / PC2)
- [ ] IP configuration on both (`ncpa.cpl` and `ipconfig`)
- [ ] Successful `ping` both ways
- [ ] Shared folder (hand icon / Sharing tab / `net share`)
- [ ] `\\IP` showing the share
- [ ] File copied over the network
- [ ] Mapped drive `Z:`
- [ ] Hidden share `$` opened explicitly
