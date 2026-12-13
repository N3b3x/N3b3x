<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/banner.dark.svg">
  <img src="assets/profile/banner.svg" width="100%"
    alt="Nebiyu Tadesse, founder of Kokeb Labs. I build robots and the embedded systems inside them.">
</picture>

## Hello, I'm Nebs

I build robots and the embedded systems inside them. I studied mechanical engineering and electrical and computer
engineering at the University of Colorado Boulder, and robotics and autonomous systems at Johns Hopkins University.
That mix lets me work across the whole machine: the mechanism, the electronics, the firmware, and the simulation that
proves it before anything is built.

I like systems that are portable, testable and documented well enough that someone else can pick them up. I'm the
founder of [**Kokeb Labs**](https://github.com/kokeb-labs), where I share open hardware and software.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profile/whole-machine.dark.svg">
  <img src="assets/profile/whole-machine.svg" width="100%"
    alt="Across the whole machine: mechanism, electronics, firmware, simulation, and the robot that brings them
    together.">
</picture>

## What I work on

- **Motor control:** firmware for field-oriented motor control, from the gate driver and position sensing up to
  CANopen on the bus.
- **Embedded drivers:** portable C++ drivers for motor controllers, sensors, power chips and secure elements, kept
  free of platform code so they move between microcontrollers.
- **Embedded Linux:** building a board's whole software stack from source, from the boot ROM to the root filesystem.
- **Robots and simulation:** taking a robot from CAD to a simulation that behaves, then to a trained policy.
- **Engineering practice:** shared CI, tests and documentation that keep many repositories healthy at once.

## Eskista robots

I'm designing **Eskista**, a family of robots built to perform the eskista, an Ethiopian shoulder dance, along with
the tools that take each robot from CAD to simulation to training. It's early work, so it's private for now.

## Public work

| | |
| --- | --- |
| [**embedded-linux-primer**](https://github.com/N3b3x/embedded-linux-primer) | Build the whole software stack of an embedded Linux board from source, one small board directory at a time |
| [**openballbot-rl**](https://github.com/N3b3x/openballbot-rl) | My fork of [OpenBallBot-RL](https://github.com/salehiac/OpenBallBot-RL), a MuJoCo ballbot simulator with reinforcement-learning tools for uneven terrain |

## Toolbox

**Languages:** C and C++ (up to C++20), Python and Shell.<br>
**Embedded:** ESP-IDF and RTOS portability layers, CANopen, peripheral drivers, and embedded Linux built from source.<br>
**Robotics:** CAD to simulation, URDF and MJCF, MuJoCo, reinforcement-learning training, motion capture.<br>
**Engineering practice:** GitHub Actions with reusable workflows, static analysis and tests in CI, generated
documentation sites, and design notes kept next to the code.

---

<sub>Much of my work is still private while it matures, so this page is a small slice of it.</sub>
