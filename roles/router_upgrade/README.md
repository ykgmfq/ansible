# router_upgrade

Upgrades the router's firmware and packages unattended.

## Rationale

**Whole images, not in-place package upgrades.** An upgrade server builds an image containing the installed packages, which is then flashed, because upgrading packages in place on OpenWRT risks leaving them out of step with the running firmware.

**Stays on its release series.** Moving to the next series is left as a manual step.

**Reboots on its own.** Any package update flashes and reboots the router, hence the early-morning weekend schedule.
The role provides no rollback, so an image that fails to boot needs manual recovery.
