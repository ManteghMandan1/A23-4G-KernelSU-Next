Kernel version: `4.19.325-Mantegh-Mandan`  
SELinux: Dynamic (follows ROM ramdisk — Enforcing or Permissive)  
NoMount: v2.4.1 (built-in, root variant only)

### Kernel downloads

| Variant | File | SHA-256 | Notes |
|:--|:--|:--|:--|
| root — KernelSU-Next + SUSFS + NoMount | [Mantegh-Mandan-A23-4G-4.19.325-root.zip](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/Mantegh-Mandan-A23-4G-4.19.325-root.zip) | `5026730f81b7837d0709c0cfe1f485331ba5ce3a8b6cc0e3d98dc3728f3d0a8a` | Rooted; SELinux follows ROM ramdisk |
| nonroot — Clean stock (no root) | [Mantegh-Mandan-A23-4G-4.19.325-nonroot.zip](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/Mantegh-Mandan-A23-4G-4.19.325-nonroot.zip) | `465013b1051f37ff18c8d3db02f8f67b698fc4b246f0389e1c117f8cc6b98cbe` | No KSU, no NoMount; SELinux follows ROM ramdisk |

### Kernel images (root variant)

| File | SHA-256 | Notes |
|:--|:--|:--|
| [boot-root.img](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/boot-root.img) | `9e579c008cfa9bf75c5485263937abcf6a1de8fc2a16bf3d0bfaddec6c19e895` | Boot image; flash to `boot` partition |
| [dtbo-root.img](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/dtbo-root.img) | `e7b2d7db92ec64d85a75eb9b90ec61a8ca47d5ff4f292d97d8c54fc8d60cfbf7` | DTBO image; flash to `dtbo` partition |

### Other files

| File | SHA-256 |
|:--|:--|
| [KernelSU-Next Manager v3.4.2 (33355) APK](https://github.com/KernelSU-Next/KernelSU-Next/releases/download/v3.4.2/KernelSU_Next_v3.4.2_33355-release.apk) | `774a5511f7034a4930e881114e202319cbdc34c5aaaa5c7c6b6d2902364e4c58` |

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

1. Download and install [KernelSU_Next_v3.4.2_33355-release.apk](https://github.com/KernelSU-Next/KKernelSU-Next/releases/download/v3.4.2/KernelSU_Next_v3.4.2_33355-release.apk).
2. Open the Manager. It should show **Working**.

## Credits

- Kernel fixes: [blxyzY/android_kernel_samsung_sm6225](https://github.com/blxyzY/android_kernel_samsung_sm6225)
- Root driver: [KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next)
- SUSFS: [simonpunk/susfs4ksu](https://gitlab.com/simonpunk/susfs4ksu)
- SUSFS v2.4.0 patch for Linux 4.19: [JackA1ltman/NonGKI_Kernel_Build_2nd](https://github.com/JackA1ltman/NonGKI_Kernel_Build_2nd)
- Non-GKI legacy SUSFS integration and manual hook fixes: [6078HITHEDAY/tb128fu-kernelsu-next-reference](https://github.com/6078HITHEDAY/tb128fu-kernelsu-next-reference)
- NoMount: [maxsteeel/nomount](https://github.com/maxsteeel/nomount)
- Flashable zip: [osm0sis/AnyKernel3](https://github.com/osm0sis/AnyKernel3)
