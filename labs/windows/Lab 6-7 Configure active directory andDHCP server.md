




## 1

Objectif : Installation et configuration   de Windows 2000 server

## Windows 2000 Server
La  famille  Microsoft®  Windows 2000®  Server  constitue  la  prochaine  génération  de  la  série  de  systèmes
d'exploitation  Windows NT Server.  Cette  version,  qui  exploite  les  forces  de  Windows NT  Server  version
4.0, constitue la cinquième version majeur du système d'exploitation depuis sa sortie en 1993.
Il  existe  plusieurs  versions  de  Windows 2000  Server :  Windows 2000  Server  destiné  aux  serveurs  de
départements et de groupes de travail, Windows 2000 Advanced Server destiné aux serveurs d'applications
et aux serveurs départementaux plus robustes, et Windows 2000 DataCenter Server destiné aux systèmes de
serveurs les plus stratégiques des entreprises.
L'ensemble   de   cette   famille   offre   les   meilleurs   services   de   gestion   de   réseau,   d'applications,   de
communication et de Web tout en  garantissant une fiabilité, une évolutivité et une  facilité d'administration
accrues.  Réunies,  ces  fonctionnalités  réduisent  considérablement  les  coûts  informatiques  et  donnent
naissance  à  une  nouvelle  génération  de  solutions  d'entreprise  qui  confèrent  un  réel  avantage  concurrentiel
aux entreprises.
Besoins de la clientèle
Microsoft travaille en étroite collaboration avec ses clients afin de développer et de leur livrer des produits
répondant à leurs besoins. Windows 2000 Server intègre les suggestions envoyés ces deux dernières années
par ces clients sur Windows NT Server 4.0 et résout des questions majeures comme :
 L'augmentation de la fiabilité et de l'évolutivité de l'ensemble du système ;
 Les services Internet et d'applications complets ;
 L'administration puissante de bout en bout puissante assurant la réduction du coût total de
possession.
## Windows 2000 Server
## Minimum Requirements
Processor 133 MHz or higher Pentium-compatible CPU
Memory 256  megabytes  (MB)  of  RAM  recommended  minimum  [128  MB  minimum  supported;  4
gigabytes (GB) maximum]
Hard Disk 2  GB  hard  disk  with  a  minimum  of  1.0  GB  free  space.  (Additional free  hard  disk  space  is
required if you are installing over a network.)
CPUSupport Windows 2000 Server supports up to four CPUs on one machine

## Windows 2000 Advanced Server
## Minimum Requirements
Processor 133 MHz or higher Pentium-compatible CPU
Memory 256 MB of RAM recommended minimum (128 MB minimum supported; 8 GB maximum)
Hard Disk 2  GB  hard  disk  with  a  minimum  of  1.0  GB  free  space.  (Additional  free  hard  disk  space  is




## 2
required if you are installing over a network.)
CPUSupport Windows 2000 Advanced Server supports up to eight CPUs on one machine

## Windows 2000 Datacenter Server
## Minimum Requirements
Computer 8-way  capable  or  higher  server  (supports  up  to  32-way)  *Note:  Fault-tolerant  system
configurations are required to have at least 8 processors within the hardware solution
Processor Pentium III Xeon processors or higher
Memory 256 megabytes (MB) of RAM recommended
Hard Disk 2  gigabyte  (GB)  hard  disk  with  a  minimum  of  1  GB  free  space.  (Additional  free  hard
disk space is required if you are installing over a network.)
For Windows XP
 233  MHz  minimum  required  (single  or  dual  processor  system);*  Intel  Pentium/Celeron  family,  or
AMD K6/Athlon/Duron family, or compatible processor recommended
 128  megabytes  (MB)  of  RAM  or  higher  recommended  (64  MB  minimum  supported;  may  limit
performance and some features)
 1.5 gigabytes (GB) of available hard disk space*
What are the Windows Server 2003 Hardware/System requirements?
Review the table on this page to determine the minimum and recommended system requirements needed to
run Windows Server 2003, Standard Edition, Enterprise Edition, Datacenter Edition, and Web Edition.
## Requirement Standard Edition Enterprise Edition Datacenter Edition Web Edition
Minimum CPU
## Speed
133 MHz 133 MHz for x86-
based computers
733 MHz for
## Itanium-based
computers*
400 MHz for x86-
based computers
733 MHz for
## Itanium-based
computers*
133 MHz
## Recommended
CPU Speed
550 MHz 733 MHz 733 MHz 550 MHz
Minimum RAM 128 MB 128 MB 512 MB 128 MB
## Recommended
Minimum RAM
## 256 MB 256 MB 1 GB 256 MB
Maximum RAM 4 GB 32 GB for x86-
based computers
512 GB for
## Itanium-based
computers*
64 GB for x86-
based computers
512 GB for
## Itanium-based
computers*
## 2 GB
## Multiprocessor
## Support **
Up to 4 Up to 8 Minimum 8
required
Up to 2




## 3
## Maximum 64
Disk Space for
## Setup
1.5 GB 1.5 GB for x86-
based computers
2.0 GB for Itanium-
based computers*
1.5 GB for x86-
based computers
2.0 GB for Itanium-
based computers*
## 1.5 GB

- Important: The 64-bit versions of Windows Server 2003, Enterprise Edition and Windows Server 2003,
Datacenter Edition are only compatible with 64-bit Intel Itanium-based systems. They cannot be
successfully installed on 32-bit systems.

## The Installation Process
The Windows 2000 Server installation process includes three phases: the Pre-Copy Phase, Text mode, and
GUI mode.
Pre-Copy Phase
During the Pre-Copy Phase, all of the files needed for the installation are copied to temporary directories on
the local hard drive. When you use the Winnt.exe or Winnt32.exe command to initiate an installation over
the network, all the files needed to complete the installation are copied over the network to a temporary
directory named $WIN_NT$.~LS. Setup then continues, as it would if you were performing the installation
from a local drive, moving on to the Text mode phase of the installation process and then to the GUI mode
phase.
You can choose not to create the boot floppies by selecting the check box Copy All Setup Files From The
Setup CD To The Hard Drive. The check box is under the Advanced Options button. When you select this
option, a $WIN_NT$.~BT directory is created on the disk. This directory contains the files that would have
been on the four boot floppies.
While the files are being copied into the $WIN_NT$.~LS directory, Windows 95, Windows 98, or
Windows NT is still running. This means there is less down time during the upgrade.
## Text Mode
In Text mode setup, Setup prompts you for information needed to complete the installation. After you
accept the license agreement, you specify or create an installation partition and choose a file system. All
files required for installation are copied from the temporary directory (or the CD-ROM) into the installation
directory on the hard disk of the target computer.
## Windows 2000 Server Licensing Agreement
The Windows 2000 Server Licensing Agreement takes up several pages. Use the Page Down key to move
through the agreement, and then press F8 to agree. This appears before Text mode if you use Winnt32 or
Autorun to start your setup.
## Existing Installations




## 4
If Setup detects any existing Windows 2000 installations, it displays them in a list. You can select an
installation and press R to repair it, or press Esc to continue.
## Partitions
Setup displays all existing partitions and free space on the system. Using the Up and Down arrow keys you
can select where you want to install Windows 2000 Server. At this point you can create and delete
partitions. Press Enter to continue.
## File Systems
Setup gives you the option of keeping the current file system intact or allows you to convert it to NTFS. If
you do not want to change it, select the Leave Current File System Intact option, which is the default, and
press Enter to continue.
Setup examines your hard disks and copies the files it needs for installation from the temporary directory to
the installation directory. (Winnt is the default directory.)
GUI Mode
After completing the Text mode portion of Setup, the computer restarts and GUI mode begins. This phase
allows you to select which optional components to install and allows you to select the administrator
password.
GUI mode consists of three distinct stages:
## 1. Gathering Information About Your Computer
## 2. Installing Windows 2000 Server Networking
## 3. Completing Setup
## Gathering Information About Your Computer
The Gathering Information About Your Computer stage is a series of dialog boxes that Windows 2000 uses
to collect configuration information for setting up your system. During this stage, Windows 2000 security
features are installed and devices are installed and configured.
## Regional Settings
Windows 2000 displays the current (default) regional settings. You can add support for additional
languages, change your location settings for the system, and configure the user account default settings as
well.
## Personalize Your Software
When configuring your system, you must enter the name that Windows 2000 Server is registered to. In
addition, you can add the name of the organization, although this is optional.
## Licensing Mode
You must select the Per Server or Per Seat licensing method. If you select Per Server, you must enter the
number of Per Server licenses.




## 5
## Licensing
Windows 2000 Server supports two licensing modes: Per Server and Per Seat. In Per Server mode, Client
Access Licenses (CALs) are assigned to a server. In Per Seat mode, each computer that accesses the
Windows 2000 Server computer requires a separate CAL.
Per-Server Licensing
With Per Server licensing, CALs are assigned to a particular server. Each CAL allows one connection per
client computer to the server for basic network services. You must have at least as many CALs that are
dedicated to the server as the maximum number of client computers that could be used to connect
concurrently to that server.
Per Server licensing is preferred by small companies with only one computer running Windows 2000
Server. It is also useful for Internet or remote-access servers where client computers might not be licensed
as Windows 2000 network client computers. In this situation, Per Server licensing allows you to specify a
maximum number of concurrent server connections and reject any additional logon attempts.
If you are unsure which licensing mode to use, choose Per Server because you can change, only once, from
Per Server to Per Seat licensing at no additional cost (by double-clicking the Licensing icon in the Control
Panel). It is not necessary to notify Microsoft to make this change. This is a one-way conversion; you
cannot convert from Per Seat to Per Server.
Per-Seat Licensing
The Per Seat licensing mode requires a separate CAL for each client computer used to access Windows
2000 Server for basic network services. After a client computer has a CAL, it can be used to access any
computer running Windows 2000 Server on the enterprise network. Per Seat licensing is often more
economical for large networks in which client computers will be used to connect to more than one server.
With Terminal Services, the licensing mode is usually Per Seat, except with the Terminal Services Internet
Connector license, where the mode would always be Per Server. If you plan to use Terminal Services, you
need to install two components: Terminal Services and Terminal Services Licensing.
Client Access License (CAL)
A CAL gives client computers the right to connect to computers running Windows 2000 Server so that the
client computers can connect to network services, shared folders, and print resources. When you install
Windows 2000 Server, you must choose a CAL mode: Per Seat or Per Server.
Computer Name and Administrator Password
You must enter a computer name (NetBIOS name of up to 15 characters) when you install Windows 2000.
Note that the autogenerated name is 15 characters long. The name you enter must be different from other
computer, workgroup, or domain names on the network. A default computer name is displayed. You can
access the default name or type in a computer name.
You can also enter an Administrator password for the local Administrator user account. This password can
be up to 127 characters long, or it can be left blank.
## Optional Component Manager




## 6
The Optional Component Manager allows you to add or remove additional components during and after
installation.
Date and Time Settings
During the installation process, you must select the appropriate time zone and adjust the date and time
settings, if necessary, including automatic adjustments for daylight savings time.
## Installing Windows 2000 Server Networking
When Setup completes the Gathering Information About Your Computer stage, it returns to the Windows
2000 Setup screen. Setup then examines the computer to detect installed network adapters. This can take
several minutes.
## Networking Settings
The Windows 2000 networking setup begins with a dialog box offering a choice between Typical settings
(default) or Custom settings. Typical settings configure the system with the all the defaults: Client for
Microsoft Networks, File and Print Sharing for Microsoft Networks, and Internet Protocol (TCP/IP)
configured as a DHCP client.
## Completing Setup
The Completing Setup stage performs the following actions and requires no user interaction. The following
table provides an overview of the tasks performed by Setup during this stage.
## Task  Description
Copying files  Setup copies any remaining files necessary to the installation directory such as
accessories and bitmaps.
Configuring the
computer
Setup creates your start menu, program groups, sets up the print spooler, printers,
services, the administrator account, fonts, the Pagefile, and the registration of
many dynamic-link libraries (DLLs).
Saving the
configuration
Setup saves your configuration to the registry, creates the repair directory, and
resets the Boot.ini.
## Removing
temporary files
Setup removes the temporary files and directories created and used during
installation, such as the $WIN_NT$.~LS directory, and also compacts the system
hives in the registry.
## Installing Windows 2000 Server
you install Windows 2000 Server on a computer with no formatted partitions. During installation, you use
the Windows 2000 Server Setup program to create a partition on your hard disk, on which you install
Windows 2000 Server as a stand-alone server in a workgroup.
  Procedure 1: Creating Windows 2000 Server Setup diskettes
Complete this procedure on a computer running MS-DOS or any version of Windows with access to the
Bootdisk directory on the Windows 2000 Server installation CD-ROM.




## 7
If your computer is configured with a bootable CD-ROM drive, you can install Windows 2000 without
using the Setup disks. To complete this exercise as outlined, bootable CD-ROM support must be disabled in
the BIOS.
## IMPORTANT

This procedure requires four formatted 1.44-MB disks. If you use diskettes that contain data, the data will
be overwritten without warning.
- Label the four blank, formatted 1.44-MB diskettes as follows:
## Windows 2000 Server Setup Disk #1
## Windows 2000 Server Setup Disk #2
## Windows 2000 Server Setup Disk #3
## Windows 2000 Server Setup Disk #4
- Insert the Microsoft Windows 2000 Server CD-ROM into the CD-ROM drive.
- If the Windows 2000 CD-ROM dialog box appears prompting you to install or upgrade to Windows
2000, click Exit.
- Open a command prompt.
- At the command prompt, change to your CD-ROM drive. For example, if your CD-ROM drive
name is E, type E: and press Enter.
- At the command prompt, change to the Bootdisk directory by typing cd bootdisk and pressing
## Enter.
- If you are creating the setup boot diskettes from a computer running MS-DOS, a Windows 16-bit
operating system or Windows 9x, type makeboot a: (where a: is the name of your floppy disk drive)
and then press enter. If you are creating the setup boot diskettes from a computer running
Windows NT or Windows 2000, type makebt32 a: (where a: is the name of your floppy disk drive)
and then press Enter.
Windows 2000 displays a message indicating that this program creates the four setup disks for
installing Windows 2000. It also indicates that four blank formatted high-density floppy disks are
required.
- Press any key to continue.
Windows 2000 displays a message prompting you to insert the disk that will become the Windows
## 2000 Setup Boot Disk.
- Insert the blank formatted diskette labeled Windows 2000 Server Setup Disk #1 into the floppy disk
drive, and then press any key to continue.
After Windows 2000 creates the disk image, it displays a message prompting you to insert the
diskette labeled Windows 2000 Server Setup Disk #2.
- Remove Disk #1, insert the blank formatted diskette labeled Windows 2000 Server Setup Disk #2
into the floppy disk drive, and then press any key to continue.
After Windows 2000 creates the disk image, it displays a message prompting you to insert the
diskette labeled Windows 2000 Server Setup Disk #3.




## 8
- Remove Disk #2, insert the blank formatted diskette labeled Windows 2000 Server Setup Disk #3
into the floppy disk drive, and then press any key to continue.
After Windows 2000 creates the disk image, it displays a message prompting you to insert the disk
labeled Disk #4.
- Remove Disk #3, insert the blank formatted diskette labeled Windows 2000 Server Setup Disk #4
into the floppy disk drive, and then press any key to continue.
After Windows 2000 creates the disk image, it displays a message indicating that the imaging
process is done.
- At the command prompt, type exit and then press Enter.
- Remove the disk from the floppy disk drive and the CD-ROM from the CD-ROM drive.
  Procedure 2: Running the Windows 2000 Server Pre-Copy and Text mode Setup routine
This procedure is completed on Computer 1. It is assumed for this procedure that Computer 1 has no
operating system installed, the disk is not partitioned, and bootable CD-ROM support, if available, is
disabled.
- Insert the disk labeled Windows 2000 Server Setup Disk #1 into the floppy disk drive, insert the
Windows 2000 Server CD-ROM into the CD-ROM drive, and restart Computer 1.
After the computer starts, Windows 2000 Setup displays a brief message that your system
configuration is being checked, and then the Windows 2000 Setup screen appears.
Notice that the gray bar at the bottom of the screen indicates that the computer is being inspected and
that the Windows 2000 Executive is loading, which is a minimal version of the Windows 2000
kernel.
- When prompted, insert Setup Disk #2 into the floppy disk drive, and then press Enter.
Notice that Setup indicates that it is loading the HAL, fonts, locale specific data, bus drivers, and
other software components to support your computer's motherboard, bus, and other hardware. Setup
also loads the Windows 2000 Setup program files.
- When prompted, insert Setup Disk #3 into the floppy disk drive, and then press Enter.
Notice that Setup indicates that it is loading disk drive controller drivers. After the drive controllers
load, the setup program initializes drivers appropriate to support access to your disk drives. Setup
might pause several times during this process.
- When prompted, insert Setup Disk #4 into the floppy disk drive, and then press Enter.
Setup loads peripheral support drivers, like the floppy disk driver and file systems, and then it
initializes the Windows 2000 Executive and loads the rest of the Windows 2000 Setup program.
If you are installing the evaluation version of Windows 2000, a Setup notification screen appears
informing you that you are about to install an evaluation version of Windows 2000.
- Read the Setup Notification message, and then press Enter to continue.




## 9
Setup displays the Welcome To Setup screen.
Notice that, in addition to the initial installation of Windows 2000, you can use Windows 2000
Setup to repair or recover a damaged Windows 2000 installation.
- Read the Welcome To Setup message, and then press Enter to begin the installation phase of
## Windows 2000 Setup.
Setup displays the License Agreement screen.
- Read the license agreement, pressing Page Down to scroll to the bottom of the screen.
- Select I Accept The Agreement by pressing F8.
Setup displays the Windows 2000 Server Setup screen, prompting you to select an area of free space
or an existing partition on which to install Windows 2000. This stage of setup provides a way for
you to create and delete partitions on your hard disk.
If Computer 1 does not contain any disk partitions (as required for this exercise), you will notice that
the hard disk listed on the screen contains an existing unformatted partition.
- Make sure that the Unpartitioned space partition is highlighted, and then type C .
Setup displays the Windows 2000 Setup screen, confirming that you've chosen to create a new
partition in the unpartitioned space and informing you of the minimum and maximum sizes of the
partition you might create.
- Specify the size of the partition you want to create (2048 MB), and then press Enter to continue.
Although you can create additional partitions from the remaining unpartitioned space during setup, it is
recommended that you perform additional partitioning tasks after you install Windows 2000. To partition
hard disks after installation, use the Disk Management snap-in.
Setup displays the Windows 2000 Setup screen, showing the new partition as C: New
(Unformatted).
- Make sure the new partition is highlighted, and press Enter.
You are prompted to select a file system for the partition.
- Use the arrow keys to select Format The Partition Using The NTFS File System, and then press
## Enter.
The Setup program formats the partition with NTFS. After it formats the partition, Setup examines
the hard disk for physical errors that might cause Setup to fail and then copies files to the hard disk.
This process will take several minutes.
Eventually, Setup displays the Windows 2000 Server Setup screen. A red status bar counts down for
15 seconds before Setup restarts the computer.
- Remove the Setup disk from the floppy disk drive.
## IMPORTANT




## 10

If your computer supports booting from the CD-ROM drive, and this feature was not disabled in the BIOS,
the computer will boot from the Windows 2000 Server installation CD-ROM after Windows 2000 Setup
restarts. This will cause Setup to start again from the beginning. If this happens, remove the CD-ROM and
then restart the computer.
- Setup loads the Windows 2000 Setup wizard.
  Procedure 3: Running the GUI-mode and gathering information phase of Windows 2000 Server
## Setup
This procedure begins the graphical portion of setup on Computer 1.
- On the Welcome to the Windows 2000 Setup Wizard screen, click Next to begin gathering
information about your computer.
Setup configures NTFS folder and file permissions for the operating system files, detects the
hardware devices in the computer, and then installs and configures device drivers to support the
detected hardware. This process takes several minutes.
- On the Regional Settings page, make sure that the system locale, user locale, and keyboard layout
are correct for your language and location, and then click Next.
You can modify regional settings after you install Windows 2000 by using Regional Options in Control
## Panel.
Setup displays the Personalize Your Software page, prompting you for your name and organization
name. Setup uses your organization name to generate the default computer name. Many applications
that you install later will use this information for product registration and document identification.
- In the Name field, type your name; in the Organization field, type the name of an organization; and
then click Next.
If the Your Product Key screen appears, enter the product key provided with Windows 2000 Server and then
click Next.
Setup displays the Licensing Modes screen, prompting you to select a licensing mode. By default,
the Per Server licensing mode is selected. Setup prompts you to enter the number of licenses you
have purchased for this server.
- Select the Per Server Number of concurrent connections radio button, type 5 for the number of
concurrent connections, and then click Next.
## IMPORTANT

Per Server number of concurrent connections and 5 concurrent connections are suggested values to be used
to complete your self-study. You should use a legal number of concurrent connections based on the actual
licenses that you own. You can also choose to use Per Seat instead of Per Server.
Setup displays the Computer Name And Administrator Password screen.
Notice that Setup uses your organization name to generate a suggested name for the computer.




## 11
- In the Computer Name field, type IUTSRV .
Windows 2000 displays the computer name in all capital letters regardless of how it is entered.
- In the Administrator Password field and the Confirm Password field, type password (all lower case)
and then click Next. Passwords are case-sensitive, so make sure you type password in all lowercase
letters.
Setup displays the Windows 2000 Components screen, indicating which Windows 2000 system
components Setup will install.
You can install additional components after you install Windows 2000 by using Add/Remove
Programs in Control Panel. Make sure to install only the components selected by default during
setup. Later in your training, you will be installing additional components.
## 7. Click Next.
If a modem is detected in the computer during setup, Setup displays the Modem Dialing Information
page.
- If the Modem Dialing Information screen appears, enter an area code or city code and click Next.
The Date and Time Settings screen appears.
- Enter the correct date and time and time zone settings, and then click Next.
The Network Settings screen appears and Setup installs networking components.
  Procedure 4: Completing the installing Windows Networking Components phase of Windows 2000
## Server Setup
Networking is an integral part of Windows 2000 Server. There are many selections and configurations
available. In this procedure, basic networking is configured. In a later exercise, you will install additional
network components.
- On the Networking Settings screen, make sure that Typical Settings is selected, and then click Next
to begin installing Windows networking components.
This setting installs networking components that are used to gain access to and share resources on a
network and configures TCP/IP to automatically obtain an IP address from a DHCP server on the
network.
Setup displays the Workgroup or Computer Domain screen, prompting you to join either a
workgroup or a domain.
- On the Workgroup Or Computer Domain screen, make sure that the radio button No, This Computer
Is Not On A Network Or Is On A Network Without A Domain is selected, and that the workgroup
name is WORKGROUP, and then click Next.
Setup displays the Installing Components screen, displaying the status as Setup installs and
configures the remaining operating system components according to the options you specified. This
will take several minutes.




## 12
Setup then displays the Performing Final Tasks screen, which show the status as Setup finishes
copying files, making and saving configuration changes, and deleting temporary files. Computers
that do not exceed the minimum hardware requirements might take 30 minutes or more to complete
this phase of installation.
Setup then displays the Completing the Windows 2000 Setup Wizard screen.
- Remove the Windows 2000 Server CD-ROM from the CD-ROM drive, and click Finish.
## IMPORTANT

If your computer supports booting from the CD-ROM drive and you did not remove the installation CD-
ROM, and if you disable this feature in the BIOS, the computer will run setup again soon after Setup restarts
the computer. If this happens, remove the CD-ROM and then restart the computer.
Windows 2000 restarts and runs the newly installed version of Windows 2000 Server.
  Procedure 5: Completing the hardware installation phase of Windows 2000 Server Setup
During this final phase of installation, any Plug and Play hardware not detected in the previous phases of
setup will be detected.
- At the completion of the startup phase, log on by pressing Ctrl+Alt+Delete.
- In the Enter Password dialog box, type Administrator in the User Name field, and type password
in the Password field.
- Click OK.
If Windows 2000 detects hardware that was not detected during Setup, the Found New Hardware
Wizard screen displays, indicating that Windows 2000 is installing the appropriate drivers.
- If the Found New Hardware Wizard screen appears, verify that the Restart The Computer When I
Click Finish check box is cleared and then click Finish to complete the Found New Hardware
wizard.
Windows 2000 displays the Microsoft Windows 2000 Configure Your Server dialog box. From this
dialog box, you can configure a variety of advanced options and services.
- Select the I Will Configure This Server Later radio button, and click Next.
- From the next screen that appears, clear the Show This Screen At Startup check box.
- Close the Configure Your Server screen.
  Procedure 6: Adjusting the display settings
Setup selects a default resolution that is compatible with the video adapter that Setup has detected. You can
change the default settings now or at any time after you install Windows 2000.
If you do not know the refresh frequency that your monitor supports with the color palette and screen area
you selected, do not change the default setting. Setting the refresh frequency too high might damage your
monitor.
- If you wish to adjust your display settings to show more colors or a higher screen resolution, run
Control Panel and select Display.




## 13
The Display Properties dialog box appears.
- Select the Settings tab to adjust your screen area and colors, and click OK.
A Display Properties message box appears warning you that your settings will be applied and that if
you don't respond to the message box that appears after the display settings are adjusted, the original
display settings will be restored.
- Click OK.
If the display settings are valid, a Monitor Settings message box will appear.
- Click Yes to make the changes permanent.
You have now completed the Windows 2000 Server installation and are logged on as Administrator.
## 5. Close Control Panel.




## 14
## Windows 2000 Domains
A Windows 2000 domain is a logical grouping of network computers that share a central directory database.
A directory database contains user accounts and security information for the domain. In Windows 2000, the
directory database is known as the directory and is the database portion of Active Directory services, which
is the Windows 2000 directory service. In a domain, the directory resides on computers that are configured
as domain controllers. A domain controller is a server that manages all security-related user/domain
interactions and centralizes administration.

Figure: A Windows 2000 domain
A domain does not refer to a single location or a specific type of network configuration. The computers in a
domain can share physical proximity on a small local area network (LAN) or can be located in different
corners of the world, communicating over various kinds of connections, including analog connections,
Integrated Services Digital Networks (ISDNs), or Digital Subscriber Lines (DSLs).
Windows 2000 domains provide the following advantages:
 A domain provides centralized administration because all user information is stored centrally.
 A domain provides a single logon process for users to gain access to network resources, such as file,
print, and application resources for which they have permissions. A user can log on to one computer
and access resources on another computer in the network as long as that user has appropriate
permissions to the resource.
 A domain provides scalability so that you can create very large networks.




## 15
Configure the Active Directory

An active Directory service is the directory service included in Windows 2000. Active Directory services
provide a single point of network management, allowing you to add, remove, and relocate users and
resources easily.
An active Directory service includes the directory, which stores information about network resources, as
well as all the services that make the information available and useful. The resources stored in the directory,
such as user data, printers, servers, databases, groups, computers, and security policies, are known as
objects.
## Active Directory Features
Active Directory services organize resources hierarchically in domains. A domain is a logical grouping of
servers and other network resources under a single domain name. The domain is the basic unit of replication
and security in a Windows 2000 network.
Each domain includes one or more domain controllers. A domain controller is a Windows 2000 Server
computer that stores a complete replica of the domain directory. To simplify administration, all domain
controllers in Active Directory services are peers, so you can make changes to any domain controller and
the updates are replicated to all other domain controllers in the domain.

When installing Windows 2000 Server, it is configured to work as "Standalone Server".
When making the first logon, you will be presented with "Windows 2000 Configure Your Server":



You   can continue   the   configuration   at   this   time,   but   you   can   also   select   to   close   this   window
and  to  configure  other  items  on  the  system  or  to  install  some  other  software,  because  this  window  will  be
shown on each new logon until you have made the configuration and selected that this window will NOT be
displayed anymore.





## 16


You can display this window at any time by selecting in the menu "Configure Your Server",
which is part of the "Administrative Tools"

There are multiple possibilities to configure a server for "Active Directory", depending on
whether you have a small network with just one server or a larger network with multiple servers or even a
WAN with server in multiple countries.
In this installation example below, I assume that this is the only Windows 2000 server on the
network.

If you have no special needs for the configuration, then you can simply follow the instructions of this wizard
to configure your system:
- select "This is the only server in my network"
- continue with "Next":



This selection would "automatically configure" the server with all required components:
- the Active Directory
- a DHCP-server
- a DNS-server (which is required for the Active Directory)





## 17


Before allowing this wizard to reconfigure completely my system, I could press on "Show more details":



The wizard would define for us the IP-address for the server and the subnet for our complete network,
which we did not like: we needed to use a different IP-address.
we decided therefore to cancel this step and to follow the advise to go back to "Home" to select the other
option : "One or more servers are already running in my network" :





## 18



No more fully automated installation by a wizard:




We need now to select manually the services to be installed from the menu on the left.
Lets select "Active Directory":





## 19


You have the possibility to read more about the details of domain controller and on how to define multiple
domain-controllers in a network.

## Important:
the installation of the Active Directory requires that at least ONE partition on the hard disk is formatted with
NTFS. If you do not yet have such a partition, you can cancel here the installation of the Active Directory,
prepare a partition in NTFS and then restart this configuration.


Continue the installation with "Start the Active Directory Wizard" or we could close this window and
installed the Active directory by the command  "dcpromo" from the Run window.



just "Next"





## 20

We are installing the first Domain Controller


## Trees
A tree is a grouping or hierarchical arrangement of one or more Windows 2000 domains that allows global
resource sharing. A tree can consist of a single Windows 2000 domain. However, you can create a larger
contiguous namespace by joining multiple domains in a hierarchical structure.
The following illustration (Figure below) provides an example of a parent domain (microsoft.com) and two
child domains (dev.microsoft.com and product.microsoft.com).

Figure: A domain tree
All domains in a tree share information and resources to function as a single unit. There is only one
directory in a domain tree, but each domain maintains a portion of the directory that contains the user
account information for the users in that domain. Within a tree, a user who logs on in one domain can use
resources in another domain, as long as the user has the appropriate permissions.




## 21




Again, we are installing a first domain controller and for this domain, we need to create a new domain tree.

Example: I will call below our   domain "iutsaida.edu.lb".

## Forests
A forest is a grouping of one or more trees. Forests allow organizations to group divisions (or two
organizations to combine their networks) that do not use the same naming scheme, operate independently,
yet need to communicate with the entire organization.
The trees in the forest share the same schema and rules on how objects work together. All domains in a
forest have the same global catalog and configuration container.




Like in nature, trees usually grow in a forest, and using this comparison, we need to define
the forest for our domain tree.
In general, each new top-level domain name (like: iutsaida.edu.lb) would be a new forest.





## 22
Since this is our first domain, we need to create a new "forest" for our "Domain Tree"



















To avoid problems, we are redefining my domain name to be now: “".

It does NOT matter, whether this name is registered and in use already on the Internet,
because you will be using it only on your own network, and as long as you are not
registering this domain name as Internet Domain name, it will NOT be known by the
Internet users.


While a network with ONLY Windows2000 systems can work using only DNS, any network with "legacy"
versions  of  Windows   (WfW,  Windows95/98/ME,  Windows  NT4)  requires  the  use  of   NetBIOS",  either
using  "NetBEUI" -protocol  or  using  "NetBIOS  over  TCP/IP",  for  which  we  need  to  define  a  NetBIOS
compatible Domain name.
Here we can use now the name of the workgroup, which I like to change to a domain.


## IUTSAIDA
iutsaida.edu.lb




## 23

You need to define the location for the database and Log-file for the Active Directory.



Remember the window with the information on the Active Direcory stating the need to a partition in NTFS?
At this time, the "SYSVOL" folder must be defined on an NTFS Disk-partition.

The SYSVOL folder will be later visible as part of the "Network Neighborhood"
or "My Network Places" and will contain user specific file, and to be able to control
the access to these files, that partition must be



iutsaida.edu.lb




## 24


Active Directory is based on using a DNS-server.
Since I did not yet install / configure a DNS-server, it is now required to install it.

Unless you are an expert on DNS-server setup, please follow the recommendation
of the wizard to let the wizard install now the DNS-server.



Again the question: will you have a network with some "legacy" systems (= all pre-Windows 20000, like
Windows95/98/ME/NT4)





## 25

Let's hope, that we will never have to use this password for a Restore operation......



The summary of all the information collected in the previous steps.
Selecting now "Next" will start the installation of the Active Directory and of the DNS-server.



You may have to be patient now for a LONG time: Please, just WAIT!

It will need to install DNS
iutsaida.edu.lb
## IUTSAIDA




## 26


You may have to insert your Windows2000 CD-ROM or point the wizard to the installation files on the disk
(if you copied them from CD-ROM to an I386 folder, as it is often done on NT-installations)























You need to restart!


iutsaida.edu.lb




## 27
Install DHCP server

Windows 2000 uses/installs as default TCP/IP protocol. While in a small home network it is easy to assign
manually the IP-addresses (or use the Windows98/ME Auto-IP-configuration and / or the Windows2000
Auto-IP-configuration), you will on an office network like to use the "comfort" of using a DHCP-server to
control and manage the distribution of IP-addresses.

Like on Windows NT4, where the DHCP-server is only available on NT4-Server and not with Windows
NT4-workstation, the DHCP-server is not included in Windows2000 Professional, but only on the Windows
2000 Server versions.

Note: on the system, where the DHCP-server is getting installed, you MUST use a static    (= manually
assigned) IP-address:



Like with all other Server related components, you can start the setup of the DHCP-server from "Configure
Your Server", which is part of the "Administrative Tools"







## 28


On the left side, expand on "Networking", select "DHCP" and then start the "Windows Component
## Wizard":


To start the "Windows Component Wizard", you could also have used in the Control-Panel the applet for
"Add / Remove Programs" and selected to "Add / Remove Windows Components":





## 29

Select (click on) the line "Networking Services" and then click on the button "Details":

Locate and select the line by placing the checkmark on:
"Dynamic Host Configuration Protocol (DHCP)",
(other items may already be selected), continue with "OK"

Back in the window of "Windows Component Wizard", continue now with "Next"









## 30


The system will rumble while configuring the network components. And then you are "Finished"

Configure DHCP server

After installing the DHCP-server, you will need to configure it before you can use it:



Select "DHCP", which is part of the Windows menu "Administrative Tools". In the left plane, you will see
the name and IP-address of the DHCP-server.




## After
installation, a
DHCP server
is not
authorized. Do
not forget this
later !
( see below )

You need to
define the

iutsaida.edu.lb
iutsaida.edu.lb




## 31
range of IP-addresses to be assigned (=distributed) by the DHCP-server. A definition of a range of IP-
addresses (with or without additional options) is called a "Scope": select your DHCP-server and then either
with a right-click or from the menu "Actions" selects to define a "New Scope":




Up comes the Wizard select "Next"

Define a name for your scope continue with "Next"

iutsaida.edu.lb
iutsaida.edu.lb




## 32
Define the range of
IP-address and the
subnet-mask. Select a
range, which does not
include the IP-address
of the server itself or
any other device with
a manually assigned
IP-address (like:
network printers).
Although you could
exclude them in the
next step, usually a
range is reserved for
such manually
assigned addresses
and then the rest (in
this case: 100 - 199) is
given to the DHCP-
server for automatic
distribution.




## LAB-LAN




## 33

If you could not define separate ranges for manually assigned and DHCP-assigned IP-addresses, then you
could here define IP-addresses or ranges of IP-addresses to be excluded: not to be used by the DHCP-server.



Typically, an IP-address is assigned (= "leased”) for a limited time. This avoid running out of addresses,
when visitors to you office connect to the network and get an IP-address assigned. Without a time limit,
such an IP-address could not be reused.

Usually, 8 days is a good choice and will ensure that people every day in the office will |continue to use the
same IP-address once assigned to them, since their systems will in time extend the "lease". And if they come
back from a 2-week vacation and the "lease" has expired, then the DHCP-server will  assign a new IP-
address to them.


In addition to the IP-address and Sub-Netmask, a DHCP- server can also be use to define other TCP/IP
configuration items on the Client systems.





## 34


Is your office network part of a larger company Wide-Area network (WAN ) ?
Then you need to configure the client computers with the IP-address of the Gateway (or Router) to be able
to communicate with systems on the WAN.
Enter the IP-address and then click on "Add" to enter the address to the list of Gateways.


Are you using a WAN and need to help your clients to locate the IP-addresses of servers
(like Web Servers) on the WAN?  Or do you intend to have clients connected to the Windows2000 server
via the new: "Active Directory" method?
Then you must configure the clients for use of a DNS-server.
Enter the name of your server and the IP-address and click on "Add" to enter the value on the list.





## 35


You can also configure the WINS server address


You need to activate the scope, (which you can do later with a right-click on the scope and selecting:
"Activate"/"Deactivate" :)



iut_srv




## 36





## Finished.

You still have to "Authorize" the DHCP-server:
select the server and either right-click or from the menu "Action" select "Authorize”:

iut_srv.iutsaida.edu.lb
## IUT-LAN
iut_srv.iut.edu.lb
iut_srv.iut.edu.lb




## 37
Workgroups and Domains
During installation, you must choose the type of network you want the computer to join. A computer
running Windows 2000 can join one of two types of networks: workgroup or domain.
Joining a Workgroup
When joining a workgroup, assign a workgroup name to the computer. The workgroup name assigned can
be the name of an existing workgroup or the name of a workgroup created during installation. Whether
assigning a new workgroup name or using an existing one, the computer appears as a member of that
workgroup when other computer users in the network browse for network resources.
A domain and a workgroup can share the same name. However, consider the following:
 The workgroup computers are not members of the domain and are not included in domain
administration.
 The workgroup computers appear with the domain computers in Windows 2000 Explorer.
Joining a Domain
During installation, the Windows 2000 Setup wizard provides access to join an existing domain. The wizard
stops for the DNS name of the domain.
Before a computer running Windows NT or Windows 2000 can join a domain, a computer account must be
created in or added to the domain database. Only users who have the Join A Computer To The Domain
permission can create a computer account. Members of the Administrators, Domain Administrators, or
Account Operators groups have this user right by default.
When joining a domain, create a computer account for that computer in advance, or create it during the
installation process by selecting the check box Create A Computer Account In The Domain. Next, supply a
user account and password that have the authority to add computer accounts in the domain. By default, this
must be an Administrator account.
At least one domain controller and one DNS server must be
online when installing a computer in the domain. If you
install Windows 2000 Server as a stand-alone server without
joining a domain, you can join a domain later by using the
Network Identification tab in the System Properties dialog
box, as shown this Figure.






## 38
## Windows 2000 User Accounts
A user account provides a user with the ability to log on to the domain to gain access to network resources
or to log on to a computer to gain access to resources on that computer. Each person who regularly uses the
network should have a user account.
Windows 2000 supports two types of user accounts: domain and local. With a domain user account, a user
can log on to the domain to gain access to network resources. With a local user account, a user can log on to
a specific computer to gain access to resources on that computer.
Windows 2000 also provides built-in user accounts, which are used to perform administrative tasks or to
gain access to network resources.
## Domain User Accounts
Domain user accounts allow users to log on to the domain and gain access to resources anywhere on the
network. The user provides his or her password and user name during the logon process. By using this
information, Windows 2000 authenticates the user and then builds an access token that contains information
about the user and security settings. The access token identifies the user to computers running Windows
2000 on which the user tries to gain access to resources. Windows 2000 provides the access token for the
duration of the logon session.
You create a domain user account in an organizational unit (OU) in a replica of the Active Directory store
(called the directory) on a domain controller. The domain controller replicates the new user account
information to all domain controllers in the domain.
After Windows 2000 replicates the new user account information, all the domain controllers in the domain
tree can authenticate the user during the logon process.
## Local User Accounts
Local user accounts allow users to log on to and gain access to resources on only the computer where you
create the local user account. When you create a local user account, Windows 2000 creates the account in
that computer's security database only. Windows 2000 does not replicate local user account information to
domain controllers. After the local user account is created, the computer uses its local security database to
authenticate the local user account, which allows the user to log on to that computer.
Built-In User Accounts
Windows 2000 automatically creates accounts called built-in accounts. Two commonly used built-in
accounts are Administrator and Guest. The operating system will not allow built-in accounts to be deleted or
the built-in Administrator account to be disabled. However, built-in accounts can be renamed.
## Administrator
Use the built-in Administrator account to manage the overall computer and domain configuration, such as
creating and modifying user accounts and groups, managing security policies, creating printers, and
assigning permissions and rights to user accounts to gain access to resources.





## 39
## Guest
Use the built-in Guest account to give occasional users the ability to log on and gain access to resources. For
example, an employee who needs access to resources for a short time can use the Guest account.
## Planning New User Accounts
You can streamline the process of creating user accounts by planning and organizing the information for the
user accounts. You should plan the following three areas:
 Naming conventions for user accounts
 Requirements for passwords
 Account options, such as logon hours, the computers from which users can log on, and account
expiration
## Naming Conventions
The naming convention establishes how users are identified in the domain. A consistent naming convention
will help you and your users remember user logon names and locate them in lists.
The following table summarizes several points to consider in determining a naming convention for your
organization:
## Consideration  Explanation
Unique user logon
names
User logon names for domain user accounts must be unique to the Directory. Domain user account
names must be unique within the OU where you create the domain user account. Local user
account names must be unique on the computer where you create the local user account.
20 characters
maximum
User logon names can contain up to 20 uppercase or lowercase characters; the field accepts more
than 20 characters, but Windows 2000 recognizes only the first 20.
Invalid characters  The following characters are invalid: " / \ [ ] : ; | = , + * ? < >
User logon names
are not case sensitive
You can use a combination of special and alphanumeric characters to help uniquely identify user
accounts. User logon names are not case sensitive, but Windows 2000 preserves the case.
Employees with
duplicate names
If two users are named John Doe, you can use the first name and the last initial and then add letters
from the last name to differentiate the duplicate names. In this example, one user account logon
name could be Johnd and the other Johndo. Another possibility would be to number each useR
logon name, for example, Johnd1 and Johnd2.
Type of employee  In some organizations, it is useful to identify temporary employees by their user account. For
example, to identify temporary employees, you can use a T and a dash in front of the user's logon
name: T-Johnd. Or you might use a parenthetical phrase, such as John Doe (Temp).
Service account
naming conventions
Many background services require user accounts in order to operate. Consider appending the name
of the user account with an abbreviated generic name such as svc for service or a service type name
such as exc for a background account used by Microsoft Exchange services.
## Password Requirements
To protect access to the domain or a computer, every user account should have a password. Consider the
following guidelines for passwords:
 Always assign a password for the Administrator account to prevent unauthorized access to the
account.




## 40
 Determine whether the administrator or the users will control passwords. You can assign unique
passwords for the user accounts and prevent users from changing them, or you can allow users to
enter their own passwords the first time they log on. In most cases, users should control their
passwords.
 Use passwords that are hard to guess. For example, avoid using passwords with an obvious
association, such as a family member's name.
 Passwords can be up to 128 characters; a minimum length of eight characters is recommended.
 Use both uppercase and lowercase letters, numerals, and valid nonalphanumeric characters. The
table above lists the invalid nonalphanumeric characters.
## Account Options
You should assess the hours when a user can log on to the network and the computers from which a user can
log on, and you should determine if temporary user accounts need to expire. To determine account options,
consider the following information.
## Logon Hours
Set logon hours to control when a user can log on to the domain. Restricting logon hours limits the hours
that users can explore the network. By default, Windows 2000 permits access for all hours on all days. You
might want to allow users to log on only during working hours. Setting logon hours reduces the amount of
time that the account is open to unauthorized access.
Computers from Which Users Can Log On
Determine the computers that users can log on from. By default, users can log on to the domain by using
any computer in the domain. For security, require users to log on to the domain only from their own
computers. This prevents users from gaining access to sensitive information stored on other computers.
## Account Expiration
Determine whether a user account should expire. If so, set an expiration date on the user account to ensure
that the account is disabled when the user should no longer have access to the network. As a good security
practice, you should set user accounts for temporary employees to expire when their contract ends.
## Creating User Accounts
You can create two types of user accounts: domain and local.
## Creating Domain User Accounts
Use the Active Directory Users And Computers snap-in to create a new domain user account. When you
create a domain user account, it is always created on the first available domain controller contacted by
MMC, and then the account is replicated to all domain controllers.
Active Directory Users And Computers Snap-In
The Active Directory Users And Computers snap-in allows you to create domain user accounts.




## 41

Figure: The Active Directory Users And Computers snap-in showing how to navigate to the New Object -
User dialog box
The following table describes the domain user account options:
## Option  Description
First Name  The user's first name. This or Last Name is required.
Last Name  The user's last name. This or First Name is required.
Full Name  The user's full name. Windows 2000 completes this option if you enter information in First Name
or Last Name. Windows 2000 displays this name in the OU where the user account is located in
the Directory.
User Logon Name  The user's unique logon name, based on your naming conventions. This is required and must be
unique within the directory.
## User Logon Name
(pre-Windows 2000)
The user's unique logon name used to log on from down-level clients, such as Windows NT 4.0 or
Windows NT 3.51. This is required and must be unique within the domain.
## Setting Password Requirements
When you are adding a new user account, you can enter a password for the user. In the New Object - User
dialog box, click Next to open a second New Object - User dialog box. This screen contains password
settings. In this dialog box, you set the password requirements for the domain user account. You do not have
to enter a password for the user. If you don't enter a password, the user will be able to log on to the domain
without a password.
The following table describes the password options:
## Option  Description
Password  The password used to authenticate the user. For greater security, you should always assign a password.
Notice that you do not see the password. It is represented as asterisks when you type it.




## 42
## Confirm
## Password
Confirm the password by typing it a second time to make sure you typed it correctly. This is required if
you assign a password.
## User Must
## Change Password
## At Next Logon
Select this check box if you want the user to change his or her password the first time he or she logs
on. This ensures that the user is the only person who knows the password.
## User Cannot
## Change Password
Select this check box if you have more than one person using the same domain user account (such as
Guest) or to maintain control over user account passwords. This feature is commonly used for
background service account password control.
## Password Never
## Expires
Select this check box if the password should never change, for example, for a domain user account that
will be used by a program or a Windows 2000 service. The Password Never Expires setting overrides
the User Must Change Password At Next Logon setting. If both check boxes are selected, Windows
2000 will automatically clear the User Must Change Password At Next Logon check box.
## Account Is
## Disabled
Select this check box to prevent use of this user account, for example, for a new employee who has not
yet started.

Always require new users to change their passwords the first time they log on. This will force users to use
passwords that only they know. For added security on networks, create random initial passwords for all new
user accounts by combining letters and numbers. Creating a random initial password will help keep the user
account secure.

## Administering User Accounts
Administering user accounts goes beyond creating user accounts for new users. It involves modifying user
accounts as well as setting up user profiles and home directories. This section explains how to perform each
of these tasks.
## Managing User Profiles
A user profile is a collection of folders and data that stores your current desktop environment and
application settings as well as personal data. A user profile also contains all the network connections that are
established when logging on to a computer, such as Start menu items and mapped drives to network servers.
User profiles maintain consistency in your desktop environment by providing the same desktop environment
you had the last time you logged on to the computer.
Windows 2000 creates a local user profile the first time you log on at a computer. After logging on for the
first time, Windows 2000 stores the user profile on that computer.
User profiles operate in the following manner:
 When you log on to a client computer running Windows 2000, you always receive your individual
desktop settings and connections, regardless of how many users share your computer.
 The first time you log on to a client computer running Windows 2000, Windows 2000 copies the
local Default User folder profile to the %systemdrive%\Documents and
Settings\<user_logon_name> folder (typically C:\Documents and Settings\<user_logon_name>),
where user_logon_name is your Windows 2000 user account name.
 If the computer where you are logging on was updated from Windows 95 or Windows 98 with
profiles enabled or from Windows NT to Windows 2000 Professional, the profile folder remains in
%systemroot%\profiles rather than being created in the Documents And Settings folder.
 A user profile folder contains many files and folders for storing user information. For example, the
My Documents folder provides a place to store personal files. My Documents is the default location




## 43
for the File Open and Save As application commands. By default, Windows 2000 creates a My
Documents icon on the desktop. This makes it easier to locate your personal documents.
 The simplest way to modify your user profile is by changing desktop settings, for example, when
you establish a new network connection or add a file to My Documents. Then when you log off,
Windows 2000 incorporates the changes into your profile. The next time you log on, the new
network connection and the file are present.
You should have users store their documents in My Documents rather than in home directories. Windows
2000 automatically sets up My Documents, and it is the default location for storing data for Microsoft
applications. Using folder redirection and offline folders, which you will learn about later, My Documents
can be set to a network location and made available to users whether or not they are connected to the
network.
## Roaming User Profiles
To support users who work at multiple computers, you can set up roaming user profiles (RUPs). A roaming
user profile is one that you set up on a network server so that the profile is available to you no matter where
you log on in the domain. When a user logs on, Windows 2000 copies the roaming user profile from the
network server to the client computer running Windows 2000 at which the user logs on. Consequently, the
user always receives his or her individual desktop settings and connections. This is in contrast to a local user
profile, which resides on one client computer only.
When a user logs on, Windows 2000 applies the roaming user profile settings to that computer. The first
time that a user logs on at a computer, Windows 2000 copies all documents to the local computer.
Thereafter, when the user logs on to the computer, Windows 2000 compares the locally stored user profile
files and the RUP files. It copies only the files that have changed since the last time the user logged on at the
computer. Since Windows 2000 only copies the files that have changed, the logon process is shorter.
When a user logs off, Windows 2000 copies changes that were made to the local copy of the RUP back to
the server where it is stored.
## Creating Customized Roaming User Profiles
You can also customize and assign a preconfigured RUP that you assign to all user accounts, as well as
make roaming user profiles read-only. You can create a customized RUP by configuring the desktop
environment for the user and then copying the customized profile to the user's RUP location.
You use customized RUPs for the following reasons:
 To provide users with the work environment they need to perform their jobs and to remove
connections and applications that the user does not require.
 To provide a standard desktop environment for multiple users with similar job responsibilities.
These users require the same network resources.
 To simplify troubleshooting. Technical support would know the exact baseline setup of the desktops
and could easily find a deviation or a problem.
You can customize local user profiles, but this is not recommended. Customizing local user profiles is
inefficient because they reside only on the client computer the user logs on to. Therefore, you would have to
customize the user profile at each client computer a user logs on to.
## Using Mandatory Profiles




## 44
A mandatory profile is a read-only RUP. When the user logs off, Windows 2000 does not save any changes
the user made during the session. The next time the user logs on, the profile is the same as the last time he or
she logged on.
You can assign one mandatory profile to multiple users who require the same desktop settings, such as bank
tellers. This means that by changing one profile, you change the desktop environment for several users.
A hidden file in the profile called Ntuser.dat contains that section of the Windows 2000 system settings that
applies to the individual user account and contains the user environment settings, such as desktop
appearance. This is the file you make read-only by changing its name to Ntuser.man.
Setting Up a Roaming User Profile
When you set up an RUP on a server, the next time that the user logs on to a computer in the domain,
Windows 2000 copies the local user profile to the RUP path on the server. When the user logs on thereafter,
the RUP copies the profile from the server to the computer.
You should set up RUPs on a file server that you frequently back up so that you have copies of the RUPs.
To improve logon performance for a busy network, place the RUP folders on a member server rather than
on a domain controller. Copying RUPs between the server and client computers can use a lot of system
resources, such as bandwidth and computer processing. If the profiles are on the domain controller, this can
delay the authentication of users by the domain controller.
To set up an RUP, you must create a shared folder on a server and use a path with the following format:
\\<server>\<share>. Use an intuitive name for the shared folder, such as Profiles. On the Profile tab in the
Properties dialog box for the user account, provide the path to the shared folder in the Profile Path box
## (\\<server>\<share>\<logon_name>).
You can type the variable %username% instead of the user's logon name. When you use this variable,
Windows 2000 automatically replaces the variable with the user account name for the RUP.
Assigning a Customized Roaming User Profile
You can customize an RUP and assign it to multiple users, who will then have the same settings and
connections when they log on. Before you can customize and assign an RUP, you must first create a user
profile template, which contains the customized desktop settings that you want the users to have. A template
is created by configuring a desktop exactly as you want it to appear for the users who will be assigned this
profile. No special tools are required to create this template.
After you have created your user profile template, log on as Administrator and copy the user profile
template to an RUP folder on the server. This folder must be accessible to all users who will be assigned this
profile. The Control Panel System application can be used to copy the profile template to a shared network
location, as shown in Figure below. Notice that the profile is assigned to the built-in Users group in the
domain.




## 45

Figure  Copying the Jane_Doe profile template to a subfolder (shared) of the \\server01\profiles share
To complete the process, assign the profile to the appropriate users by using the Active Directory Users And
Computers snap-in. After opening the snap-in, access the Profile tab in the Properties Of A User Account,
and assign a path to the profile in the Profile path text box.
Since changes to the template profile affect all users who are assigned the profile, you should make the
profile mandatory. To make the profile a mandatory (read-only) user profile, change the extension on the
Ntuser file in the profile folder on the server from .dat to .man.
The Ntuser.dat file is a hidden file. You must either use the attrib command line utility to remove the hidden
attribute or enable viewing of hidden files through Windows 2000 Explorer.

## Creating Home Folders
In addition to the My Documents folder, Windows 2000 provides you with the means to create a home
folder for the user. A home folder is an additional one that you can provide for users to store personal
documents, and for older applications, it is sometimes the default folder for saving documents. You can
store a home folder on a client computer or in a shared folder on a file server. Because a home folder is not
part of an RUP, its size does not affect network traffic during logon. You can locate all users' home folders
in a central location on a network server.
Storing all home folders on a file server provides the following advantages:
 Users can gain access to their home folders from any client computer on the network.
 Backing up and administering user documents is centralized.
 Home folders are accessible from a client computer running any Microsoft operating system
(including MS-DOS, Windows 95, Windows 98, and Windows 2000).
You should store home folders on an NT file system (NTFS) volume so that you can use NTFS permissions
to secure user documents. If you store home folders on a file allocation table (FAT) volume, you can restrict
home folder access only by using shared folder permissions.
To create a home folder on a network file server, you must perform the following three tasks:




## 46
 Creating and sharing a folder Create and share a folder in which to store all home folders on a
network server. The home folder for each user will reside below the shared folder.
 Changing the Full Control permission For the shared folder, remove the default permission Full
Control from the Everyone group and assign Full Control to the Users group. This ensures that only
users with domain user accounts can gain access to the shared folder.
 Providing the home folder path Provide the path to the user's home folder in the Home folder
section on the Profile tab of the Properties dialog box for the user account (Figure below). Since the
home folder is on a network server, click Connect and specify a drive letter to use to connect. As a
result, when the user logs on to the network, the driver letter you assign will appear in My
Computer. In the To text box, a UNC name appears in the form of
\\<server>\<share>\<user_logon_name>. You can use the %username% variable as the user's logon
name to automatically name and create each user's home folder the same as the user logon name.

Figure The Profile tab appearing in the properties of a
user account. Both a profile path and a network
accessible home folder path are specified
If you use %username% to name a folder on an NTFS
volume, the user and the built-in local Administrators
group is assigned the NTFS Full Control permission.
All other permissions are removed for the folder,
including those for the Everyone Special group.
You can further enhance the home folder feature by
redirecting the user's My Documents pointer to the
location of her or his home directory.

