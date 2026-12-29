# Help test or improve R7

The most useful contributions right now are measurements from real passive ASRock B60 cards. [Open a fit or cooling report](https://github.com/Beansy9/b60-dual-cooling/issues/new/choose) or submit a pull request from a fork.

## What to check first

- **Power lead and seal.** Can the disconnected 8-pin plug pass through the port, turn inside the sample and latch without loading the socket? Which TPU oval seats without folding? Include the relaxed cable width, height and sleeve location.
- **Collar leakage.** Record the actual metal dimensions, gasket opening, location of gaps and whether the PCB relief clears. A close-up with a ruler helps.
- **Chassis support.** Measure card centre spacing, pump hole centres, floor gap under the lower fan, intake offset, hose clearance and clearance to the closed panel.
- **Cooling.** Use a complete, independently supported assembly. Include GPU power, measured fan RPM, inlet temperature, load duration and GPU temperature. Use the [test sheet](docs/Testing.md) for matched runs. Report negative results too.

Keep short samples unpowered. Remove serial numbers, addresses, order numbers and other identifying details from public photos or logs.

## Propose a change

1. Fork the repository. Create a branch for one change.
2. Follow [the rebuild guide](docs/Development.md). Include source changes with any changed print files.
3. Run `python tests/check_release.py` and describe the checks performed. If changing geometry, include the clearance results, dimensions and a cross-section or photo.
4. Open a pull request against `main`. Identify the hardware and separate CAD predictions from physical observations.

Only include material you have permission to contribute. Do not upload printer credentials, machine-specific G-code or third-party CAD files without permission.
