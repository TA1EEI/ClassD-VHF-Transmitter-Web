<div align="center">

<a href="https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/">
  <img src="https://img.shields.io/badge/🚀_LAUNCH_LIVE_DEMO-OPEN_IN_BROWSER-2ea44f?style=for-the-badge" height="54" alt="Launch Live Demo" />
</a>

<br /><br />

[![Live Demo](https://img.shields.io/badge/Live_Demo-GitHub_Pages-2ea44f?style=for-the-badge&logo=github)](https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/)
[![DOI](https://img.shields.io/badge/DOI-10.5281/zenodo.24866841-007ec6?style=for-the-badge)](https://doi.org/10.5281/zenodo.24866841)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0001--1628--2183-a6ce39?style=for-the-badge&logo=orcid&logoColor=white)](https://orcid.org/0009-0001-1628-2183)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

</div>

# ClassD-VHF-Transmitter-Web: Browser-Based Audio-to-VHF Covert Channel

A zero-install, browser-sandboxed Proof-of-Concept (PoC) demonstrating near-field electromagnetic side-channel emission (**TEMPEST**) in the VHF band via commodity **Class-D audio amplifiers** across **smartphones, tablets, laptops, and external PC speakers/amplifiers** using the standard **Web Audio API**.

> **Live PoC:** [https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/](https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/)  
> **Native Android Variant:** [TA1EEI/ClassD-VHF-Transmitter](https://github.com/TA1EEI/ClassD-VHF-Transmitter) (DOI: [`10.5281/zenodo.23082466`](https://doi.org/10.5281/zenodo.23082466))

---

## Tested Devices & Compatibility Database

RF emission strength, center frequency, and effective range vary significantly depending on the device's audio codec, Class-D amplifier IC, output LC filtering, chassis shielding, speaker cable length, and browser DSP pipeline.

[![View Database](https://img.shields.io/badge/View_Database-devices.csv-2f81f7?style=for-the-badge&logo=github)](devices.csv)
[![Submit Report](https://img.shields.io/badge/Submit_Report-Discussions-2ea44f?style=for-the-badge&logo=github)](https://github.com/TA1EEI/ClassD-VHF-Transmitter-Web/discussions/1)

- **Mobile Baseline Highlight:** Up to **32 cm** near-field reception observed on **Samsung S24 FE** (Android / Chrome, `21.0 kHz` Sine, `144.000 MHz` AM via Quansheng UV-K6).
- **Cross-Platform Scope:** Tested across mobile devices as well as desktop/PC Class-D speaker systems, where unshielded speaker wiring can act as an unintentional VHF radiator.
- **Full Searchable Matrix:** Browse all verified positive and negative hardware measurements in [`devices.csv`](devices.csv).

> [!TIP]
> **Tested this on your smartphone, laptop, or PC speakers?** Negative results (no detectable signal) are just as valuable for TEMPEST hardware mapping. Share your measurements in **[Discussions](https://github.com/TA1EEI/ClassD-VHF-Transmitter-Web/discussions/1)** or open a PR to append a row to `devices.csv`.

---

## Overview & Threat Model Shift

While the original [ClassD-VHF-Transmitter](https://github.com/TA1EEI/ClassD-VHF-Transmitter) required installing a native Android APK and invoking the low-level `AudioTrack` API, this project demonstrates that the same physical-layer leakage vector is reachable **entirely from within an unprivileged mobile or desktop web browser**.

| Parameter | Native Android PoC (`ClassD-VHF-Transmitter`) | Web PoC (`ClassD-VHF-Transmitter-Web`) |
| :--- | :--- | :--- |
| **Execution Context** | Native Android Application (Kotlin) | Sandboxed Mobile/Desktop Web Browser (HTML/JS) |
| **Audio Backend** | Android `AudioTrack` API | Standard `Web Audio API` (`AudioContext`) |
| **Installation Requirement** | Sideloading / APK installation required | **Zero-install** (accessible via URL) |
| **Permissions Needed** | Standard app execution | None (requires only a single user gesture for autoplay policy) |
| **Hardware Scope** | Android smartphones only | **Any Class-D audio output** (Smartphones, Tablets, Laptops, PC Speakers/Amps) |
| **Signal Constraints** | Direct sample rate control (48 kHz+) | Subject to browser/OS sample rate & DSP limiters |

This architectural shift significantly broadens the side-channel attack surface: any web page opened on a phone, laptop, or desktop workstation connected to Class-D speakers can modulate high-current PWM switching harmonics without triggering OS permission prompts or native binary execution.

---

## How It Works

1. **Ultrasonic Synthesis:** Using `AudioContext` and `OscillatorNode`, the browser synthesizes an ultrasonic carrier (default **21.0 kHz**, tunable between **17.0 kHz – 22.5 kHz**) keyed via On-Off Keying (OOK) Morse timing through a `GainNode`.
2. **Class-D Amplifier Excitation:** Driving a Class-D output stage with high-amplitude ultrasonic pulses forces rapid, high-current PWM switching across the amplifier's H-bridge output stage.
3. **VHF Harmonic Leakage & Unintentional Antennas:** Unintended RF harmonics radiate in the VHF spectrum (empirically observable around **~144.000 MHz** depending on hardware topology). On smartphones and tablets, radiation occurs via short internal PCB speaker traces; on **external PC speakers and Class-D amp boards**, unshielded speaker cables (often 50–150 cm, near $\lambda/4 \approx 52\text{ cm}$ at 144 MHz) can act as unintentional antennas and extend reception range.
4. **Demodulation:** A nearby VHF receiver or SDR tuned to **AM mode** (or NFM at very close range) detects the OOK envelope directly as audible Morse code.

---

## Features

- **Zero Dependencies:** Single-file static implementation (`index.html`) hosted directly on GitHub Pages.
- **Tunable Ultrasonic Carrier:** Adjustable from `17.0 kHz` to `22.5 kHz` to accommodate different device DAC/browser roll-offs.
- **Waveform Selection:** Toggle between **Sine** (pure ultrasonic tone) and **Square** (harmonic-rich excitation) to compare RF leakage strength across devices.
- **Automatic Nyquist Guard:** Reads the active browser `AudioContext.sampleRate` (typically 48,000 Hz or 44,100 Hz) and prevents aliasing above the Nyquist limit ($f_s / 2$).
- **Morse Controls:** Configurable speed (5–30 WPM), real-time Morse preview, visual TX LED indicator, and continuous **Beacon Loop Mode**.

---

## Experimental Setup & Usage

1. Open the [Live Demo](https://ta1eei.github.io/ClassD-VHF-Transmitter-Web/) on a smartphone, tablet, laptop, or desktop browser (Chrome/Safari/Firefox).
2. **Audio Output Setup:**
   - **Smartphones / Tablets / Laptops:** Disconnect headphones and set the device **media volume to 100%**.
   - **External PC Speakers / Class-D Amps:** Ensure the speakers are powered on and start at **moderate volume (40%–60%)** before increasing.
3. Tune a nearby handheld VHF transceiver or SDR to **AM mode** around `144.000 MHz` (scan slightly up/down depending on your amplifier's switching frequency).
4. Hold the receiver's antenna near the device's speaker/amplifier region—or alongside the **speaker cable** for external PC speakers.
5. Enter a test callsign/message (e.g., `CQ CQ DE TA1EEI`) and click **TRANSMIT**.

> [!WARNING]
> **External Speaker / Tweeter Safety:** Desktop speakers and external amplifiers deliver significantly higher power than smartphone transducers. Running continuous `20–22 kHz` ultrasonic tones at 100% volume can overheat or damage tweeters even though the signal is inaudible. Keep desktop tests brief and avoid maximum volume on high-wattage systems.

---

## Hardware & Browser Limitations

- **Class-D vs. Analog (Class-AB) Amplifiers:** This effect specifically relies on **Class-D PWM switching harmonics**. Older or audiophile desktop speakers using pure linear/analog Class-AB amplifiers (or Class-D amps with heavy LC output filtering and shielded wiring) will typically produce no detectable VHF signal.
- **Sample Rate & Nyquist Limit:** Most modern desktop and Android browsers expose a `48 kHz` audio context (Nyquist: `24 kHz`), allowing clean `21 kHz` synthesis. Devices locked to `44.1 kHz` (Nyquist: `22.05 kHz`) may attenuate tones above `20 kHz`; lowering the carrier slider to `18–20 kHz` compensates for this.
- **DSP & Soft-Limiters:** OS audio pipelines may apply dynamic range compression or ultrasonic low-pass filtering depending on the vendor or audio driver. Switching between `Sine` and `Square` waveforms helps evaluate how a specific hardware path responds.
- **Autoplay Policy:** Modern browsers suspend `AudioContext` until a user gesture occurs. Clicking **TRANSMIT** automatically calls `audioCtx.resume()`.

---

## Related Work

- **Native Android Implementation:** E. Işık (TA1EEI), *ClassD-RF-Transmitter: Mobile Audio-to-VHF Covert Channel*, Zenodo, 2026. DOI: [`10.5281/zenodo.23082466`](https://doi.org/10.5281/zenodo.23082466)
- **Browser Display EMI Companion Project:** E. Işık (TA1EEI), *Web-TEMPEST: In-Browser VHF RF Transmission via Monitor EMI*, Zenodo, 2026. DOI: [`10.5281/zenodo.22307838`](https://doi.org/10.5281/zenodo.22307838)
- **Academic Prior Art:** Y. Kim, H. An, D.-G. Han, *EMPhone: Electromagnetic Covert Channel via Silent Audio Playback on Smartphones*, Sensors, 2025 (DOI: [`10.3390/s25185900`](https://doi.org/10.3390/s25185900)) — demonstrated smartphone Class-D covert emission using a native Android app near ~1.3 MHz with an H-field probe/USRP at 0.5–1 cm; this work extends the concept to a zero-install browser sandbox (Web Audio API), VHF harmonics (~144 MHz) receivable on unmodified handheld radios, and cross-platform Class-D desktop/PC audio hardware.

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
  doi          = {10.5281/zenodo.24866841},
  url          = {[https://github.com/TA1EEI/ClassD-VHF-Transmitter-Web](https://github.com/TA1EEI/ClassD-VHF-Transmitter-Web)}
}
```

<img width="547" height="761" alt="image" src="https://github.com/user-attachments/assets/1328da1f-b666-4e8c-a59b-43aba89af2bd" />
