# This project models a single-target automotive FMCW radar.
# The radar transmits a linear frequency chirp and receives a delayed,
# frequency-shifted copy reflected from the target. Mixing the transmitted
# and received signals produces a low-frequency beat signal, whose frequency
# is used to estimate the target range.

import numpy as np
import matplotlib.pyplot as plt

from beat_signal_generation import generate_beat_signal
from range_estimation import range_estimation
from signal_impairements import add_impairement_noise
from signal_impairements import add_impairement_dc_offset
from signal_impairements import add_impairement_adc_clipping

from validation import nominal_range_estimation

# Define the transmit chirp parameters:
# 77-78 GHz is a typical automotive radar band, and B / T is the chirp slope S.
chirp_amplitude = 0.5  # Peak amplitude of the chirp, in volts
chirp_start_frequency = 77e9  # Starting frequency, in Hz
chirp_end_frequency = 78e9  # Ending frequency, in Hz
chirp_bandwidth = chirp_end_frequency - chirp_start_frequency  # B, in Hz
chirp_duration = 50e-6  # Chirp duration T, in seconds

# The ADC digitizes the beat signal, not the 77-78 GHz carrier.
ADC_sampling_frequency = 20e6  # Samples per second
chirp_slope = chirp_bandwidth / chirp_duration  # S = B / T, in Hz/s

# ADC samples are retained only during the chirp interval.
num_ADC_samples = round(ADC_sampling_frequency * chirp_duration)

# Time axis: each sample occurs 1 / ADC_sampling_frequency seconds apart.
time = np.arange(num_ADC_samples) / ADC_sampling_frequency

# Linear chirp frequency: f_tx(t) = f_start + S * t.
transmitter_frequency_instantaneous = chirp_start_frequency + chirp_slope * time

print(f"Chirp Slope: {chirp_slope:.2e} Hz/s")
print(f"Number of ADC Samples: {num_ADC_samples}")

# Assume a stationary target 30 meters from the radar.
# The transmitted wave travels to the target and back, so the round-trip
# distance is 2R and the propagation delay is tau = 2R / c.
target_distance = 30.07  # Range R, in meters

# Generate the sinusoidal beat signal and its associated frequency/delay/amplitude.
beat_signal, beat_frequency, propagation_delay, beat_amplitude = generate_beat_signal(target_distance, chirp_slope, time)

# The received chirp has the same slope but is delayed by propagation_delay.
# Frequency after the delay: f_rx(t) = f_start + S * (t - tau).
received_frequency_instantaneous = chirp_start_frequency + chirp_slope * (time - propagation_delay)
# There is no received signal before the reflected copy reaches the radar.
received_frequency_instantaneous[time < propagation_delay] = np.nan

print(f"Propagation Delay : {propagation_delay: .2e} seconds")
print(f"Target Distance : {target_distance} meters")

# Adding modelled AWGN with snr_db = 10

# beat_signal = add_impairement_noise(beat_signal,snr_dB=10)

# Adding modelled dc offset 
# beat_signal = add_impairement_dc_offset(beat_signal,0.8)
# This shifts the signal by 0.8

# print(f"Beat signal Amplitude: {beat_amplitude} volts")
# Adding ADC Clipping 
# beat_signal = add_impairement_adc_clipping(beat_signal)

# Estimate range by locating the strongest frequency component in the beat
# signal. The FFT converts the time-domain ADC samples into frequency bins.
actual_target_distance, actual_beat_frequency, fft_frequency_bins, fft_magnitude = range_estimation(
    beat_signal,
    ADC_sampling_frequency,
    chirp_slope,
)

print(f"Expected Beat Frequency: {beat_frequency:.2f} Hz")
print(f"Detected Beat Frequency: {actual_beat_frequency:.2f} Hz")
print(f"Estimated Target Distance: {target_distance:.2f} m")
print(f"Actual Target Distance: {actual_target_distance:.2f} m")

# Running validation testcases to verify the results with the defined acceptance values
range_result = nominal_range_estimation(actual_target_distance,target_distance) 

# Running validation testcase to verify range estimation algorithm meets specified accuracy for multiple targets
target_distances_array = [5, 15, 30, 30.07, 45, 60, 74]

for current_target_distance in target_distances_array :
    beat_signal, _, _, _ = generate_beat_signal(current_target_distance,chirp_slope,time)
    estimated_target_distance, _, _, _ = range_estimation(beat_signal, ADC_sampling_frequency, chirp_slope)
    range_result = nominal_range_estimation(current_target_distance, estimated_target_distance)


"""
# Plot frequency versus time to visualize the delay between the chirp copies.
plt.figure(figsize=(10, 6))
plt.plot(time * 1e6, transmitter_frequency_instantaneous / 1e9, color='blue')
plt.plot(time * 1e6, received_frequency_instantaneous / 1e9, linestyle='--', color='red')
plt.xlabel('Time (μs)')
plt.ylabel('Frequency (GHz)')
plt.title('Instantaneous Frequency')
plt.legend(['Transmitted Chirp Signal', 'Received Chirp Signal'])
plt.grid(True)
plt.tight_layout()
plt.savefig('transmitted_received_chirp_signal_Range_30_ADC_Clipping_Amp=1.5.png')
plt.show()

# Plot the ADC samples of the mixed, low-frequency beat waveform.
plt.figure(figsize=(10, 4))
plt.plot(time * 1e6, beat_signal, color='green', marker='o', markersize=3)
plt.xlabel('Time (μs)')
plt.ylabel('Amplitude (Volts)')
plt.title('Beat Signal')
plt.grid(True)
plt.tight_layout()
plt.savefig('beat_signal_Range_30_ADC_Clipping_Amp=1.5.png', dpi=150)
plt.xlim(0, 2)
plt.show()

# The FFT peak identifies the detected beat frequency.
plt.figure(figsize=(10, 4))
plt.plot(fft_frequency_bins / 1e6, fft_magnitude, color='purple')
plt.xlabel('Frequency (MHz)')
plt.ylabel('Magnitude')
plt.title('FFT Spectrum of Beat Signal')
plt.grid(True)
plt.tight_layout()
plt.savefig('fft_spectrum_beat_signal_Range_30_ADC_Clipping_Amp=1.5.png', dpi=150)
#plt.xlim(3.8, 4.2)
plt.show()
"""
