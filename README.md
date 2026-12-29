# Dual Arc Pro B60 cooling · R7

Two ASRock Arc Pro B60 Passive 24 GB cards, two Thermalright TL-B12W 120 mm fans and a compact floor stand for a Meshify 3 XL with the airflow ramp removed. Designed for a Bambu X1 Carbon with a 0.4 mm nozzle. All dimensions are in millimetres.

**Start with the small ASA port gauge and one TPU trial set.** Confirm the actual 8-pin lead, card spacing, case and mounting points before committing to both ducts. The files are unsliced fit prototypes. Hardware fit, pressure loss, thermal performance and long-term strength still need physical testing.

![Two R7 ducts seen from the card end with the grommets in orange and retainers in green](docs/ducts.png)

The rendering shows the two ducts and flexible parts. Fans, cables and the support frame are omitted for clarity.

## Help test the design

[Download the complete project ZIP](https://github.com/Beansy9/b60-dual-cooling/archive/refs/heads/main.zip) · [Report a fit or cooling result](https://github.com/Beansy9/b60-dual-cooling/issues/new/choose) · [Contribute a design change](CONTRIBUTING.md)

Measurements of the 8-pin cable bend, leakage at the collar and matched-power temperatures are especially useful. Please remove serial numbers from photos.

## Downloads and order of work

1. Print the [four-page case templates](docs/CaseFit_R7.pdf) on A4 at actual size. Verify each 100 mm reference line.
2. Open [B60_R7_ASA.3mf](print/B60_R7_ASA.3mf) and [B60_R7_TPU.3mf](print/B60_R7_TPU.3mf) separately. Set the machine, nozzle, material and build plate in Bambu Studio. Use 100% scale. Review every sliced layer. The [STL folder](print/STL) provides a fallback if the slicer ignores plate layouts.
3. Follow the [assembly guide and hardware list](docs/Assembly.md). Run the unpowered checks before fitting a fan.
4. Log the results for each GPU in the [test sheet](docs/Testing.md). Only use the full ducts for powered tests.

| ASA plate | Contents | Quantity for two cards |
| --- | --- | --- |
| 01 | Cable port gauge | One test |
| 02 and 03 | Upper and lower complete ducts | One of each |
| 04 | Two perimeter retainers | One plate |
| 05 | S spacer | **Print twice** |
| 06 | A open insert | **Print twice** |
| 07 and 08 | Board and glass rails | One of each |
| 09 | Two bars for 85 mm square pump points | One plate if confirmed |
| 10 | Two compact legs | One plate if confirmed |
| 11 and 12 | Short upper and lower test sleeves | Unpowered fit checks only |

| TPU plate | Options | Installed quantity |
| --- | --- | --- |
| 01 | Split plugs, 10 × 14, 12 × 16 or 14 × 18 | One selected size per GPU |
| 02 | Perimeter gaskets, 18.8, 18.6 or 18.4 | One selected size per GPU |

The TPU plates each have one of every size. Print a second copy of the chosen size if both cards use it. Individual STLs are included.

## What changed

The cable bay is built into each R7 duct. The removable split grommet replaces both rigid lids and their six screws. The separate gasket and retainer still seal the metal card housing. Existing R6C perimeter gaskets, R6B retainers, fan spacers, open inserts and compact supports can be reused if sound. The new grommet needs the R7 wall profile.

![Split cable plug and cross-section](docs/B60_R7_Plug.png)

## Engineering files

- [Build and verification](docs/Development.md) explains the source, geometry checks and limitations.
- [Component dimensions](print/Geometry_checks.txt) lists solid-equivalent volumes and dimensions by plate.
- The [Scottapotamas measured reference](https://github.com/Scottapotamas/asrock-arc-b60-bracket) informed the card interface. It approximates the connector and PCB. Its STEP file is not bundled. Check your own board against the [ASRock passive model](https://www.asrock.com/Graphics-Card/Intel/Intel%20Arc%20Pro%20B60%20Passive%2024GB/index.asp).
