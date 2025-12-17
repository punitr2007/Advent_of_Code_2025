# Unhandled exception: C++ exception(object = 0x02d8f950, type = 0x1010d904) in 32-bit code (0x7b012866).
# Register dump:
#  CS:0023 SS:002b DS:002b ES:002b FS:006b GS:0063
#  EIP:7b012866 ESP:02d8f884 EBP:02d8f8f8 EFLAGS:00000246(   - --  I  Z- -P- )
#  EAX:02d8f890 EBX:02d8f950 ECX:00000008 EDX:02d8f92c
#  ESI:e06d7363 EDI:1010d904
# Stack dump:
# 0x02d8f884:  00000000 00000000 01a372a0 e06d7363
# 0x02d8f894:  00000001 00000000 7b012866 00000003
# 0x02d8f8a4:  19930520 02d8f950 1010d904 02d8f900
# 0x02d8f8b4:  100b7b87 00000000 02d8f90c 10060866
# 0x02d8f8c4:  75e4199e 02d8f978 02d8f950 01a365b0
# 0x02d8f8d4:  80040154 02d8f8fc 10005da0 02d8f950
# Backtrace:
# =>0 0x7b012866 RaiseException+0x51(code=<couldn't compute location>, flags=<couldn't compute location>, count=<couldn't compute location>, args=<couldn't compute location>) [Z:\home\punit\Downloads\dlls\kernelbase\debug.c:302] in kernelbase (0x02d8f8f8)
#   1 0x10089a6c in msi5bbf.tmp (+0x89a6c) (0x02d8f938)
#   2 0x100610f0 in msi5bbf.tmp (+0x610f0) (0x02d8f964)
#   3 0x10062017 in msi5bbf.tmp (+0x62017) (0x02d8f9a0)
#   4 0x10061603 in msi5bbf.tmp (+0x61603) (0x02d8f9e8)
#   5 0x1006157b in msi5bbf.tmp (+0x6157b) (0x02d8fa18)
#   6 0x10061957 in msi5bbf.tmp (+0x61957) (0x02d8fa78)
#   7 0x6e3ea05c in msi (+0x2a05c) (0x02d8fa88)
#   8 0x6e3ec905 __wine_msi_call_dll_function+0x605(client_pid=<couldn't compute location>, guid=<couldn't compute location>) [Z:\home\punit\Downloads\dlls\msi\custom.c:562] in msi (0x02d8fee8)
#   9 0x00401fb3 custom_action_thread+0x63(arg=<couldn't compute location>) [Z:\home\punit\Downloads\programs\msiexec\msiexec.c:393] in msiexec (0x02d8ff28)
#   10 0x7b6293e0 in kernel32 (+0x293e0) (0x02d8ff48)
#   11 0x7bc5ca07 in ntdll (+0x5ca07) (0x02d8ff5c)
#   12 0x7bc5d228 in ntdll (+0x5d228) (0x02d8ffec)
# 0x7b012866 RaiseException+0x51 [Z:\home\punit\Downloads\dlls\kernelbase\debug.c:302] in kernelbase: subl	$4,%esp
# Unable to access file 'Z:\home\punit\Downloads\dlls\kernelbase\debug.c'
# Modules:
# Module	Address			Debug info	Name (111 modules)
# PE	00400000-0043d000	Dwarf-4         msiexec
# PE	00af0000-00dc0000	Deferred        crypt32
# PE	00dc0000-0124c000	Deferred        ole32
# PE	01250000-0146f000	Deferred        rpcrt4
# PE	01dd0000-01e56000	Deferred        winex11
# PE	10000000-10123000	Export          msi5bbf.tmp
# PE	61600000-61634000	Deferred        mspatcha
# PE	61c40000-61c65000	Deferred        userenv
# PE	62500000-628ff000	Deferred        oleaut32
# PE	63080000-630aa000	Deferred        zlib1
# PE	63880000-63923000	Deferred        wintrust
# PE	64180000-64222000	Deferred        winspool
# PE	643c0000-6444c000	Deferred        ws2_32
# PE	646c0000-64746000	Deferred        iphlpapi
# PE	64a80000-64ad8000	Deferred        win32u
# PE	65680000-65900000	Deferred        msvcrt
# PE	66080000-66180000	Deferred        shlwapi
# PE	66480000-664b3000	Deferred        imagehlp
# PE	66640000-6665c000	Deferred        version
# PE	667c0000-66809000	Deferred        shcore
# PE	66fc0000-66fe4000	Deferred        compstui
# PE	67500000-67552000	Deferred        imm32
# PE	67bc0000-6805d000	Deferred        comctl32
# PE	68100000-6813d000	Deferred        sxs
# PE	684c0000-68610000	Deferred        combase
# PE	68880000-68d46000	Deferred        user32
# PE	68e40000-68ec3000	Deferred        netapi32
# PE	69040000-69285000	Deferred        comdlg32
# PE	69840000-69938000	Deferred        advapi32
# PE	6aac0000-6ada1000	Deferred        ucrtbase
# PE	6ba40000-6ba7a000	Deferred        odbccp32
# PE	6bbc0000-6bc59000	Deferred        sechost
# PE	6c100000-6c2a5000	Deferred        wininet
# PE	6da80000-6dc9c000	Deferred        gdi32
# PE	6e000000-6e050000	Deferred        cabinet
# PE	6e200000-6e245000	Deferred        bcrypt
# PE	6e3c0000-6e8a8000	Dwarf-4         msi
# PE	6ecc0000-6ed00000	Deferred        dnsapi
# PE	6f6c0000-6f6dd000	Deferred        nsi
# PE	70000000-70249000	Deferred        dbghelp
# PE	70380000-7060f000	Deferred        urlmon
# PE	70d80000-70e23000	Deferred        uxtheme
# PE	712c0000-71318000	Deferred        mpr
# PE	71400000-720aa000	Deferred        shell32
# PE	7b000000-7b51b000	Dwarf-4         kernelbase
# PE	7b600000-7b756000	Dwarf-4         kernel32
# PE	7bc00000-7beba000	Dwarf-4         ntdll
# ELF	7d000000-7d005000	Deferred        <wine-loader>
# ELF	7de69000-7de90000	Deferred        libgcc_s.so.1
# ELF	7de90000-7deba000	Deferred        libgpg-error.so.0
# ELF	7deba000-7dee0000	Deferred        liblz4.so.1
# ELF	7dee0000-7df98000	Deferred        libzstd.so.1
# ELF	7df98000-7dfce000	Deferred        liblzma.so.5
# ELF	7dfce000-7e0d9000	Deferred        libgcrypt.so.20
# ELF	7e0d9000-7e0e6000	Deferred        libcap.so.2
# ELF	7e0e6000-7e1bc000	Deferred        libsystemd.so.0
# ELF	7e1bc000-7e1ce000	Deferred        libresolv.so.2
# ELF	7e1ce000-7e1d5000	Deferred        libkeyutils.so.1
# ELF	7e1d5000-7e236000	Deferred        libdbus-1.so.3
# ELF	7e236000-7e246000	Deferred        libkrb5support.so.0
# ELF	7e246000-7e24b000	Deferred        libcom_err.so.2
# ELF	7e24b000-7e27b000	Deferred        libk5crypto.so.3
# ELF	7e27b000-7e359000	Deferred        libkrb5.so.3
# ELF	7e359000-7e400000	Deferred        libcups.so.2
# ELF	7e504000-7e51a000	Deferred        libavahi-client.so.3
# ELF	7e51a000-7e52a000	Deferred        libavahi-common.so.3
# ELF	7e52a000-7e584000	Deferred        libgssapi_krb5.so.2
# ELF	7e59e000-7e5a4000	Deferred        winspool.so
# ELF	7e5a4000-7e632000	Deferred        libgmp.so.10
# ELF	7e632000-7e67c000	Deferred        libhogweed.so.6
# ELF	7e67c000-7e6cb000	Deferred        libnettle.so.8
# ELF	7e6cb000-7e6e1000	Deferred        libtasn1.so.6
# ELF	7e6e1000-7e896000	Deferred        libunistring.so.2
# ELF	7e896000-7e8c9000	Deferred        libidn2.so.0
# ELF	7e8c9000-7ea1f000	Deferred        libp11-kit.so.0
# ELF	7ea1f000-7ec66000	Deferred        libgnutls.so.30
# ELF	7ec6a000-7ec6f000	Deferred        netapi32.so
# ELF	7ec6f000-7ec74000	Deferred        dnsapi.so
# ELF	7ec74000-7ec7a000	Deferred        ws2_32.so
# ELF	7ec7a000-7ec80000	Deferred        crypt32.so
# ELF	7ee4b000-7ee53000	Deferred        libxfixes.so.3
# ELF	7eea7000-7eebc000	Deferred        libxi.so.6
# ELF	7f0af000-7f0bc000	Deferred        libxcursor.so.1
# ELF	7f0bc000-7f0c1000	Deferred        libxcomposite.so.1
# ELF	7f0c1000-7f0d0000	Deferred        libxrandr.so.2
# ELF	7f0d0000-7f0de000	Deferred        libxrender.so.1
# ELF	7f0de000-7f0e5000	Deferred        libxxf86vm.so.1
# ELF	7f0e5000-7f0ea000	Deferred        libxinerama.so.1
# ELF	7f0ea000-7f0f9000	Deferred        libmd.so.0
# ELF	7f0f9000-7f110000	Deferred        libbsd.so.0
# ELF	7f110000-7f117000	Deferred        libxdmcp.so.6
# ELF	7f117000-7f11c000	Deferred        libxau.so.6
# ELF	7f11c000-7f14a000	Deferred        libxcb.so.1
# ELF	7f14a000-7f29c000	Deferred        libx11.so.6
# ELF	7f29c000-7f2b2000	Deferred        libxext.so.6
# ELF	7f2b6000-7f2c0000	Deferred        libffi.so.8
# ELF	7f2c0000-7f2cc000	Deferred        bcrypt.so
# ELF	7f2cc000-7f357000	Deferred        winex11.so
# ELF	7f708000-7f734000	Deferred        libexpat.so.1
# ELF	7f734000-7f787000	Deferred        libfontconfig.so.1
# ELF	7f787000-7f7aa000	Deferred        libbrotlicommon.so.1
# ELF	7f7aa000-7f7e7000	Deferred        libpng16.so.16
# ELF	7f7e7000-7f804000	Deferred        libz.so.1
# ELF	7f804000-7f8d3000	Deferred        libfreetype.so.6
# ELF	7f8d3000-7f9d8000	Deferred        libm.so.6
# ELF	7f9f2000-7fb66000	Deferred        win32u.so
# ELF	f7c6e000-f7d1c000	Deferred        ntdll.so
# ELF	f7d1c000-f7f44000	Deferred        libc.so.6
# ELF	f7f4b000-f7f59000	Deferred        libbrotlidec.so.1
# ELF	f7f59000-f7f5e000	Dwarf           libwine.so.1
# ELF	f7f66000-f7f9b000	Deferred        ld-linux.so.2
# Threads:
# process  tid      prio    name (all IDs are in hex)
# 00000020 start.exe
# 	00000024    0     
# 00000038 services.exe
# 	0000003c    0     
# 	00000040    0     wine_rpcrt4_server
# 	0000004c    0     wine_rpcrt4_io
# 	00000050    0     wine_threadpool_worker
# 	00000070    0     wine_rpcrt4_io
# 	00000090    0     wine_rpcrt4_io
# 	000000a8    0     wine_rpcrt4_io
# 	000000ac    0     wine_threadpool_worker
# 	000000f8    0     wine_rpcrt4_io
# 00000044 winedevice.exe
# 	00000048    0     
# 	00000054    0     
# 	00000058    0     wine_sechost_service
# 	0000005c    0     
# 	00000060    0     
# 	00000064    0     
# 	000000c4    0     
# 00000068 winedevice.exe
# 	0000006c    0     
# 	00000074    0     
# 	00000078    0     wine_sechost_service
# 	0000007c    0     
# 	00000080    0     
# 	00000084    0     
# 	000000b4    0     
# 	000000bc    0     
# 00000088 plugplay.exe
# 	0000008c    0     
# 	00000094    0     
# 	00000098    0     wine_sechost_service
# 	0000009c    0     wine_rpcrt4_server
# 	000000c0    0     wine_rpcrt4_io
# 	000000c8    0     wine_threadpool_worker
# 000000a0 svchost.exe
# 	000000a4    0     
# 	000000b0    0     
# 	000000b8    0     wine_sechost_service
# 000000cc explorer.exe
# 	000000d0    0     
# 	000000dc    0     
# 	000000e0    0     wine_rpcrt4_server
# 000000d4 conhost.exe
# 	000000d8    0     
# 000000e8 rpcss.exe
# 	000000ec    0     
# 	000000fc    0     
# 	00000100    0     wine_sechost_service
# 	00000104    0     wine_rpcrt4_server
# 	00000108    0     wine_rpcrt4_server
# 	0000010c    0     wine_rpcrt4_io
# 	00000110    0     wine_threadpool_worker
# 000000f0 msiexec.exe
# 	000000f4    0     
# 	00000114    0     wine_rpcrt4_server
# 	00000128    0     wine_rpcrt4_io
# 	0000012c    0     wine_threadpool_worker
# 	00000130    0     
# 00000118 (D) C:\windows\syswow64\msiexec.exe
# 	0000011c    0     
# 	00000134    0 <== 
# 	00000140    0     
# System information:
#     Wine build: wine-8.0 (Debian 8.0~repack-4)
#     Platform: i386 (WOW64)
#     Version: Windows 10
#     Host system: Linux
#     Host version: 6.1.0-40-amd64

"""Bouncing DVD Logo, by Al Sweigart al@inventwithpython.com
A bouncing DVD logo animation. You have to be "of a certain age" to
appreciate this. Press Ctrl-C to stop.

NOTE: Do not resize the terminal window while this program is running.
View this code at https://nostarch.com/big-book-small-python-projects
Tags: short, artistic, bext
"""

import sys, random, time

try:
    import bext
except ImportError:
    print('This program requires the bext module, which you')
    print('can install by following the instructions at')
    print('https://pypi.org/project/Bext/')
    sys.exit()

# Set up the constants:
WIDTH, HEIGHT = bext.size()
# We can't print to the last column on Windows without it adding a newline automatically
WIDTH -= 1

NUMBER_OF_LOGOS = 5  # Try changing this to 1 or 100.
PAUSE_AMOUNT = 0.2   # Try changing this to 1.0 or 0.0.
# Try changing this list to fewer colors:
COLORS = ['red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'white']

UP_RIGHT = 'ur'
UP_LEFT = 'ul'
DOWN_RIGHT = 'dr'
DOWN_LEFT = 'dl'
DIRECTIONS = (UP_RIGHT, UP_LEFT, DOWN_RIGHT, DOWN_LEFT)

# Key names for logo dictionaries:
COLOR = 'color'
X = 'x'
Y = 'y'
DIR = 'direction'


def main():
    bext.clear()

    # Generate some logos.
    logos = []
    for i in range(NUMBER_OF_LOGOS):
        logos.append({
            COLOR: random.choice(COLORS),
            X: random.randint(1, WIDTH - 4),
            Y: random.randint(1, HEIGHT - 4),
            DIR: random.choice(DIRECTIONS)
        })
        if logos[-1][X] % 2 == 1:
            # Make sure X is even so it can hit the corner.
            logos[-1][X] -= 1

    cornerBounces = 0  # Count how many times a logo hits a corner.

    while True:  # Main program loop.
        for logo in logos:  # Handle each logo in the logos list.
            # Erase the logo's current location:
            bext.goto(logo[X], logo[Y])
            print('   ', end='')  # Erase previous logo position.

            originalDirection = logo[DIR]

            # See if the logo bounces off the corners:
            if logo[X] == 0 and logo[Y] == 0:
                logo[DIR] = DOWN_RIGHT
                cornerBounces += 1
            elif logo[X] == 0 and logo[Y] == HEIGHT - 1:
                logo[DIR] = UP_RIGHT
                cornerBounces += 1
            elif logo[X] == WIDTH - 3 and logo[Y] == 0:
                logo[DIR] = DOWN_LEFT
                cornerBounces += 1
            elif logo[X] == WIDTH - 3 and logo[Y] == HEIGHT - 1:
                logo[DIR] = UP_LEFT
                cornerBounces += 1

            # See if the logo bounces off the left edge:
            elif logo[X] == 0 and logo[DIR] == UP_LEFT:
                logo[DIR] = UP_RIGHT
            elif logo[X] == 0 and logo[DIR] == DOWN_LEFT:
                logo[DIR] = DOWN_RIGHT

            # See if the logo bounces off the right edge:
            elif logo[X] == WIDTH - 3 and logo[DIR] == UP_RIGHT:
                logo[DIR] = UP_LEFT
            elif logo[X] == WIDTH - 3 and logo[DIR] == DOWN_RIGHT:
                logo[DIR] = DOWN_LEFT

            # See if the logo bounces off the top edge:
            elif logo[Y] == 0 and logo[DIR] == UP_LEFT:
                logo[DIR] = DOWN_LEFT
            elif logo[Y] == 0 and logo[DIR] == UP_RIGHT:
                logo[DIR] = DOWN_RIGHT

            # See if the logo bounces off the bottom edge:
            elif logo[Y] == HEIGHT - 1 and logo[DIR] == DOWN_LEFT:
                logo[DIR] = UP_LEFT
            elif logo[Y] == HEIGHT - 1 and logo[DIR] == DOWN_RIGHT:
                logo[DIR] = UP_RIGHT

            if logo[DIR] != originalDirection:
                # Change color when the logo bounces:
                logo[COLOR] = random.choice(COLORS)

            # Move the logo. (X moves by 2 because the terminal characters
            # are twice as tall as they are wide.)
            if logo[DIR] == UP_RIGHT:
                logo[X] += 2
                logo[Y] -= 1
            elif logo[DIR] == UP_LEFT:
                logo[X] -= 2
                logo[Y] -= 1
            elif logo[DIR] == DOWN_RIGHT:
                logo[X] += 2
                logo[Y] += 1
            elif logo[DIR] == DOWN_LEFT:
                logo[X] -= 2
                logo[Y] += 1

        # Display number of corner bounces:
        bext.goto(5, 0)
        bext.fg('white')
        print('Corner bounces:', cornerBounces, end='')

        for logo in logos:
            # Draw the logos at their new location:
            bext.goto(logo[X], logo[Y])
            bext.fg(logo[COLOR])
            print('DVD', end='')

        bext.goto(0, 0)
        sys.stdout.flush()  # Required for bext-using programs.
        time.sleep(PAUSE_AMOUNT)


# If this program was run (instead of imported), run the animation:
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print()
        print('Bouncing DVD Logo, by Al Sweigart')
        sys.exit()






























