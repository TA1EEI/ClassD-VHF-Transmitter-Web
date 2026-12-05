<div align="center">

[![Live Demo](https://img.shields.io/badge/Live_Demo-GitHub_Pages-2ea44f?style=for-the-badge&logo=github)](https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/)
[![DOI](https://img.shields.io/badge/DOI-PENDING_ZENODO_ID-007ec6?style=for-the-badge)](https://zenodo.org/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0001--1628--2183-a6ce39?style=for-the-badge&logo=orcid&logoColor=white)](https://orcid.org/0009-0001-1628-2183)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

</div>

# ClassD-VHF-Transmitter-Web: Browser-Based Audio-to-VHF Covert Channel

A zero-install, browser-sandboxed Proof-of-Concept (PoC) demonstrating near-field electromagnetic side-channel emission (**TEMPEST**) in the VHF band via smartphone internal Class-D audio amplifiers using the standard **Web Audio API**.

> **Live PoC:** [https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/](https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/)  
> **Native Android Variant:** [TA1EEI/ClassD-VHF-Transmitter](https://github.com/TA1EEI/ClassD-VHF-Transmitter) (DOI: [`10.5281/zenodo.23082466`](https://doi.org/10.5281/zenodo.23082466))

---

## Tested Devices & Compatibility Matrix

RF emission strength and center frequency vary significantly depending on the smartphone's audio codec, Class-D amplifier IC, PCB trace geometry, and browser DSP pipeline.

| Device Model | OS & Browser | Sample Rate | Carrier / Wave | Observed VHF Freq | Receiver & Mode | Approx. Range | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `[Samsung S24 FE]` | Android / Chrome | `48000 Hz` | `21.0 kHz` / Sine | `144.000 MHz` | `[Quensheng UV K6]` (AM) | `32 cm` | ✅ Confirmed |
| `[Samsung S24 FE]` | Android / Chrome | `48000 Hz` | `21.0 kHz` / Sine | `144.000 MHz` | `[Quensheng UV K6]` (FM) | `8 cm` | ✅ Confirmed |
| `[Samsung S24 FE]` | Android / Chrome | `48000 Hz` | `21.0 kHz` / Sine | `144.000 MHz` | `[Quensheng UV K6]` (USB/CW) | `-` | ❌ No Signal |
| `[Samsung S10 FE+]` | Android / Chrome | `48000 Hz` | `21.0 kHz` / Sine | `144.000 MHz` | `[Quensheng UV K6]` (AM) | `3 cm` | ⚠️ Weak |
| `[Samsung S10 FE+]` | Android / Chrome | `48000 Hz` | `21.0 kHz` / Sine | `144.000 MHz` | `[Quensheng UV K6]` (FM) | `-` | ❌ No Signal |
| `[Samsung S10 FE+]` | Android / Chrome | `48000 Hz` | `21.0 kHz` / Sine | `144.000 MHz` | `[Quensheng UV K6]` (USB/CW) | `-` | ❌ No Signal |
| *Submit yours!* | — | — | — | — | — | — | [Report Here](https://github.com/TA1EEI/ClassD-VHF-Transmitter-Web/discussions/1) |

> **Have you tested this on your device?** Even negative results (no detectable signal) are valuable for hardware security mapping. Please share your findings in the pinned **[Hardware Compatibility Reports](https://github.com/TA1EEI/ClassD-VHF-Transmitter-Web/discussions/1)** thread!

---

## Overview & Threat Model Shift

While the original [ClassD-VHF-Transmitter](https://github.com/TA1EEI/ClassD-VHF-Transmitter) required installing a native Android APK and invoking the low-level `AudioTrack` API, this project demonstrates that the same physical-layer leakage vector is reachable **entirely from within an unprivileged mobile web browser**.

| Parameter | Native Android PoC (`ClassD-VHF-Transmitter`) | Web PoC (`ClassD-VHF-Transmitter-Web`) |
| :--- | :--- | :--- |
| **Execution Context** | Native Android Application (Kotlin) | Sandboxed Mobile/Desktop Web Browser (HTML/JS) |
| **Audio Backend** | Android `AudioTrack` API | Standard `Web Audio API` (`AudioContext`) |
| **Installation Requirement** | Sideloading / APK installation required | **Zero-install** (accessible via URL) |
| **Permissions Needed** | Standard app execution | None (requires only a single user gesture for autoplay policy) |
| **Platform Scope** | Android only | Cross-platform (Android, iOS, Desktop) |
| **Signal Constraints** | Direct sample rate control (48 kHz+) | Subject to browser/OS sample rate & DSP limiters |

This architectural shift expands the side-channel attack surface: any web page opened on a smartphone can modulate high-current PWM switching harmonics from the internal Class-D speaker amplifier without triggering OS permission prompts or native binary execution.

---

## How It Works

1. **Ultrasonic Synthesis:** Using `AudioContext` and `OscillatorNode`, the browser synthesizes an ultrasonic carrier (default **21.0 kHz**, tunable between **17.0 kHz – 22.5 kHz**) keyed via On-Off Keying (OOK) Morse timing through a `GainNode`.
2. **Class-D Amplifier Excitation:** At 100% media volume, driving the internal loudspeaker with high-amplitude ultrasonic pulses forces rapid, high-current switching across the smartphone's internal Class-D H-bridge output stage and PCB speaker traces.
3. **VHF Harmonic Leakage:** Unintended near-field RF harmonics radiate in the VHF spectrum (empirically observable around **~144.000 MHz** depending on device hardware and switching topology).
4. **Demodulation:** A nearby VHF receiver or SDR tuned to **AM mode** detects the OOK envelope directly as audible Morse code.

---

## Features

* **Zero Dependencies:** Single-file static implementation (`index.html`) hosted directly on GitHub Pages.
* **Tunable Ultrasonic Carrier:** Adjustable from `17.0 kHz` to `22.5 kHz` to accommodate different device DAC/browser roll-offs.
* **Waveform Selection:** Toggle between **Sine** (pure ultrasonic tone) and **Square** (harmonic-rich excitation) to compare RF leakage strength across devices.
* **Automatic Nyquist Guard:** Reads the active browser `AudioContext.sampleRate` (typically 48,000 Hz or 44,100 Hz) and prevents aliasing above the Nyquist limit ($f_s / 2$).
* **Morse Controls:** Configurable speed (5–30 WPM), real-time Morse preview, visual TX LED indicator, and continuous **Beacon Loop Mode**.

---

## Experimental Setup & Usage

1. Open the [Live Demo](https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/) on a smartphone browser (Chrome/Safari/Firefox).
2. Disconnect any wired/Bluetooth headphones and set the device **media volume to 100%**.
3. Tune a nearby handheld VHF transceiver or SDR to **AM mode** around `144.000 MHz` (scan slightly up/down depending on your phone's internal clock/amp topology).
4. Hold the receiver's antenna in close proximity (near-field) to the smartphone's speaker/amplifier region.
5. Enter a test callsign/message (e.g., `CQ CQ DE TA1EEI`) and tap **TRANSMIT**.

---

## Browser Limitations & Technical Notes

* **Sample Rate & Nyquist Limit:** Most modern Android browsers expose a `48 kHz` audio context (Nyquist: `24 kHz`), allowing clean `21 kHz` synthesis. Devices locked to `44.1 kHz` (Nyquist: `22.05 kHz`) may attenuate tones above `20 kHz`; lowering the carrier slider to `18–20 kHz` compensates for this.
* **DSP & Soft-Limiters:** Mobile OS audio pipelines may apply dynamic range compression or ultrasonic low-pass filtering depending on the vendor. Switching between `Sine` and `Square` waveforms helps evaluate how a specific handset's audio path responds.
* **Autoplay Policy:** Modern browsers suspend `AudioContext` until a user gesture occurs. Clicking **TRANSMIT** automatically calls `audioCtx.resume()`.

---

## Related Work

* **Native Android Implementation:** E. Işık (TA1EEI), *ClassD-RF-Transmitter: Mobile Audio-to-VHF Covert Channel*, Zenodo, 2026. DOI: [`10.5281/zenodo.23082466`](https://doi.org/10.5281/zenodo.23082466)

---

## Disclaimer

This project is strictly for **educational, amateur radio, and hardware security (TEMPEST / EMC) research purposes**. Emissions are confined to extremely low-power, near-field unintended leakage. Users are responsible for complying with all applicable local radio frequency and telecommunications regulations.

---

## Author & Citation

**Efe Işık (TA1EEI)**  
Independent RF & Hardware Security Researcher  
ORCID: [0009-0001-1628-2183](https://orcid.org/0009-0001-1628-2183) | Portfolio: [ta1eei.github.io](https://ta1eei.github.io)

If you reference this browser-based PoC in academic or security research, please cite:

```bibtex
@software{isik_2026_classd_vhf_web,
  author       = {Işık, Efe},
  title        = {ClassD-VHF-Transmitter-Web: Browser-Based Audio-to-VHF Covert Channel},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {v1.0.0},
  doi          = {PENDING_ZENODO_DOI},
  url          = {[https://github.com/TA1EEI/ClassD-VHF-Transmitter-Web](https://github.com/TA1EEI/ClassD-VHF-Transmitter-Web)}
}
