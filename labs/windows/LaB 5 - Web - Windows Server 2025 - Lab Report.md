![University logo](lab5-images/00-university-logo.png)

# Lab 5: Creating and Configuring Web Sites

**Student:** Mohammed Rammal  
**Course / Module:** Network Administration  
**Date:** 20 December 2026  
**Server:** HAX0R  
**Platform:** Windows Server 2025 Datacenter Evaluation – IIS 10

---

## 1. Aim

To create and configure web sites and virtual directories in IIS 10, control access to them (authentication and IP restrictions), review logging, test redirection, and stop/start sites – the seven tasks of the original IIS 6 lab.

## 2. Background

The original lab was written for IIS 6 on Windows Server 2003. The main differences:

| Original lab (IIS 6 / Server 2003) | This lab (IIS 10 / Server 2025) |
|---|---|
| Separate **Web Sites** node | Sites node (web and FTP sites together) |
| Web Site Creation Wizard | **Add Website** dialog |
| `iisweb.vbs` / `iisvdir.vbs` | PowerShell `WebAdministration`: `New-Website`, `New-WebVirtualDirectory` |
| Home Directory tab (Read/Write/Execute) | Split across Authorization Rules, Handler Mappings, Directory Browsing and NTFS |
| Authentication Methods dialog | **Authentication** icon; Windows Authentication is an optional feature |
| Directory Security → IP restrictions | **IPv4 Address and Domain Restrictions** |
| .NET Passport | Removed |
| Separate IP per site (172.16.11.221–224) | One IP on HAX0R – separate **ports** (8080, 8081) were used instead |

## 3. Environment

| Item | Value |
|---|---|
| Server | HAX0R, Windows Server 2025 Datacenter Evaluation, IIS 10 |
| IP address | 192.168.212.129 |
| Sites | Default Web Site (`*:80`), Human Resources FTP (`*:21`, `C:\HR`), Help and Support FTP (`*:2121`, `C:\Support`), Staff FTP (`*:2122`, `C:\Staff`), **Human Resources Web** (`http *:8080`, `C:\HR`), **Help Desk Web** (`http *:8081`, `C:\Help`) |
| Browser | Microsoft Edge |

---

## 4. Procedure

### Part A – Preliminary steps

The Web Server role was already installed in Lab 4; `Install-WindowsFeature Web-Server -IncludeManagementTools` reported *NoChangeNeeded*. The content folders were created: `C:\HR`, `C:\Help`, `C:\HR Policies` and `C:\helpdesk`.

**Figure 1 – Verifying the Web Server role in PowerShell**

![Install IIS](lab5-images/01-install-iis.png)

**Figure 2 – Creating the content folders**

![Create folders](lab5-images/02-create-folders.png)

### Part B – Examining the Default Web Site

IIS Manager → Sites → Default Web Site → Bindings showed `http`, port 80, IP `*` (All Unassigned), exactly like the 2003 lab.

**Figure 3 – Default Web Site bindings (*:80)**

![Default web site bindings](lab5-images/03-default-web-site-bindings.png)

### Part C – Creating the Human Resources web site (GUI)

Sites → right-click → **Add Website**:

- Site name `Human Resources Web`
- Physical path `C:\HR`
- Binding `http`, All Unassigned, port **8080** (since the Default Web Site already owns port 80)

**Figure 4 – Add Website: Human Resources Web, C:\HR, port 8080**

![Add website HR](lab5-images/04-add-website-hr.png)

### Part D – Creating the Help Desk web site with a script

`iisweb.vbs` no longer exists, so the site was created in PowerShell:

```powershell
Import-Module WebAdministration
New-Website -Name "Help Desk Web" -PhysicalPath C:\Help -Port 8081
Get-Website
```

The site received ID 6 and binding `http *:8081`.

**Figure 5 – New-Website output and the full site list**

![New website helpdesk](lab5-images/05-new-website-helpdesk.png)

### Part E – Local virtual directories

1. **GUI:** Human Resources Web → right-click → Add Virtual Directory → alias `policies` → `C:\HR Policies`.
2. **Script:** `New-WebVirtualDirectory -Site "Human Resources Web" -Name "procedures" -PhysicalPath "C:\HR Policies"`.

As in the old lab, the script-created directory is also an application (different icon).

**Figure 6 – Add Virtual Directory: /policies → C:\HR Policies**

![Add virtual dir policies](lab5-images/06-add-virtual-dir-policies.png)

**Figure 7 – New-WebVirtualDirectory: procedures**

![New virtual dir procedures](lab5-images/07-new-virtual-dir-procedures.png)

### Part F – Remote virtual directory (UNC share)

The folder `C:\helpdesk` was shared (Figures 8–9) and a virtual directory `usermanual` was created inside Help Desk Web pointing at `\\HAX0R\helpdesk`.

**Figure 8 – Sharing C:\helpdesk (Administrators owner, Mohamed_Hax0r read/write)**

![Helpdesk share](lab5-images/08-helpdesk-share-permissions.png)

**Figure 9 – Lab User added with Read permission**

![Helpdesk share lab user](lab5-images/09-helpdesk-share-labuser-read.png)

**Figure 10 – Add Virtual Directory: /usermanual → C:\helpdesk**

![Add virtual dir usermanual](lab5-images/10-add-virtual-dir-usermanual.png)

**Figure 11 – Connect As: application user (pass-through authentication)**

![Connect as pass-through](lab5-images/11-connect-as-pass-through.png)

### Part G – Controlling access

**Authentication** (Help Desk Web):

- Anonymous Authentication was disabled.
- Windows Authentication was enabled – this is an optional IIS feature that had to be installed first (`Install-WindowsFeature Web-Windows-Auth`).

**Figure 12 – Authentication page, Anonymous enabled**

![Auth anonymous enabled](lab5-images/12-authentication-anonymous-enabled.png)

**Figure 13 – Anonymous Authentication disabled**

![Anonymous disabled](lab5-images/13-anonymous-disabled.png)

**Figure 14 – Windows Authentication enabled (HTTP 401 Challenge)**

![Windows auth enabled](lab5-images/14-windows-auth-enabled.png)

With no default document and directory browsing off, the site returned **403.14** (Figure 15). The Default Document list already contained `index.html` (Figure 16); after creating the page the Help Desk site displayed it (Figure 18).

**Figure 15 – 403.14 Forbidden: no default document, directory browsing disabled**

![403.14](lab5-images/15-403-14-no-default-document.png)

**Figure 16 – Default Document list**

![Default document list](lab5-images/16-default-document-list.png)

**Figure 17 – Directory browsing enabled: only web.config is listed**

![Directory browsing](lab5-images/17-directory-browsing-webconfig.png)

**Figure 18 – Help Desk page working**

![Helpdesk page](lab5-images/18-helpdesk-page.png)

**IP restrictions** (IPv4 Address and Domain Restrictions): a deny rule for `192.168.212.129` was added, producing **403.503**, then removed.

**Figure 19 – Add Deny Restriction Rule for 192.168.212.129**

![Deny IP rule](lab5-images/19-deny-ip-rule.png)

**Figure 20 – 403.503 Forbidden (IpRestrictionModule)**

![403.503](lab5-images/20-403-503-ip-denied.png)

### Part H – Troubleshooting during the lab

| Problem | Cause | Solution |
|---|---|---|
| 500.19 on /usermanual/ | The worker process could not read `C:\helpdesk\web.config` | Set *Physical Path Credentials* to a specific user with access |
| `IIS AppPool\Help Desk Web` not found | Wrong application pool name | Used *Connect as → Specific user* instead |
| ERR_SSL_PROTOCOL_ERROR | URL typed as `https://` on an HTTP-only port | Use `http://` |
| 403.14 | No default document / directory browsing disabled | Added index.html / enabled Directory Browsing |

**Figure 21 – Share permissions for helpdesk (Everyone)**

![Helpdesk share everyone](lab5-images/21-helpdesk-share-everyone.png)

**Figure 22 – https:// on the HTTP port: ERR_SSL_PROTOCOL_ERROR**

![HTTPS error](lab5-images/22-https-ssl-error.png)

**Figure 23 – 500.19: cannot read web.config due to insufficient permissions**

![500.19](lab5-images/23-500-19-webconfig-permissions.png)

**Figure 24 – Logging: W3C format, local time for file naming and rollover**

![Logging settings](lab5-images/24-logging-settings.png)

**Figure 25 – "IIS AppPool\Help Desk Web" not found in Check Names**

![App pool not found](lab5-images/25-app-pool-name-not-found.png)

**Figure 26 – usermanual: Physical Path Credentials set to HAX0R\labuser3**

![Specific user](lab5-images/26-usermanual-specific-user.png)

**Figure 27 – /usermanual/ opens through the UNC share**

![Usermanual opened](lab5-images/27-usermanual-opened.png)

### Part I – Web site logging

The Help Desk Web logging was verified (W3C extended, daily rollover, local time – Figure 24) and the log file `W3SVC6\u_ex261220.log` was opened, showing the browser requests.

**Figure 28 – W3SVC6 log file**

![W3SVC6 log](lab5-images/28-w3svc6-log.png)

### Part J – The Human Resources page

**Figure 29 – http://localhost:8080 serving the Human Resources page**

![Human resources page](lab5-images/29-human-resources-page.png)

### Part K – Web site redirection

On Help Desk Web, **HTTP Redirect** was configured to send requests to `http://localhost:8080` with status code **302 (Found)**, and tested in the browser.

**Figure 30 – HTTP Redirect: http://localhost:8080, status 302**

![HTTP redirect](lab5-images/30-http-redirect.png)

**Figure 31 – Browser redirected to localhost:8080**

![Redirect result](lab5-images/31-redirect-result.png)

### Part L – Stopping and starting the web site

The site was stopped and started from IIS Manager (**Manage Website → Stop / Start**); the stopped site shows the stop marker on its icon. `iisreset` is the command-line equivalent for restarting all of IIS.

**Figure 32 – Help Desk Web stopped**

![Site stopped](lab5-images/32-site-stopped.png)

**Figure 33 – Help Desk Web started again**

![Site started](lab5-images/33-site-started.png)

---

## 5. Results

| Test | Expected | Observed |
|---|---|---|
| IIS installed | Role present | **PASS** – Figure 1 |
| Default Web Site | `*:80` binding | **PASS** – Figure 3 |
| Human Resources Web site | Port 8080, `C:\HR` | **PASS** – Figure 4 |
| Help Desk Web site via script | Port 8081, `C:\Help` | **PASS** – Figure 5 |
| Local virtual directory (GUI) | /policies → C:\HR Policies | **PASS** – Figure 6 |
| Local virtual directory (PowerShell) | /procedures | **PASS** – Figure 7 |
| Remote virtual directory (UNC) | /usermanual accessible | **PASS** after setting path credentials – Figures 10, 26–27 |
| Anonymous disabled, Windows auth | Login required | **PASS** – Figures 13–14 |
| Default document | Page displayed | **PASS** – Figure 18 |
| IP restriction | Deny → 403.503 | **PASS** – Figures 19–20 |
| Logging | W3C log entries | **PASS** – Figures 24, 28 |
| Redirection | Browser follows redirect | **PASS** – Figures 30–31 |
| Stop / start | Site stops and starts | **PASS** – Figures 32–33 |

## 6. Discussion

- **Several independent access layers.** Web access requires: the site binding, IIS authentication, IIS authorization, IP restrictions, NTFS permissions and the share permissions (for UNC paths). The most restrictive layer wins – the same principle as Labs 1–2 and 4.
- **Identity matters for remote content.** With *pass-through* authentication a UNC virtual directory is read by the application pool identity, not the logged-on user. That caused the 500.19 error until *Physical Path Credentials* were set to `HAX0R\labuser3`.
- **Windows Authentication is optional.** Unlike IIS 6, the feature must be installed before it appears in the Authentication page. With Anonymous enabled, no login prompt appears at all.
- **Default document vs directory browsing.** A 403.14 is not a permissions error: it means there is nothing to serve. Adding `index.html` or enabling Directory Browsing fixes it.
- **IP restrictions work at the request level** – the 403.503 was returned even before authentication ("Logon User: Not yet determined").
- **Ports instead of IP addresses.** Because HAX0R has a single IP, the sites were separated by port (8080, 8081) instead of the five IP addresses used in the 2003 lab.
- **HTTPS needs a binding and certificate.** Using `https://` on a plain HTTP port produces ERR_SSL_PROTOCOL_ERROR.
- **Logging** is still W3C extended by default, written to `C:\inetpub\logs\LogFiles\W3SVC<id>`; using local time helps reading the log.

## 7. Conclusion

Web sites and virtual directories were created on Windows Server 2025 using both IIS Manager and PowerShell, access was controlled with authentication, IP restrictions and NTFS/share permissions, logging was verified, and redirection and stop/start were exercised. The lab also produced realistic troubleshooting: a 500.19 caused by path credentials, a 403.14 caused by a missing default document, and an SSL protocol error caused by using https on an HTTP port.

---

## Appendix – Figure index

| Figure | File | Description |
|---|---|---|
| Logo | 00-university-logo.png | University logo |
| 1 | 01-install-iis.png | Install-WindowsFeature Web-Server |
| 2 | 02-create-folders.png | New content folders |
| 3 | 03-default-web-site-bindings.png | Default Web Site bindings |
| 4 | 04-add-website-hr.png | Add Website – HR, 8080 |
| 5 | 05-new-website-helpdesk.png | New-Website + Get-Website |
| 6 | 06-add-virtual-dir-policies.png | Virtual dir policies |
| 7 | 07-new-virtual-dir-procedures.png | Virtual dir procedures |
| 8 | 08-helpdesk-share-permissions.png | helpdesk share |
| 9 | 09-helpdesk-share-labuser-read.png | Help desk share – Lab User |
| 10 | 10-add-virtual-dir-usermanual.png | Virtual dir usermanual |
| 11 | 11-connect-as-pass-through.png | Connect As – pass-through |
| 12 | 12-authentication-anonymous-enabled.png | Authentication – anonymous on |
| 13 | 13-anonymous-disabled.png | Anonymous disabled |
| 14 | 14-windows-auth-enabled.png | Windows auth enabled |
| 15 | 15-403-14-no-default-document.png | 403.14 |
| 16 | 16-default-document-list.png | Default Document |
| 17 | 17-directory-browsing-webconfig.png | Directory browsing |
| 18 | 18-helpdesk-page.png | Help Desk page |
| 19 | 19-deny-ip-rule.png | Deny IP rule |
| 20 | 20-403-503-ip-denied.png | 403.503 |
| 21 | 21-helpdesk-share-everyone.png | Share permissions |
| 22 | 22-https-ssl-error.png | ERR_SSL_PROTOCOL_ERROR |
| 23 | 23-500-19-webconfig-permissions.png | 500.19 |
| 24 | 24-logging-settings.png | Logging settings |
| 25 | 25-app-pool-name-not-found.png | App pool name not found |
| 26 | 26-usermanual-specific-user.png | Specific path credentials |
| 27 | 27-usermanual-opened.png | /usermanual/ works |
| 28 | 28-w3svc6-log.png | W3SVC6 log |
| 29 | 29-human-resources-page.png | HR page on 8080 |
| 30 | 30-http-redirect.png | HTTP Redirect configuration |
| 31 | 31-redirect-result.png | Browser after the redirect |
| 32 | 32-site-stopped.png | Site stopped |
| 33 | 33-site-started.png | Site started |
