# FPGA/SoC toolchain installation and host environment

Use when asked to install/repair Vivado, Vitis, device support or a board-related Linux cross-development environment. The deliverable is a usable, checked installation and a documented build entry, not just download instructions. Adapt paths, OS, tools and versions to this machine; do not import one project's account, license choices or installation directory.

## Inspect before installing

Read the relevant current project inputs, then check OS/architecture, native Linux versus WSL/VM/Windows, available disk space, installed tool versions/components, installer/download state and any usable cross toolchain. Check the selected release's official support and installation documentation where compatibility matters. A missing PATH entry or locale failure does not prove the application is absent.

Use the user's requested release where feasible. Select the exact FPGA family/part, embedded-development components and packaging utilities needed for the task; do not install every accelerator/device family by default. Distinguish a tool edition from the device/IP licenses it requires. Preserve other working releases and unrelated shell configuration.

If the download is already underway, check the actual partial/completed file and downloader state until usable; do not treat a fixed sleep or screenshot percentage as completion. Verify the official distribution's available size/checksum/signature or archive integrity as applicable, keep enough unpack/install space, and retain useful failure logs. Continue independent preparation while downloading. Authentication, licensing, unavailable elevation or a missing required installer are concrete conditions to explain; handle them using current permissions and existing authorization rather than repeatedly requesting routine confirmation.

## Build a reliable entry point

Prefer a dedicated toolchain prefix, project-local output tree and small activation/wrapper scripts over globally replacing host compilers or modifying vendor binaries. Parameterize tool/source/output roots when maintaining scripts. Do not copy credentials, tokens, installer authorization caches or licensed vendor executables into a shared skill or repository.

AMD launcher scripts may override locale settings. If the selected installation requires a locale absent on the host, diagnose the actual error and available locale data. A user-local locale plus per-launch `LOCPATH` wrapper can solve that case without changing system language or vendor files. This is a conditional remedy, not a command to apply on every host. If desktop entries are part of the requested setup, preserve their arguments and originals, update only task-owned entries, and distinguish CLI checks from GUI observation.

For embedded Linux, record source remote/tag/commit, cross-compiler prefix, target architecture/ABI/libc and chosen output directory. Keep kernel/U-Boot/Buildroot sources and outputs distinguishable. Package dependencies depend on the actual release/configuration; follow its host dependency checks. Do not treat unsupported elevation as proof that packages were installed, or use root/sudo merely because a build failed.

## Verify the intended capabilities

| Check | Evidence and limit |
|---|---|
| Vivado | Start batch mode and query the exact target part; version text alone does not prove device support |
| Vitis | Start the relevant embedded backend, create/open an isolated workspace/platform as needed, and dispose it cleanly |
| Boot/image tools | Run the installed utility/help and later package/read back a real target image when in scope |
| Cross toolchain | Compile/link a small target C/C++ program with the selected ABI; identify ELF/loader; do not call host execution an ARM test |
| Linux prerequisites | Run the source tree's host/config checks and build requested outputs; source download alone is not a usable BSP |
| GUI/JTAG/USB | Observe them only when available/in scope; successful batch operation does not prove GUI display or cable/device connection |

Run long builds as observable jobs with logs and completion/exit evidence. Keep each workspace/project's native mutating operations sequential; Vitis or Vivado processes modifying the same project can race. Use tool wait/poll facilities while continuing other independent work; arbitrary background sleeps are not completion checks. Limit parallelism to available RAM as well as CPUs.

Deliver the actual tool roots and activation command, components/version/license limits, source baselines, successful checks, required user steps and remaining physical checks. Put machine-specific facts in the project/environment handoff, not in this reusable reference. Continue with [embedded Linux](embedded-linux-bringup.md) or [test projects](fpga-test-projects.md) according to the requested scope.
