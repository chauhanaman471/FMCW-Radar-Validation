"""Estimate target range from the sampled FMCW beat signal."""

import numpy as np

speed_of_light = 3e8


def range_estimation(beat_signal, ADC_sampling_frequency, chirp_slope, use_window = True):
    """Return estimated range and the frequency-domain data for plotting.

    A real-valued signal is transformed with rFFT to avoid redundant negative
    frequencies. The largest FFT bin is assumed to be the beat frequency,
    which is converted to range with R = c*f_b/(2*S).

    We will use Hanning Window to reduce the effect of spectral leakage
    """
    no_of_samples = len(beat_signal)
    if use_window == True:
        window = np.hanning(no_of_samples)
    else:
        window = np.ones(no_of_samples)

    windowed_signal = beat_signal * window
    
    fft_beat_signal = np.fft.rfft(windowed_signal)

    frequency_bins = np.fft.rfftfreq(
        no_of_samples,
        1 / ADC_sampling_frequency,
    )
    
    fft_magnitude = np.abs(fft_beat_signal) / np.sum(window)

    # Preserve the energy from negative-frequency bins in the one-sided FFT.
    fft_magnitude[1:-1] *= 2

    peak_index = np.argmax(fft_magnitude)
    estimated_beat_frequency = frequency_bins[peak_index]
    estimated_target_distance = (
        speed_of_light * estimated_beat_frequency
    ) / (2 * chirp_slope)
    return (
        estimated_target_distance,
        estimated_beat_frequency,
        frequency_bins,
        fft_magnitude,
    )
