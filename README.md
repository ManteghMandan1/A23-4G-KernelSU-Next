Kernel version: `4.19.325-Mantegh-Mandan`  
SELinux: Dynamic (follows ROM ramdisk — Enforcing or Permissive)  
KernelSU-Next: v3.5.0 (33808)  
SUSFS: v2.4.0 (root variant only)  
NoMount: v2.4.1 (built-in, root variant only)

### Kernel downloads

| Variant | File | SHA-256 | Notes |
|:--|:--|:--|:--|
| root — KernelSU-Next + SUSFS + NoMount | [Mantegh-Mandan-A23-4G-4.19.325-root.zip](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V2/Mantegh-Mandan-A23-4G-4.19.325-root.zip) | `8821af13d1ae86d0c58866b99a3e9cba294e4457040eddd2a7d41b44aa147350` | Rooted; SELinux follows ROM ramdisk |
| nonroot — Clean stock (no root) | [Mantegh-Mandan-A23-4G-4.19.325-nonroot.zip](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V2/Mantegh-Mandan-A23-4G-4.19.325-nonroot.zip) | `a327c086fc420597389d129da1a57165cde3044240dea428886f40c521107ae6` | No KSU, no NoMount; SELinux follows ROM ramdisk |

### Kernel images (root variant)

| File | SHA-256 | Notes |
|:--|:--|:--|
| [boot-root.img](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V2/boot-root.img) | `a0b5da733fe745b62c30b6cea19b1b0bbbba9c917de31fb5f81ae1436c5f8686` | Boot image; flash to `boot` partition |
| [dtbo-root.img](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V2/dtbo-root.img) | `1419eb09dc7d47a40ed23feb78abcb89bfcd6f07e44c8228c346e6a714676c83` | DTBO image; flash to `dtbo` partition |

### Other files

| File | SHA-256 |
|:--|:--|
| [KernelSU-Next Manager v3.5.0 (33808) APK](https://github.com/KernelSU-Next/KernelSU-Next/releases/download/v3.5.0/KernelSU_Next_v3.5.0_33808-release.apk) | `ae396d421dc4c27dfa4d3947cf78c4f3e38587fc65f52d2a7d0179c618354b50` |
| [SHA256SUMS.txt](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V2/SHA256SUMS.txt) | `1e3f9c8dc72275dcc6626c3ebf103e5131e473891ad8d2c49cf90b4b9971ad6b` |

## How to install

### Step 1 - Backup the boot partition

1. Copy the variant zip (e.g. `Mantegh-Mandan-A23-4G-4.19.325-root.zip`) to the phone.
2. Reboot to TWRP (Power + Volume Up).
3. Go to **Backup**, select **Boot** (and **DTBO** if you plan to flash `dtbo-root.img`), and swipe to back up.
4. Copy the backup folder to a PC or cloud storage.

### Step 2 - Flash the kernel

1. Reboot to TWRP.
2. Tap **Install**, select the variant zip (e.g. `Mantegh-Mandan-A23-4G-4.19.325-root.zip`), then swipe to confirm.
3. Read the output. If the device check fails, stop.
4. Tap **Reboot System**. The first boot can take a few minutes.

No data wipe is needed. The zip only replaces the kernel inside the `boot` partition.

Optional: to flash `boot-root.img` instead, use **Install** > **Install Image**, select `boot-root.img`, then pick the **Boot** partition. Flash `dtbo-root.img` only if you want the DTBO changes; back up `dtbo` first.

### Step 3 - Install KernelSU-Next Manager (root variant only)

1. Download and install [KernelSU_Next_v3.5.0_33808-release.apk](https://github.com/KernelSU-Next/KernelSU-Next/releases/download/v3.5.0/KernelSU_Next_v3.5.0_33808-release.apk).
2. Open the Manager. It should show **Working**.

## Credits

- Kernel fixes: [blxyzY/android_kernel_samsung_sm6225](https://github.com/blxyzY/android_kernel_samsung_sm6225)
- Root driver: [KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next)
- SUSFS: [simonpunk/susfs4ksu](https://gitlab.com/simonpunk/susfs4ksu)
- SUSFS v2.4.0 patch for Linux 4.19: [JackA1ltman/NonGKI_Kernel_Build_2nd](https://github.com/JackA1ltman/NonGKI_Kernel_Build_2nd)
- Non-GKI legacy SUSFS integration and manual hook fixes: [6078HITHEDAY/tb128fu-kernelsu-next-reference](https://github.com/6078HITHEDAY/tb128fu-kernelsu-next-reference)
- NoMount: [maxsteeel/nomount](https://github.com/maxsteeel/nomount)
- Flashable zip: [osm0sis/AnyKernel3](https://github.com/osm0sis/AnyKernel3)
