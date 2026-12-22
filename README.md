## Download

This build is for OEM GSIs (ColorOS, Realme UI, etc.). SELinux is permissive.

| File | SHA-256 |
|:--|:--|
| [Mantegh-Mandan-A23-4G-4.19.325.zip](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/Mantegh-Mandan-A23-4G-4.19.325.zip) - flashable kernel zip (TWRP) | `b5cbb14a330b642fb7e710634320244c560110edb598a63e45a55f74e5f2cf05` |
| [boot.img](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/boot.img) - optional | `418ca9b82494ca76422457e9426f85e878eeac5e6a169ab02ee27415390d55bd` |
| [dtbo.img](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/dtbo.img) - optional | `b17488c511a3de1427797c867484ae32299bdb4fb3401718ea7fdc274b86a672` |
| [SHA256SUMS.txt](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/download/V1/SHA256SUMS.txt) | - |
| [Release page](https://github.com/ManteghMandan1/A23-4G-KernelSU-Next/releases/tag/V1) | - |
| [KernelSU-Next Manager v3.4.2 (33355) APK](https://github.com/KernelSU-Next/KernelSU-Next/releases/download/v3.4.2/KernelSU_Next_v3.4.2_33355-release.apk) | `774a5511f7034a4930e881114e202319cbdc34c5aaaa5c7c6b6d2902364e4c58` |

## How to install

### Step 1 - Backup the boot partition

1. Copy `Mantegh-Mandan-A23-4G-4.19.325.zip` to the phone.
2. Reboot to TWRP (Power + Volume Up).
3. Go to **Backup**, select **Boot** (and **DTBO** if you plan to flash `dtbo.img`), and swipe to back up.
4. Copy the backup folder to a PC or cloud storage.

### Step 2 - Flash the kernel

1. Reboot to TWRP.
2. Tap **Install**, select `Mantegh-Mandan-A23-4G-4.19.325.zip`, then swipe to confirm.
3. Read the output. If the device check fails, stop.
4. Tap **Reboot System**. The first boot can take a few minutes.

No data wipe is needed. The zip only replaces the kernel inside the `boot` partition.

Optional: to flash `boot.img` instead, use **Install** > **Install Image**, select `boot.img`, then pick the **Boot** partition. Flash `dtbo.img` only if you want the DTBO changes; back up `dtbo` first.

### Step 3 - Install KernelSU-Next Manager

1. Download and install [KernelSU_Next_v3.4.2_33355-release.apk](https://github.com/KernelSU-Next/KernelSU-Next/releases/download/v3.4.2/KernelSU_Next_v3.4.2_33355-release.apk).
2. Open the Manager. It should show **Working**.

## Credits

- Kernel source: [blxyzY/android_kernel_samsung_sm6225](https://github.com/blxyzY/android_kernel_samsung_sm6225)
- Root driver: [KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next)
- SUSFS: [simonpunk/susfs4ksu](https://gitlab.com/simonpunk/susfs4ksu)
- SUSFS v2.4.0 patch for Linux 4.19: [JackA1ltman/NonGKI_Kernel_Build_2nd](https://github.com/JackA1ltman/NonGKI_Kernel_Build_2nd)
- Non-GKI legacy SUSFS integration and manual hook fixes: [6078HITHEDAY/tb128fu-kernelsu-next-reference](https://github.com/6078HITHEDAY/tb128fu-kernelsu-next-reference)
- NoMount: [maxsteeel/nomount](https://github.com/maxsteeel/nomount)
- Flashable zip: [osm0sis/AnyKernel3](https://github.com/osm0sis/AnyKernel3)
