Kernel version: `4.19.325-Mantegh-Mandan`  
SELinux: Dynamic (follows ROM ramdisk — Enforcing or Permissive)  
KernelSU-Next: v3.5.0 (33808)  
SUSFS: v2.4.0 (root variant only)  
NoMount: v2.4.1 (built-in, root variant only)

### Kernel downloads

| Variant | File | SHA-256 | Notes |
|:--|:--|:--|:--|
| root — KernelSU-Next + SUSFS + NoMount | [Mantegh-Mandan-A23-4G-4.19.325-root.zip](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/Mantegh-Mandan-A23-4G-4.19.325-root.zip) | `f514bfb049ce07e2bc985b8a40c16a4f87b37f7cf39d3c165573fc39b7d9cab8` | Rooted; SELinux follows ROM ramdisk |
| nonroot — Clean stock (no root) | [Mantegh-Mandan-A23-4G-4.19.325-nonroot.zip](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/Mantegh-Mandan-A23-4G-4.19.325-nonroot.zip) | `5523900181818df8130a7c26747af88e545659cf9aebb38ef32271c6e042ee96` | No KSU, no NoMount; SELinux follows ROM ramdisk |

### Kernel images (root variant)

| File | SHA-256 | Notes |
|:--|:--|:--|
| [boot-root.img](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/boot-root.img) | `2f7973b5ab5e8487f6bc188686329907945bbd899afe7a15014f1ced2d4ec677` | Boot image; flash to `boot` partition |
| [dtbo-root.img](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/dtbo-root.img) | `629599346900de14836758f6648e33fde36e93c3a821ae1542c2d76bd88a459a` | DTBO image; flash to `dtbo` partition |

### Other files

| File | SHA-256 |
|:--|:--|
| [KernelSU-Next Manager v3.5.0 (33808) APK](https://github.com/KernelSU-Next/KernelSU-Next/releases/download/v3.5.0/KernelSU_Next_v3.5.0_33808-release.apk) | `ae396d421dc4c27dfa4d3947cf78c4f3e38587fc65f52d2a7d0179c618354b50` |
| [SHA256SUMS.txt](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/SHA256SUMS.txt) | `2327c35082dcedc7e167e834f5d1232a62b8e24fe2e96d3caa24a2d24ac6cc99` |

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
