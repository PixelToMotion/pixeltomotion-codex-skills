# Independent embedded Linux and boot-image engineering

Use for board-specific bootloader, device tree, kernel, root filesystem and boot-medium work. Preserve the user's existing ecosystem. A Vivado/Vitis → XSA → FSBL → Bootgen plus independent U-Boot/Linux/Buildroot workflow is valid without PetaLinux; do not migrate a working PetaLinux/Yocto project merely to follow this example. The details below primarily concern Zynq-7000; other SoCs have different boot processors, initialization artifacts and firmware requirements.

## Establish the hardware contract

Read current controlled device/package, DDR geometry and supply, PS input clock, MIO/EMIO and bank voltages, UART, storage controller, detect/protect/mux signals, boot straps and peripheral reset/clock/interrupt wiring. Use native schematics/netlists/maps and the actual XSA, not an archived board preset. Keep physical UART instance and Linux alias/name separate. Unknown PHY address, reset polarity or shared pin ownership remains an affected open decision; do not guess it to obtain a larger DTS.

Record the user's chosen boot medium and preservation requirements. An SD development route does not authorize QSPI erase, persistent environment changes or raw-device writes. A generic kernel/rootfs/toolchain build is useful infrastructure but not yet the board BSP.

## Assemble the chain in verifiable pieces

| Piece | Board adaptation and observable check |
|---|---|
| Hardware handoff/FSBL | Exact PS/DDR configuration and prerequisites; inspect generated initialization and linked execution/stack ranges |
| U-Boot | Correct board DT/control-DT mechanism, boot medium/filesystem/boot commands, memory/load addresses and environment policy |
| Linux DTB | Actual enabled interfaces, memory, clocks, supply/reset properties and console aliases; compile the board DTS |
| Kernel | Required root-storage, partition, filesystem and console drivers available before root mount, usually built-in when no initramfs supplies them |
| Rootfs | Matching compiler/libc/ABI, valid init/loader, deliberate console/account configuration, matching modules/depmod data and requested utilities |
| Boot package | Real FSBL and correct next-stage ELF/bitstream; inspect the resulting boot headers/partitions using installed tools |
| Medium image | Partition layout, filesystem contents, root identity and boot configuration agree; inspect the final image, not just staging directories |

Keep sources and outputs reproducible. Reuse proven generic SoC descriptions, but define this board's interfaces rather than importing another board's DDR or peripheral wiring. A minimal UART/storage DTS is a useful first deliverable. Adding `status="okay"` without matching PS pinmux, clocks and external hardware does not implement a peripheral.

Zynq-7000-specific points to verify against the selected releases:

- If FSBL performs PS/DDR initialization, a generic SPL is not automatically needed. Verify the intended boot chain rather than including two unrelated initialization paths.
- A U-Boot binary/ELF can lack the intended control DTB even when a separate DTB was built. Verify the chosen `OF_*`/external-DTB mechanism and the actual ELF passed to Bootgen, including remade/appended-DTB behavior where used.
- If externally staging a DTB is required by the build system, place it in an isolated output tree or reviewed source adaptation; preserve upstream originals. Do not silently let `DEFAULT_DEVICE_TREE` resolve to an unrelated evaluation board.
- Rebuild/inspect the actual FSBL and debug scripts after an XSA change. A copied initialization fix can disappear when the platform is regenerated.
- If VREF or another prerequisite needs settling, wait after a valid timebase exists and **before DDR initialization/training**, in both boot and JTAG paths. Validate the delay helper's units, arithmetic width and supported range. A main-function delay is too late. A measured qualification requirement must not become a universal fixed delay.

Use official documentation and installed source/configuration to resolve release-specific APIs and boot behavior. Preserve authentic warnings and configuration drift failures rather than changing unrelated features to make a generic example compile.

## Package a file before touching a card

For an SD/extlinux route, choose partition sizes based on real outputs and target card needs. Keep BOOT files, DTB, kernel and rootfs version-aligned. Match `root=PARTUUID/UUID/...` to the actual image; if the user independently partitions/copies files, explain what identity must change. Do not assume `mmcblk0p2` or `ttyPS1` from the hardware instance number.

Prefer constructing and checking an ordinary disk-image file without privileged mounts/loop devices when the available tools support it. Refuse symlink/block-device destinations in file-only image scripts. File image creation is distinct from authorization to overwrite a removable device; hardware writing needs a known selected target and the user's applicable authorization.

Check the resulting partition table and boot flag where required, filesystem signatures and sizes, boot-files/paths, extlinux or chosen script contents, read-only filesystem consistency and target init/loader/module presence. State whether the image was only built, written to a card, booted, or stress-tested. A normal process-memory checker or temporary-file round trip can run under Linux without accessing `/dev/mem` or raw media; document the exact coverage and whether the tested directory is on SD or tmpfs.

## Deliver and teach

Provide editable DTS/configs/scripts, repeatable build commands, real output paths and compact evidence. Explain console wiring/voltage, boot straps from the final hardware revision, root identity, login setup, first boot observations and specific failure localization. Do not carry an old carrier's power instructions into a new power ECO.

Follow [engineering-tutorials.md](engineering-tutorials.md) when explanations are requested. Update the project handoff at a meaningful milestone, including untested peripherals and physical conditions; installation, image inspection and a successful serial boot are different accomplishments.
