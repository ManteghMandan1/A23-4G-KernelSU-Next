#include <linux/compiler.h>
#include <linux/version.h>
#ifdef CONFIG_KSU_SUSFS
#include <linux/susfs_def.h>
#endif
#if LINUX_VERSION_CODE >= KERNEL_VERSION(4, 11, 0)
#include <linux/sched/signal.h>
#endif
#include <linux/slab.h>
#include <linux/task_work.h>
#include <linux/thread_info.h>
#include <linux/workqueue.h>
#include <linux/jiffies.h>
#include <linux/seccomp.h>
#include <linux/printk.h>
#include <linux/sched.h>
#include <linux/string.h>
#include <linux/types.h>
#include <linux/uaccess.h>
#include <linux/uidgid.h>
#include <linux/kernel.h>

#include "policy/app_profile.h"
#include "policy/allowlist.h"
#include "policy/app_profile.h"
#include "hook/setuid_hook.h"
#include "klog.h" // IWYU pragma: keep
#include "ksu.h"
#include "manager/manager_identity.h"
#include "manager/throne_tracker.h"
#include "infra/seccomp_cache.h"
#include "supercall/supercall.h"
#include "hook/hook_manager.h"
#include "feature/kernel_umount.h"
#include "compat/kernel_compat.h"

#ifdef CONFIG_KSU_SUSFS
extern struct work_struct susfs_extra_works;

static inline void ksu_handle_extra_susfs_work(void)
{
	if (!work_pending(&susfs_extra_works))
		schedule_work(&susfs_extra_works);
}
#endif

/*
 * Fallback for the case where on_post_fs_data() never runs or the
 * packages.list observer misses the file. Retry the Manager search when
 * zygote spawns an app, with exponential backoff (seconds): 5, 15, 30,
 * 60, 60, 60. Stop after these attempts in one boot.
 */
static const unsigned long ksu_throne_retry_delays[] = { 5, 15, 30, 60, 60, 60 };
static unsigned int ksu_throne_retry_count;
static unsigned long ksu_throne_next_retry;

static void ksu_throne_retry_work_fn(struct work_struct *work)
{
	if (!ksu_is_manager_appid_valid())
		track_throne(false);
}

static DECLARE_WORK(ksu_throne_retry_work, ksu_throne_retry_work_fn);

int ksu_handle_setresuid(uid_t old_uid, uid_t new_uid)
{
    // we rely on the fact that zygote always call setresuid(3) with same uids

#ifdef CONFIG_KSU_DEBUG
    pr_info("handle_setresuid from %d to %d\n", old_uid, new_uid);
#endif

    if (unlikely(!ksu_is_manager_appid_valid())) {
        if (ksu_throne_retry_count < ARRAY_SIZE(ksu_throne_retry_delays) &&
            time_after_eq(jiffies, ksu_throne_next_retry)) {
            ksu_throne_next_retry = jiffies +
                ksu_throne_retry_delays[ksu_throne_retry_count] * HZ;
            ksu_throne_retry_count++;
            schedule_work(&ksu_throne_retry_work);
        }
    } else if (ksu_throne_retry_count) {
        ksu_throne_retry_count = 0;
        ksu_throne_next_retry = 0;
    }

    if (unlikely(is_uid_manager(new_uid))) {
	ksu_debug_log("setuid: manager match uid=%d", new_uid);

#if LINUX_VERSION_CODE >= KERNEL_VERSION(5, 10, 0)
        if (current->seccomp.mode == SECCOMP_MODE_FILTER && current->seccomp.filter) {
            ksu_seccomp_allow_cache(current->seccomp.filter, __NR_reboot);
        }
#else
		disable_seccomp();
#endif

#ifdef KSU_KPROBES_HOOK
        ksu_set_task_tracepoint_flag(current);
#endif

        pr_info("install fd for manager: %d\n", new_uid);
        ksu_install_fd();
        ksu_debug_log("setuid: fd installed for uid=%d", new_uid);
        return 0;
    }

#ifdef CONFIG_KSU_SUSFS
    if (unlikely(new_uid == WEBVIEW_ZYGOTE_UID))
        return 0;

    if (likely(is_appuid(new_uid) && ksu_uid_should_umount(new_uid)))
        goto do_umount;
#endif

    if (ksu_is_allow_uid_for_current(new_uid)) {
#if LINUX_VERSION_CODE >= KERNEL_VERSION(5, 10, 0)
        if (current->seccomp.mode == SECCOMP_MODE_FILTER && current->seccomp.filter) {
            ksu_seccomp_allow_cache(current->seccomp.filter, __NR_reboot);
        }
#else
		disable_seccomp();
#endif

#ifdef KSU_KPROBES_HOOK
		ksu_set_task_tracepoint_flag(current);
#endif
	} else {
#ifdef KSU_KPROBES_HOOK
		ksu_clear_task_tracepoint_flag_if_needed(current);
#endif
    }

#ifndef CONFIG_KSU_SUSFS
    // Handle kernel umount
    ksu_handle_umount(old_uid, new_uid);
#else
    return 0;

do_umount:
    ksu_handle_umount(old_uid, new_uid);
    ksu_handle_extra_susfs_work();
    susfs_set_current_proc_umounted();
#endif

    return 0;
}

void __init ksu_setuid_hook_init(void)
{
	ksu_kernel_umount_init();
}

void __exit ksu_setuid_hook_exit(void)
{
	pr_info("ksu_core_exit\n");
	ksu_kernel_umount_exit();
}