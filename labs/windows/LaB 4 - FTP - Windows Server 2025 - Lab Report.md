![University logo](lab4-images/00-university-logo.png)

# Lab 4: Creating and Configuring FTP Sites

**Student:** Mohammed Rammal  
**Course / Module:** Network Administration  
**Date:** 20 December 2026  
**Server:** HAX0R  
**Platform:** Windows Server 2025 Datacenter Evaluation – IIS 10

---

## 1. Aim

To install the FTP Server role in IIS, create and configure FTP sites, control access with authentication, authorization and NTFS permissions, open the required firewall ports, verify logging, stop and start a site, and demonstrate FTP User Isolation.

## 2. Background

The original lab was written for IIS 6 on Windows Server 2003. The concepts are unchanged, but the interface and the client tools are different.

| Original lab (IIS 6 / Server 2003) | This lab (IIS 10 / Server 2025) |
|---|---|
| Add/Remove Windows Components → IIS → FTP Services | Server Manager → Add roles and features → Web Server (IIS) → FTP Server |
| Separate **FTP Sites** node | FTP sites are listed under **Sites** |
| FTP Site Creation Wizard | **Add FTP Site** wizard (no isolation page) |
| FTP User Isolation page inside the wizard | **FTP User Isolation** icon on the site |
| Internet Explorer `ftp://` | IE is removed and modern browsers dropped FTP support – the command-line `ftp.exe` client was used |
| `msftpsvc` service | `ftpsvc` service |
| `iisftp.vbs` scripts | PowerShell `WebAdministration` module (`New-WebFtpSite`) |

## 3. Environment

| Item | Value |
|---|---|
| Server | HAX0R, Windows Server 2025 Datacenter Evaluation |
| IP address | 192.168.212.129 |
| Workgroup | WORKGROUP |
| IIS version | Internet Information Services 10 |
| FTP sites | Human Resources (`*:21`, `C:\HR`), Help and Support (`*:2121`, `C:\Support`), Staff (`*:2122`, `C:\Staff`) |
| FTP accounts used | anonymous, `HAX0R\labuser3`, `HAX0R\jsmith` |
| Hypervisor | VMware Workstation |

---

## 4. Procedure

### Part A – Installing IIS and the FTP Server role

1. Server Manager → **Add roles and features**.
2. Installation type: **Role-based or feature-based installation**.
3. Destination server: **hax0r**.
4. Server role: **Web Server (IIS)**.
5. On the role services page: **FTP Server** (FTP Extensibility, FTP Service), **IIS Management Console**, plus the default web server features.
6. Clicked **Install**; the wizard reported *Installation succeeded on hax0r*.

**Figure 1 – Selecting the installation type**

![Installation type](lab4-images/01-installation-type.png)

**Figure 2 – Destination server hax0r (192.168.212.129)**

![Destination server](lab4-images/02-destination-server.png)

**Figure 3 – Selecting the Web Server (IIS) role**

![Server roles](lab4-images/03-server-roles-iis.png)

**Figure 4 – Confirming FTP Server, FTP Extensibility, FTP Service and IIS Management Console**

![Confirm install](lab4-images/04-confirm-ftp-install.png)

**Figure 5 – Installation succeeded**

![Installation succeeded](lab4-images/05-installation-succeeded.png)

### Part B – Opening IIS Manager

Server Manager → **Tools** → **Internet Information Services (IIS) Manager**. The IIS 10 Start page and the server home page (with the FTP feature icons) were reviewed.

**Figure 6 – Server Manager Tools menu**

![Tools menu](lab4-images/06-server-manager-tools.png)

**Figure 7 – IIS Manager Start page (IIS 10)**

![IIS start](lab4-images/07-iis-manager-start.png)

**Figure 8 – HAX0R Home page with the FTP features**

![IIS home](lab4-images/08-iis-home.png)

### Part C – Creating the Human Resources FTP site (GUI)

1. **Sites** → right-click → **Add FTP Site**.
2. FTP site name `Human Resources`, physical path `C:\HR`.
3. Binding **All Unassigned**, port **21**; SSL settings were reviewed (*Allow SSL* shown in Figure 10, then changed to **No SSL** in Figure 11).
4. Authentication: **Anonymous** and **Basic**; Authorization: **All users**, **Read**.

**Figure 9 – Add FTP Site: Human Resources → C:\HR**

![Add FTP site](lab4-images/09-add-ftp-site-hr.png)

**Figure 10 – Binding and SSL settings (Allow SSL)**

![Binding allow SSL](lab4-images/10-binding-allow-ssl.png)

**Figure 11 – Binding and SSL settings (No SSL)**

![Binding no SSL](lab4-images/11-binding-no-ssl.png)

**Figure 12 – Anonymous + Basic authentication, All users, Read**

![Auth and authorization](lab4-images/12-auth-anonymous-read.png)

### Part D – Testing anonymous access

From the command prompt:

```
ftp 192.168.212.129
User: anonymous
Password: (any e-mail address)
```

The server answered `331 Anonymous access allowed` and `230 User logged in`. Inside the session, `pwd` showed the FTP root (`/`) and `dir` an empty directory.

**Figure 13 – Connecting to the FTP server**

![FTP connect](lab4-images/13-ftp-connect.png)

**Figure 14 – Anonymous login accepted**

![Anonymous login](lab4-images/14-anonymous-login.png)

**Figure 15 – `pwd`: the session starts at the FTP root**

![pwd](lab4-images/15-ftp-pwd-root.png)

**Figure 16 – `dir`: empty root directory**

![dir empty](lab4-images/16-ftp-dir-empty.png)

### Part E – Creating the second site with a script

`iisftp.vbs` from the old lab no longer exists, so the site was created with PowerShell:

```powershell
Import-Module WebAdministration
New-Item C:\Support -ItemType Directory -Force
New-WebFtpSite -Name "Help and Support" -PhysicalPath C:\Support -Port 2121
```

The new site was created with **ID 3** and binding `ftp *:2121`.

**Figure 17 – Creating Help and Support with PowerShell**

![PowerShell new site](lab4-images/17-powershell-new-ftpsite.png)

**Figure 18 – Both FTP sites in IIS Manager**

![Sites list](lab4-images/18-sites-list.png)

### Part F – NTFS and IIS authorization

The NTFS permissions of `C:\Support` were reviewed. The folder inherited the default entries (CREATOR OWNER, SYSTEM, Administrators, Users) and **IUSR – Read & execute** was added, because anonymous FTP sessions run as IUSR.

In IIS Manager the site was configured with:

- **FTP Authorization Rules:** Allow All Users – Read
- **FTP Authentication:** Anonymous and Basic enabled

**Figure 19 – C:\Support Security tab (default inherited entries)**

![Support security](lab4-images/19-support-security.png)

**Figure 20 – IUSR granted Read & execute**

![IUSR read](lab4-images/20-iusr-read.png)

**Figure 21 – FTP Authorization Rules: All Users – Read**

![Authorization rules](lab4-images/21-ftp-auth-rules-read.png)

**Figure 22 – FTP Authentication: Anonymous and Basic enabled**

![FTP authentication](lab4-images/22-ftp-authentication.png)

### Part G – Firewall configuration

Because Windows Firewall blocks FTP by default:

1. An inbound rule was created for the non-standard control port 2121.
2. **FTP Firewall Support** was configured with the passive data port range `55000-55020` and the external address `192.168.212.129`.
3. The passive range was opened in the firewall.

**Figure 23 – Firewall rule for TCP 2121**

![Firewall 2121](lab4-images/23-firewall-2121.png)

**Figure 24 – IIS Manager home page before the firewall settings**

![IIS home 2](lab4-images/24-iis-home-2.png)

**Figure 25 – FTP Firewall Support: data channel ports 55000-55020, external IP 192.168.212.129**

![FTP firewall support](lab4-images/25-ftp-firewall-support.png)

**Figure 26 – Firewall rule for the passive data range**

![Firewall passive](lab4-images/26-firewall-passive.png)

**Figure 27 – Sites overview (Default Web Site, Help and Support, Human Resources)**

![Sites list 2](lab4-images/27-sites-list-2.png)

### Part H – Client tests and troubleshooting

A test file was created (`echo HR file > C:\HR\hr.txt`) and the FTP server was contacted again. Three problems were found and solved:

| Problem | Cause | Solution |
|---|---|---|
| `ftp localhost 2121` printed the usage text | `ftp.exe` does not accept a port on the command line | Use `ftp`, then `open localhost 2121` |
| `530 ... The user's password must be changed before signing in` | The account was created with *User must change password at next logon* in Lab 3 | `net user labuser3 /logonpasswordchg:no` |
| `534 Policy requires SSL` (on the 2121 site) | FTP SSL Settings set to *Require* | Set to *Allow SSL connections* |

**Figure 28 – C:\HR\hr.txt created and anonymous login on the HR site**

![HR txt anonymous](lab4-images/28-hr-txt-anonymous.png)

**Figure 29 – The port must be given with `open`, not on the command line**

![Port syntax error](lab4-images/29-ftp-port-syntax-error.png)

**Figure 30 – Login refused: password must be changed**

![Password must change](lab4-images/30-password-must-change.png)

**Figure 31 – Successful login as HAX0R\labuser3 after clearing the flag**

![Login success](lab4-images/31-labuser3-login-success.png)

**Figure 32 – Listing the HR directory (hr.txt) as an authenticated user**

![Dir HR](lab4-images/32-dir-hr-txt.png)

### Part I – Correcting permissions for upload

Listing worked, but the authenticated user had only *Read & execute* on `C:\Support` (inherited). The user was granted the needed NTFS permission and a write authorization rule was added in IIS.

**Figure 33 – Lab User (HAX0R\labuser3): Read & execute only**

![Lab user read](lab4-images/33-labuser-read-only.png)

**Figure 34 – FTP Authorization Rules: All Users Read; labuser3 Read, Write**

![Auth rules labuser3](lab4-images/34-auth-rules-labuser3-rw.png)

### Part J – Uploading as labuser3

**Figure 35 – `dir` on port 2121 as labuser3 (hello.txt)**

![Dir hello](lab4-images/35-dir-hello-2121.png)

**Figure 36 – hello.txt in Explorer opened in Notepad**

![Hello explorer](lab4-images/36-hello-txt-explorer.png)

**Figure 37 – `put C:\Support\hello.txt uploaded-by-labuser3.txt` and the listing after upload**

![Put upload](lab4-images/37-put-upload.png)

**Figure 38 – uploaded-by-labuser3.txt in Explorer, content verified in Notepad**

![Upload explorer](lab4-images/38-upload-explorer.png)

### Part K – FTP logging

The FTP Logging settings were reviewed (W3C Extended, `C:\inetpub\logs\LogFiles`, daily rollover) and the log file of the Help and Support site was opened: `FTPSVC3\u_ex261220.log`. It contains the requests, including the failed `USER HAX0R\labuser3` attempt with status 534.

**Figure 39 – FTP Logging settings**

![FTP logging](lab4-images/39-ftp-logging.png)

**Figure 40 – FTPSVC3 log file**

![FTPSVC log](lab4-images/40-ftpsvc-log.png)

### Part L – Stopping and starting the FTP site

Using the **Manage FTP Site** menu in the Actions pane: the site was stopped (Start available) and then started again (Stop available). The 2003 lab's `net stop msftpsvc` corresponds to `net stop ftpsvc` today.

**Figure 41 – Site stopped: Start is available**

![Manage FTP site start](lab4-images/41-manage-ftp-site-start.png)

**Figure 42 – Site running: Stop is available**

![Manage FTP site stop](lab4-images/42-manage-ftp-site-stop.png)

### Part M – FTP User Isolation

A Staff FTP site was created on port 2122 with root `C:\Staff`, containing one subfolder per user (`labuser3`, `jsmith`) with one file each (`hey.txt`, `bye.txt`). The site was set to **FTP User Isolation → Isolate users → User name directory**, so each user should be restricted to `C:\Staff\<username>`.

**Figure 43 – C:\Staff with the per-user folders**

![Staff folders](lab4-images/43-staff-folders.png)

**Figure 44 – C:\Staff permissions (Jane Smith and Lab User entries, Lab User selected)**

![Staff permissions](lab4-images/44-staff-permissions.png)

**Figure 45 – FTP User Isolation applied to the Staff site ("changes successfully saved")**

![Isolation enabled](lab4-images/45-isolation-enabled.png)

**Figure 46 – C:\Staff contents**

![Dir staff](lab4-images/46-dir-staff.png)

**Figure 47 – FTP User Isolation dialog**

![Isolation dialog](lab4-images/47-isolation-dialog.png)

**Figure 48 – Per-user folders and icacls output**

![Staff ACLs](lab4-images/48-staff-acls.png)

### Part N – Diagnosing the isolation logon

The isolated logon first failed with *"User cannot log in, home directory inaccessible – the system cannot find the path specified"*. The diagnosis showed that the site and the folders were correct but the inherited NTFS permissions were not (Figure 48: `jsmith` had Modify on labuser3's folder, while labuser3 had only Read on his own). To determine whether isolation itself was responsible, isolation was temporarily switched to *Do not isolate users → FTP root directory*, after which the logon succeeded.

**Figure 49 – Isolation temporarily disabled for the diagnosis ("changes successfully saved")**

![Isolation disabled test](lab4-images/49-isolation-disabled-test.png)

**Figure 50 – Successful logon as HAX0R\labuser3 on port 2122**

![Login after fix](lab4-images/50-login-after-fix.png)

**Figure 51 – `dir labuser3`: hey.txt**

![Dir labuser3](lab4-images/51-dir-labuser3.png)

**Figure 52 – `dir jsmith`: bye.txt**

![Dir jsmith](lab4-images/52-dir-jsmith.png)

---

## 5. Results

| Test | Expected | Observed |
|---|---|---|
| IIS + FTP Server role installed | FTP features in IIS Manager | **PASS** – Figures 4–5 |
| Human Resources FTP site | Bound to port 21, `C:\HR` | **PASS** – Figure 18 |
| Help and Support FTP site via PowerShell | New site on 2121, `C:\Support` | **PASS** – Figure 17 |
| Anonymous read access | Login and listing | **PASS** – Figures 14–16, 28 |
| Basic authentication | Login as `HAX0R\labuser3` | **PASS** after clearing the "must change password" flag – Figures 30–31 |
| Upload as authenticated user | File transferred | **PASS** – `uploaded-by-labuser3.txt` – Figures 37–38 |
| IIS authorization rules | Read for all, Read/Write for labuser3 | **PASS** – Figures 21, 34 |
| Firewall / passive data ports | Data channel works | **PASS** – Figures 23, 25–26 |
| FTP logging | Log entries for the sessions | **PASS** – Figure 40 |
| Stop / start site | Both actions available | **PASS** – Figures 41–42 |
| FTP User Isolation | Users restricted to their own folder | **Configured** (Figure 45); the final session was run with isolation temporarily disabled for diagnosis (Figure 49), so both folders were listed from one session (Figures 51–52) |

## 6. Discussion

- **Two different permission systems.** IIS authorization rules decide what an FTP user may do through the FTP protocol (Read/Write), while NTFS decides what the Windows account can do on the files. The effective result is the most restrictive combination – the same principle as share vs NTFS permissions in Lab 1-2.
- **Anonymous access.** Anonymous FTP sessions run under the IUSR account, so IUSR needs NTFS access to the site root, otherwise the login succeeds but listings fail.
- **Authentication is clear text.** FTP sends the username and password unencrypted. IIS supports FTPS (FTP over SSL), and the modern alternative is SFTP through OpenSSH. Port 21/2121 should not be exposed to the Internet.
- **Firewall.** Modern Windows Firewall blocks FTP by default; both the control port and the passive data port range must be allowed, which the old lab did not need to cover.
- **The "must change password" flag.** An account created with this flag cannot log on through FTP, because FTP cannot perform an interactive password change. It was cleared with `net user labuser3 /logonpasswordchg:no`.
- **User Isolation.** Isolation maps each user to `<site root>\<username>`. NTFS permissions must also be set per folder – inherited permissions from the root can silently give one user access to another user's directory (Figure 48). Isolation should be combined with explicit per-folder ACLs.
- **Workgroup limits.** The third isolation mode (*using Active Directory*) needs a domain and cannot be demonstrated on a standalone server. Site separation by IP address is also limited here: with one IP, separate sites were created on separate ports instead.
- **Scripting.** `iisftp.vbs` was removed with IIS 6; PowerShell's `WebAdministration` module is the modern equivalent.

## 7. Conclusion

The FTP service was installed on Windows Server 2025, three FTP sites were created (Human Resources on port 21, Help and Support on 2121, Staff on 2122), and access was controlled with anonymous/basic authentication, IIS authorization rules, NTFS permissions and firewall rules. Anonymous read, authenticated upload, logging and site stop/start were all verified. The troubleshooting showed how IIS, NTFS and account settings combine, and FTP User Isolation was configured and diagnosed as a final task.

---

## Appendix – Figure index

| Figure | File | Description |
|---|---|---|
| Logo | 00-university-logo.png | University logo |
| 1 | 01-installation-type.png | Installation type |
| 2 | 02-destination-server.png | Destination server |
| 3 | 03-server-roles-iis.png | Web Server (IIS) role |
| 4 | 04-confirm-ftp-install.png | FTP Server features confirmed |
| 5 | 05-installation-succeeded.png | Installation succeeded |
| 6 | 06-server-manager-tools.png | Tools menu |
| 7 | 07-iis-manager-start.png | IIS Manager start page |
| 8 | 08-iis-home.png | HAX0R home page |
| 9 | 09-add-ftp-site-hr.png | Add FTP Site – Human Resources |
| 10 | 10-binding-allow-ssl.png | Binding – Allow SSL |
| 11 | 11-binding-no-ssl.png | Binding – No SSL |
| 12 | 12-auth-anonymous-read.png | Authentication/Authorization |
| 13 | 13-ftp-connect.png | FTP client connection |
| 14 | 14-anonymous-login.png | Anonymous login |
| 15 | 15-ftp-pwd-root.png | pwd / |
| 16 | 16-ftp-dir-empty.png | dir (empty) |
| 17 | 17-powershell-new-ftpsite.png | PowerShell New-WebFtpSite |
| 18 | 18-sites-list.png | Sites list |
| 19 | 19-support-security.png | C:\Support Security tab |
| 20 | 20-iusr-read.png | IUSR read |
| 21 | 21-ftp-auth-rules-read.png | Authorization rules |
| 22 | 22-ftp-authentication.png | FTP authentication |
| 23 | 23-firewall-2121.png | Firewall rule 2121 |
| 24 | 24-iis-home-2.png | IIS home page |
| 25 | 25-ftp-firewall-support.png | FTP Firewall Support |
| 26 | 26-firewall-passive.png | Passive port rule |
| 27 | 27-sites-list-2.png | Sites overview |
| 28 | 28-hr-txt-anonymous.png | hr.txt + anonymous login |
| 29 | 29-ftp-port-syntax-error.png | ftp.exe usage text |
| 30 | 30-password-must-change.png | 530 password must change |
| 31 | 31-labuser3-login-success.png | labuser3 login success |
| 32 | 32-dir-hr-txt.png | dir hr.txt |
| 33 | 33-labuser-read-only.png | Lab User read only |
| 34 | 34-auth-rules-labuser3-rw.png | labuser3 Read/Write rule |
| 35 | 35-dir-hello-2121.png | dir hello.txt |
| 36 | 36-hello-txt-explorer.png | hello.txt in Explorer |
| 37 | 37-put-upload.png | put upload |
| 38 | 38-upload-explorer.png | Uploaded file verified |
| 39 | 39-ftp-logging.png | FTP Logging settings |
| 40 | 40-ftpsvc-log.png | FTPSVC3 log |
| 41 | 41-manage-ftp-site-start.png | Site stopped |
| 42 | 42-manage-ftp-site-stop.png | Site running |
| 43 | 43-staff-folders.png | C:\Staff folders |
| 44 | 44-staff-permissions.png | C:\Staff permissions |
| 45 | 45-isolation-enabled.png | Isolation applied |
| 46 | 46-dir-staff.png | C:\Staff contents |
| 47 | 47-isolation-dialog.png | FTP User Isolation dialog |
| 48 | 48-staff-acls.png | Folder contents + icacls |
| 49 | 49-isolation-disabled-test.png | Isolation temporarily disabled |
| 50 | 50-login-after-fix.png | labuser3 login on 2122 |
| 51 | 51-dir-labuser3.png | dir labuser3 |
| 52 | 52-dir-jsmith.png | dir jsmith |
