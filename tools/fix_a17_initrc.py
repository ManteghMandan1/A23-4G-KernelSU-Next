#!/usr/bin/env python3
"""Fix KernelSU-Next legacy init.rc injection on Android 17.

Android 17 init sizes its init.rc buffer from fstat() and reads the whole
file in one read_iter().  The old proxy only appended the KSU rc on a read
that returned 0 (EOF), so ksud post-fs-data/services/boot-completed never
ran on a cold boot: staged modules were never applied, removed modules were
never pruned, and only a soft reboot ran the boot stages.

This script applies the upstream-compatible fix (KernelSU-Next issue #1732):
  1. hook newfstat/fstat64 so init sees init.rc size + injected rc length;
  2. append the rc in the same read/read_iter once the file is at EOF and
     the destination buffer has room left;
  3. gate the manual fstat hooks on ksu_init_rc_hook instead of the old
     ksu_vfs_read_hook flag.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def replace_once(path: Path, old: str, new: str) -> None:
    data = path.read_text()
    if new in data:
        return  # already applied
    count = data.count(old)
    if count != 1:
        raise SystemExit(f"{path}: expected 1 match, found {count}:\n{old[:160]}")
    path.write_text(data.replace(old, new, 1))


def fix_ksud_integration() -> None:
    path = ROOT / "drivers/kernelsu/runtime/ksud_integration.c"

    replace_once(
        path,
        """\tret = orig_read(file, buf, count, pos);
\tif (ret != 0) {
\t\treturn ret;
\t}
\tif (ksu_rc_pos >= ksu_rc_len && module_rc_pos >= (ssize_t)module_rc_len) {
\t\treturn ret;
\t}
\tpr_info("read_proxy: orig read finished, start append rc\\n");
""",
        """\tret = orig_read(file, buf, count, pos);
\tif (ret < 0 || ksu_rc_pos >= ksu_rc_len) {
\t\treturn ret;
\t}
\t// init may read the whole file in one go and stop there, so append
\t// as soon as the file is at EOF and the buffer has room left.
\tif (ret > 0 && (*pos < i_size_read(file_inode(file)) ||
\t\t\t(size_t)ret >= count))
\t\treturn ret;
\tpr_info("read_proxy: orig read finished, start append rc\\n");
""",
    )

    replace_once(
        path,
        """\tret = orig_read_iter(iocb, to);
\tif (ret != 0) {
\t\treturn ret;
\t}
\tif (ksu_rc_pos >= ksu_rc_len && module_rc_pos >= (ssize_t)module_rc_len) {
\t\treturn ret;
\t}
\tpr_info("read_iter_proxy: orig read finished, start append rc\\n");
""",
        """\tret = orig_read_iter(iocb, to);
\tif (ret < 0 || ksu_rc_pos >= ksu_rc_len) {
\t\treturn ret;
\t}
\t// init may read the whole file in one go and stop there, so append
\t// as soon as the file is at EOF and the buffer has room left.
\tif (ret > 0 && (iocb->ki_pos < i_size_read(file_inode(iocb->ki_filp)) ||
\t\t\t!iov_iter_count(to)))
\t\treturn ret;
\tpr_info("read_iter_proxy: orig read finished, start append rc\\n");
""",
    )

    replace_once(
        path,
        """    pr_info("read init.rc, comm: %s, rc_count: %zu, module_rc: %zu\\n", current->comm,
            ksu_rc_len, module_rc_len);
""",
        """    pr_info("read init.rc, comm: %s, rc_count: %zu, module_rc: %zu\\n", current->comm,
            ksu_rc_len, module_rc_len);
    ksu_debug_log("init_rc: hook comm=%s read=%d read_iter=%d rc=%zu",
                  current->comm, !!file->f_op->read, !!file->f_op->read_iter,
                  ksu_rc_len);
""",
    )

    replace_once(
        path,
        """\tnew_size = size + ksu_rc_len + module_rc_len;
\tpr_info("%s: adding ksu_rc_len: %ld -> %ld \\n", syscall_name, size, new_size);
""",
        """\tnew_size = size + ksu_rc_len + module_rc_len;
\tksu_debug_log("init_rc: %s size %ld -> %ld", syscall_name, size, new_size);
\tpr_info("%s: adding ksu_rc_len: %ld -> %ld \\n", syscall_name, size, new_size);
""",
    )

    replace_once(
        path,
        """void ksu_handle_newfstat_ret(unsigned int *fd, struct stat __user **statbuf_ptr)
{
\tif (likely(!ksu_vfs_read_hook))
\t\treturn;
""",
        """void ksu_handle_newfstat_ret(unsigned int *fd, struct stat __user **statbuf_ptr)
{
\tif (likely(!ksu_init_rc_hook))
\t\treturn;
""",
    )

    replace_once(
        path,
        """\tif (likely(!ksu_vfs_read_hook))
\t\treturn;

\t// WARNING: LE-only!!!
""",
        """\tif (likely(!ksu_init_rc_hook))
\t\treturn;

\t// WARNING: LE-only!!!
""",
    )

    replace_once(
        path,
        """\t\tksu_rc_pos += append_count;
\t\tif (ksu_rc_pos == ksu_rc_len) {
\t\t\tpr_info("read_proxy: append done\\n");
\t\t}
""",
        """\t\tksu_rc_pos += append_count;
\t\tif (ksu_rc_pos == ksu_rc_len) {
\t\t\tpr_info("read_proxy: append done\\n");
\t\t\tksu_debug_log("init_rc: read_proxy appended rc");
\t\t}
""",
    )

    replace_once(
        path,
        """\t\tksu_rc_pos += append_count;
\t\tif (ksu_rc_pos == ksu_rc_len) {
\t\t\tpr_info("read_iter_proxy: append done\\n");
\t\t}
""",
        """\t\tksu_rc_pos += append_count;
\t\tif (ksu_rc_pos == ksu_rc_len) {
\t\t\tpr_info("read_iter_proxy: append done\\n");
\t\t\tksu_debug_log("init_rc: read_iter_proxy appended rc");
\t\t}
""",
    )


def fix_fs_stat() -> None:
    path = ROOT / "fs/stat.c"

    replace_once(
        path,
        """EXPORT_SYMBOL(vfs_statx_fd);
""",
        """EXPORT_SYMBOL(vfs_statx_fd);
#if defined(CONFIG_KSU) && defined(CONFIG_KSU_MANUAL_HOOK)
extern void ksu_handle_newfstat_ret(unsigned int *fd, struct stat __user **statbuf_ptr);
#if defined(__ARCH_WANT_STAT64) || defined(__ARCH_WANT_COMPAT_STAT64)
extern void ksu_handle_fstat64_ret(unsigned long *fd, struct stat64 __user **statbuf_ptr);
#endif
#endif
""",
    )

    replace_once(
        path,
        """SYSCALL_DEFINE2(newfstat, unsigned int, fd, struct stat __user *, statbuf)
{
\tstruct kstat stat;
\tint error = vfs_fstat(fd, &stat);

\tif (!error)
\t\terror = cp_new_stat(&stat, statbuf);

\treturn error;
}
""",
        """SYSCALL_DEFINE2(newfstat, unsigned int, fd, struct stat __user *, statbuf)
{
\tstruct kstat stat;
\tint error = vfs_fstat(fd, &stat);

\tif (!error)
\t\terror = cp_new_stat(&stat, statbuf);

#if defined(CONFIG_KSU) && defined(CONFIG_KSU_MANUAL_HOOK)
\tif (!error)
\t\tksu_handle_newfstat_ret(&fd, &statbuf);
#endif

\treturn error;
}
""",
    )

    replace_once(
        path,
        """SYSCALL_DEFINE2(fstat64, unsigned long, fd, struct stat64 __user *, statbuf)
{
\tstruct kstat stat;
\tint error = vfs_fstat(fd, &stat);

\tif (!error)
\t\terror = cp_new_stat64(&stat, statbuf);

\treturn error;
}
""",
        """SYSCALL_DEFINE2(fstat64, unsigned long, fd, struct stat64 __user *, statbuf)
{
\tstruct kstat stat;
\tint error = vfs_fstat(fd, &stat);

\tif (!error)
\t\terror = cp_new_stat64(&stat, statbuf);

#if defined(CONFIG_KSU) && defined(CONFIG_KSU_MANUAL_HOOK)
\tif (!error)
\t\tksu_handle_fstat64_ret(&fd, &statbuf);
#endif

\treturn error;
}
""",
    )


def main() -> None:
    fix_ksud_integration()
    fix_fs_stat()
    print("Android 17 init.rc injection fix applied")


if __name__ == "__main__":
    main()
