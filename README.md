<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/banner.dark.svg">
  <img src="assets/profile/banner.svg" width="100%"
    alt="Nebiyu Tadesse, founder of Kokeb Labs. I build robots and the embedded systems inside them.">
</picture>

<p align="center">
  <a href="https://github.com/kokeb-labs"><b>Kokeb Labs</b></a> ·
  <a href="https://github.com/kokeb-labs-platform">Platform</a> ·
  <a href="https://github.com/kokeb-labs-drivers">Drivers</a> ·
  <a href="https://github.com/kokeb-labs-boards">Boards</a> ·
  <a href="https://github.com/kokeb-labs-hil">HIL</a> ·
  <a href="https://github.com/kokeb-labs-robotics">Robotics</a>
</p>

## Hello, I'm Nebs

I build robots and the embedded systems inside them. I studied mechanical engineering and electrical and computer
engineering at the University of Colorado Boulder, and robotics and autonomous systems at Johns Hopkins University.
That mix lets me work across the whole machine: the mechanism, the electronics, the firmware, and the simulation that
proves it before anything is built.

I founded [**Kokeb Labs**](https://github.com/kokeb-labs) to share that work as one open ecosystem, so an idea can
travel from a chip on the bench to a robot in motion without starting over at each step. I like systems that are
portable, testable and documented well enough that someone else can pick them up.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/chip-to-robot.dark.svg">
  <img src="assets/profile/chip-to-robot.svg" width="100%"
    alt="How a project travels through Kokeb Labs, from a chip to a robot: Drivers talk to the chip, Boards carry
    it on open hardware, Platform runs the device and its fleet, HIL proves it on real hardware, and Robotics puts
    it in motion, all on one engineering standard and shared tools.">
</picture>

## Where to find my work

| Organization | Come here to |
| --- | --- |
| [**Kokeb Labs**](https://github.com/kokeb-labs) | Meet the ecosystem, read how we build, and start from our templates and tools |
| [**Platform**](https://github.com/kokeb-labs-platform) | See the software our devices run on and the cloud that looks after them |
| [**Drivers**](https://github.com/kokeb-labs-drivers) | Talk to a chip: open C++ drivers written to run on any microcontroller |
| [**Boards**](https://github.com/kokeb-labs-boards) | Build on open hardware: development boards you can study, use and adapt |
| [**HIL**](https://github.com/kokeb-labs-hil) | See how we test on real hardware, with benches people and agents share safely |
| [**Robotics**](https://github.com/kokeb-labs-robotics) | Meet our tools to design, simulate and drive robots |

## A few good places to start

| | |
| --- | --- |
| [**Kokeb Labs Drivers**](https://github.com/kokeb-labs-drivers) | Open, header-only C++20 drivers, one per chip, tested and fuzzed on the host. My motor-control work lives here now, in drivers such as [`driver-tmc9660`](https://github.com/kokeb-labs-drivers/driver-tmc9660). |
| [**Handbook**](https://kokeb-labs.github.io/handbook/) | The one engineering standard every Kokeb Labs repository is built to, with the check behind every rule |
| [**espidf-tools**](https://github.com/kokeb-labs/espidf-tools) · [**ci-tools**](https://github.com/kokeb-labs/ci-tools) | Build, flash and monitor ESP-IDF projects from one file, and the shared checks every repository runs |
| [**embedded-linux-primer**](https://github.com/N3b3x/embedded-linux-primer) | Build the whole software stack of an embedded Linux board from source, from the boot ROM to the root filesystem |
| [**openballbot-rl**](https://github.com/N3b3x/openballbot-rl) | My fork of [OpenBallBot-RL](https://github.com/salehiac/OpenBallBot-RL), a MuJoCo ballbot simulator with reinforcement-learning tools |

I'm also designing **Eskista**, a family of robots built to perform the eskista, an Ethiopian shoulder dance, along
with the tools that take a robot from CAD to simulation to training. That work is early and lives in
[Kokeb Labs Robotics](https://github.com/kokeb-labs-robotics).

## Toolbox

**Languages:** C and C++ (up to C++20), Python and Shell.<br>
**Embedded:** ESP-IDF and RTOS portability layers, CANopen, peripheral drivers, and embedded Linux built from source.<br>
**Robotics:** CAD to simulation, URDF and MJCF, MuJoCo, reinforcement-learning training, motion capture.<br>
**Engineering practice:** GitHub Actions with reusable workflows, static analysis and tests in CI, generated
documentation sites, and design notes kept next to the code.

---

<sub>Kokeb (ኮከብ) means "star" in Amharic. Much of my work is still private while it matures, so this page is a small
slice of it. Questions and ideas are welcome in [Kokeb Labs Discussions](https://github.com/kokeb-labs/.github/discussions).</sub>
