# Observations

## Experiment 01: Nominal FMCW Range Estimation

### Configuration

- Beat signal amplitude (A): 0.5 V
- Chirp starting frequency: 77 GHz
- Chirp ending frequency: 78 GHz
- Chirp bandwidth (B): 1 GHz
- Chirp duration (T): 50 µs
- ADC sampling frequency (fs): 20 MHz
- Expected target distance (R): 30 m

We assume an ideal linear FMCW chirp with a constant slope.

Chirp slope:

S = B / T = 2 × 10¹³ Hz/s = 20 MHz/µs

Propagation delay:

τ = 2R / c = 200 ns

Expected beat frequency:

fb = S × τ = 4 MHz

According to the Nyquist sampling criterion, the ADC sampling frequency must be greater than twice the highest frequency component of the band-limited beat signal.

### Observations

**Transmitted and received chirps**

`measurement_results/chirp_generation_reception/transmitted_received_chirp_signal_Range_30.png`

The transmitted chirp increases linearly from 77 GHz to 78 GHz. The received chirp is delayed by the round-trip propagation time. The instantaneous frequency difference determines the beat frequency for a stationary target.

**Beat signal**

`measurement_results/beat_signal_generation/beat_signal_Range_30.png`

The generated beat signal has a nominal amplitude of 0.5 V.

Number of ADC samples:

N = fs × T = 1000 samples

FFT observation duration:

Tobs = N / fs = 50 µs

**FFT spectrum**

`measurement_results/FFT/fft_spectrum_beat_signal_Range_30.png`

The dominant FFT peak occurs at 4 MHz, which corresponds to the expected beat frequency.

FFT bin spacing:

Δf = fs / N = 20 kHz

Estimated target distance:

R = (c × fb) / (2 × S) = 30 m

The estimated target distance matches the expected target distance.

### Spectral leakage and windowing

In our simulation, the beat signal is zero before the reflected signal arrives. Consequently, the acquired waveform is not a continuous sinusoid throughout the observation interval.

This contributes to spectral leakage. In a real radar, additional effects such as oscillator phase noise can also produce spectral spreading.

Spectral leakage from strong reflections can mask weaker target reflections.

To reduce distant spectral leakage, a Hann window is applied before performing the FFT. The window gradually increases from zero to one and decreases back to zero.

The trade-off is that windowing broadens the main spectral peak while suppressing distant sidelobes.

## Experiment 02: Off-Bin Frequency Estimation

The target distance is changed to 30.07 m while keeping the remaining configuration unchanged.

Expected beat frequency:

fb = (2 × S × R) / c ≈ 4.00933 MHz

However, the FFT bin spacing remains 20 kHz. Therefore, the exact beat frequency lies between two FFT bins.

The nearest FFT bin is located at 4 MHz, resulting in an estimated distance of 30 m.

Absolute range error:

|30.07 − 30| = 0.07 m

Theoretical range resolution:

ΔR = c / (2 × B) = 0.15 m

This experiment demonstrates the limitation of estimating range using discrete FFT peak bins without peak interpolation.

## Experiment 03: Noise Impairment

Additive white Gaussian noise is introduced into the beat signal, and its behavior is observed at different SNR values.

SNR(dB) = 10 × log10(Psignal / Pnoise)

As SNR increases, the noise power decreases relative to the signal power.

In the FFT spectrum, noise energy is distributed across frequency bins, producing a noise floor.

A higher noise floor can mask weaker target reflections and potentially degrade target detection and range estimation.

This experiment demonstrates the importance of maintaining sufficient SNR throughout the radar signal chain.

## Experiment 04: ADC Clipping

ADC clipping is introduced as an impairment using an assumed ADC input voltage range of −1 V to +1 V.

With a beat signal amplitude of 0.5 V, the signal remains within the supported voltage range, and no clipping occurs.

When the amplitude is increased to 1.5 V, samples exceeding the ADC limits are saturated, resulting in waveform distortion.

### Harmonic generation and aliasing

Clipping is a nonlinear operation that introduces additional frequency components called harmonics.

Ideal symmetric clipping of a zero-centered sinusoidal waveform generates odd harmonics.

For a fundamental beat frequency of 4 MHz:

- Third harmonic: 12 MHz
- Fifth harmonic: 20 MHz
- Seventh harmonic: 28 MHz

Since the ADC sampling frequency is 20 MHz, the Nyquist frequency is 10 MHz.

The third harmonic lies beyond the Nyquist frequency and aliases to:

falias = |20 − 12| = 8 MHz

An unwanted spectral component is observed at 8 MHz, consistent with aliasing of odd harmonics. Higher harmonics may also contribute to this component.

The individual harmonic contributions have not been independently isolated.

This experiment demonstrates that even if the dominant beat frequency is correctly estimated, nonlinear distortion can introduce unwanted spectral components that could potentially result in false target detections.

## Experiment 05: DC Offset

A constant DC offset is introduced into the beat signal:

x(t) = A cos(ωt) + Vdc

DC offset in real radar hardware can originate from amplifier offsets, ADC imperfections or LO leakage and self-mixing.

### Time-domain observation

Adding a DC offset shifts the average voltage of the beat signal without changing its original oscillation frequency.

### Frequency-domain observation

Before windowing, a constant DC offset corresponds to a frequency of 0 Hz.

However, the Hann window multiplies the entire beat signal, including its DC offset.

Since the Hann window gradually increases from zero to one and returns to zero, the originally constant DC voltage becomes a time-varying waveform after multiplication.

This resulting waveform resembles an inverted cosine shifted upwards. It contains a constant component and an oscillating component that completes approximately one cycle during the observation duration of 50 µs.

The frequency of this oscillating component is approximately:

f = 1 / Tobs = 20 kHz

This explains why the DC offset also produces a component in the neighboring FFT bin.

When the DC offset is sufficiently large, these spectral components can become stronger than the actual beat frequency.

During experimentation, a dominant component at 20 kHz was observed, resulting in an incorrect estimated distance of 0.15 m instead of 30 m.

### Proposed mitigation

Estimate the DC offset using the mean of the acquired samples and subtract it before applying the Hann window and performing the FFT.

The original measured offset should be retained for diagnostic purposes.

This correction must be applied carefully in real radar systems because it can affect very low-frequency target information.

## Experiment 06: Automated Range Validation

A requirements-based validation function was implemented to compare the expected and estimated target distances.

Acceptance criterion:

Absolute range error ≤ 0.15 m

The range estimation algorithm was evaluated at the following target distances:

- 5 m
- 15 m
- 30 m
- 30.07 m
- 45 m
- 60 m
- 74 m

All tested distances passed the defined acceptance criterion under nominal simulated conditions.

This demonstrates automated validation across multiple operating points rather than verification at a single nominal target distance.

## Current Limitations

- Synthetic beat signal generation rather than physical RF measurements.
- Stationary, single-target model.
- Simplified ADC saturation model without ADC quantization.
- Automated impairment diagnostics and calibration remain future extensions.
- Doppler processing, angle estimation and CFAR are outside the current project scope.