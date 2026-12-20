# FMCW Radar Signal Chain — Automated Validation and Characterization

## 1. Project Overview

This project implements a simplified automotive FMCW radar signal chain in Python to explore radar signal processing, characterize signal chain impairments and demonstrate requirements-based automated validation.

The objective is to understand how signal chain impairments affect range estimation and how the functionality of a radar processing algorithm can be systematically verified against predefined acceptance criteria.

## 2. System Architecture

```text
FMCW Chirp Configuration
          |
          v
Beat Signal Generation
          |
          v
Simulated ADC Acquisition
          |
          v
Signal Chain Impairments
(Noise / DC Offset / Clipping)
          |
          v
Signal Preprocessing
(Hann Windowing)
          |
          v
FFT and Peak Detection
          |
          v
Target Range Estimation
          |
          v
Automated Validation
```

## 3. Radar Configuration

| Parameter | Value |
|---|---:|
| Starting frequency | 77 GHz |
| Ending frequency | 78 GHz |
| Chirp bandwidth | 1 GHz |
| Chirp duration | 50 µs |
| ADC sampling frequency | 20 MS/s |
| Samples per chirp | 1000 |
| FFT bin spacing | 20 kHz |
| Theoretical range resolution | 0.15 m |
| Theoretical unambiguous range limit | 75 m |
| Simulated ADC voltage range | −1 V to +1 V |

## 4. Implemented Functionality

- FMCW beat signal generation for a stationary target.
- FFT-based target range estimation.
- Hann windowing to reduce spectral leakage.
- Additive white Gaussian noise (AWGN).
- DC offset injection.
- ADC clipping simulation.
- Time-domain and frequency-domain visualization.
- Automated nominal range and range sweep validation.

## 5. Validation and Characterization

### Requirements-Based Validation

| Requirement ID | Description | Acceptance Criterion | Status |
|---|---|---|---|
| REQ-001 | Nominal range estimation | Absolute range error ≤ 0.15 m | PASS |
| REQ-002 | Range estimation across multiple operating points | Absolute range error ≤ 0.15 m for every tested distance | PASS |

Tested target distances: 5 m, 15 m, 30 m, 30.07 m, 45 m, 60 m and 74 m.

All tested distances satisfied the defined acceptance criterion under nominal simulated conditions.

### Signal Chain Characterization

The following effects were experimentally investigated:

- Spectral leakage and Hann windowing.
- FFT bin spacing and off-bin range estimation.
- Noise floor variation with SNR.
- ADC clipping, harmonic generation and aliasing.
- DC offset and its impact on range estimation.

Detailed experimental findings and theoretical explanations are available in [observations.md](observations.md).

Measurement plots are available in the `measurement_results/` directory.

## 6. Software Structure

| File | Description |
|---|---|
| `radar_model.py` | Main radar configuration, simulation and validation execution |
| `beat_signal_generation.py` | Beat signal generation based on target distance and chirp parameters |
| `range_estimation.py` | Windowing, FFT, peak detection and range estimation |
| `signal_impairements.py` | Noise, DC offset and ADC clipping models |
| `validation.py` | Range validation against defined acceptance criteria |
| `observations.md` | Experimental observations and technical explanations |
| `measurement_results/` | Generated measurement plots |

## 7. Getting Started

### Dependencies

- Python 3
- NumPy
- Matplotlib

Install the required libraries:

```bash
pip install numpy matplotlib
```

Execute the simulation and validation:

```bash
python radar_model.py
```

## 8. Current Limitations

- Synthetic beat signals rather than physical RF measurements.
- Stationary, single-target radar model.
- Simplified ADC model without quantization.
- No physical RF frontend or antenna modeling.
- No Doppler processing, angle estimation or CFAR implementation.

## 9. Future Extensions

- Automated impairment detection and fault injection validation.
- Systematic characterization across multiple SNR levels.
- DC offset estimation and correction.
- ADC quantization modeling.
- BIST-inspired diagnostic verification.
- Automated regression testing and measurement reporting.
- Integration with physical radar hardware.

## Author

Aman Chauhan

M.Sc. Electrical Engineering and Information Technology

Hochschule Darmstadt