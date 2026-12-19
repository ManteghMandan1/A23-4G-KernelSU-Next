# Mantegh-Mandan Kernel

A kernel for A23-based devices.

## Download

| File | SHA-256 |
|:--|:--|
| [Mantegh-Mandan-A23-4G-4.19.325.zip](https://github.com/ManteghMandan1/A23-4G-Kernel-KernelSU-Next/releases/download/Mantegh-Mandan-a23-4.19.325-KernelSU-Next/Mantegh-Mandan-A23-4G-4.19.325.zip) - flashable kernel zip (TWRP) | `3fa57e67cc25961adcce84ece9f1619418f4cd5e3d216261bac38dd224db7b7a` |
| [boot.img](https://github.com/ManteghMandan1/A23-4G-Kernel-KernelSU-Next/releases/download/Mantegh-Mandan-a23-4.19.325-KernelSU-Next/boot.img) - optional | `ada903add1f4453f4d9cf3f3214adc0c1ef015e29e10c662d00f9f8ba87a0975` |
| [dtbo.img](https://github.com/ManteghMandan1/A23-4G-Kernel-KernelSU-Next/releases/download/Mantegh-Mandan-a23-4.19.325-KernelSU-Next/dtbo.img) - optional | `10e10b9606973e14638575f65343ade447900f99253385c7be5d6703084112ae` |
| [SHA256SUMS.txt](https://github.com/ManteghMandan1/A23-4G-Kernel-KernelSU-Next/releases/download/Mantegh-Mandan-a23-4.19.325-KernelSU-Next/SHA256SUMS.txt) | - |
| [Release page](https://github.com/ManteghMandan1/A23-4G-Kernel-KernelSU-Next/releases/tag/Mantegh-Mandan-a23-4.19.325-KernelSU-Next) | - |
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

```sh
adb install -r KernelSU_Next_v3.4.2_33355-release.apk
```

## Credits

- Kernel source: [blxyzY/android_kernel_samsung_sm6225](https://github.com/blxyzY/android_kernel_samsung_sm6225)
- Root driver: [KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next)
- SUSFS: [simonpunk/susfs4ksu](https://gitlab.com/simonpunk/susfs4ksu)
- Non-GKI legacy SUSFS integration and manual hook fixes: [6078HITHEDAY/tb128fu-kernelsu-next-reference](https://github.com/6078HITHEDAY/tb128fu-kernelsu-next-reference)
- Flashable zip: [osm0sis/AnyKernel3](https://github.com/osm0sis/AnyKernel3)
