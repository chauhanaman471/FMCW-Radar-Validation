# Agenda
# This project is used to demonstrate Automotive FMCW Radar where the transmitted signal is a chirp signal
# The received signal is a delayed version of the transmitted signal
# delay is proportional to the distance of the target from the radar. 
# The frequency difference between the transmitted and received signals is used to calculate the distance of the target.
# This frequency difference is called the beat frequency.

#importing the necessary libraries
import numpy as np
import matplotlib.pyplot as plt

#defining chirp signal parameters
chirp_amplitude = 0.5 #in Volts
chirp_start_frequency = 77e9 #in Hertz (77 GHz)
chirp_end_frequency = 78e9 #in Hertz (78 GHz)
chirp_bandwidth = chirp_end_frequency - chirp_start_frequency #in Hertz (1 GHz)
chirp_duration = 50e-6 #in seconds (50 microseconds)

#ADC samples the beat signal i.e. the difference between the transmitted and received signal
ADC_sampling_frequency = 20e6 #in samples per second (20 MHz)

chirp_slope = chirp_bandwidth / chirp_duration #in Hertz per second 2 x 10^13 Hz/s or 20 MHz/µs

#No of ADC samples = ADC_sampling_frequency * chirp_duration
#we will capture samples within the chirp duration
num_ADC_samples = round(ADC_sampling_frequency * chirp_duration)

#creating time array for ADC samples
#Time between two consecutive ADC samples = 1/ADC_sampling_frequency
#Total sampling time = num_ADC_samples * (1/ADC_sampling_frequency) = num_ADC_samples / ADC_sampling_frequency
time = np.arange(num_ADC_samples) / ADC_sampling_frequency

#We will plot the transmitter chirp signal as frequency vs time 
transmitter_frequency_instantaneous = chirp_start_frequency + chirp_slope * time

print(f"Chirp Slope: {chirp_slope:.2e} Hz/s")
print(f"Number of ADC Samples: {num_ADC_samples}")

# Lets assume that the target is at a distance of 30 meters from the radar 
# The signal travels 30m to the target and 30m back to the radar
# Total distance traveled by the signal = 60 meters
# The speed of light is 3 x 10^8 m/s
# Propagation delay = Total distance / speed of light = 60 / (3 * 10**8) seconds = 200 nanoseconds
target_distance = 30 #in meters
speed_of_light = 3e8 #in meters per second
propagation_delay = (2 * target_distance) / speed_of_light #in seconds 
# Received chirp signal is 200 nanoseconds delayed version of the transmitted chirp signal
# received signal arrives at the radar after 200 nanoseconds of the transmitted signal
# at a given instant, the frequency of the received signal is equal to the frequency of the transmitted signal at an earlier time (i.e. 200 nanoseconds ago)
received_frequency_instantaneous = chirp_start_frequency + chirp_slope * (time - propagation_delay)
# if propagation_delay is greater than the time array, then the received signal will be undefined because the transmitted signal has already ended before the received signal arrives at the radar.
received_frequency_instantaneous[time < propagation_delay] = np.nan # Set received frequency to NaN for times before the propagation delay

# printing the propagation delay and target distance
print(f"Propagation Delay : {propagation_delay: .2e} seconds")
print(f"Target Distance : {target_distance} meters")

# generating the beat waveform 
# for a stationary target, the beat frequency is constant and equal to the chirp slope multiplied by the propagation delay
beat_frequency = chirp_slope * propagation_delay #in Hertz
beat_amplitude = 0.5 #in Volts
beat_phase = 0 #in degrees
# converting phase from degrees to radians
phase_radians = np.deg2rad(beat_phase)
# generating the beat signal : x(t) = A * cos(2πfbt + φ)
beat_signal = beat_amplitude * np.cos(2 * np.pi * beat_frequency * time + phase_radians)
# beat signal is only valid for the time when the received signal is valid
# time < propagation_delay, beat signal = 0 because the received signal is not valid yet
beat_signal[time < propagation_delay] = 0 # Set beat signal to 0 for times before the propagation delay

# we will perform FFT on the beat signal to find the beat frequency and hence estimate the target distance
# Since beat signal is a real value signal, we will use rfft which is optimized for real value signals
fft_beat_signal = np.fft.rfft(beat_signal)

# calculating the frequency bins for the FFT 
fft_frequency_bins = np.fft.rfftfreq(num_ADC_samples, d=1/ADC_sampling_frequency)

# calculating the magnitude of the single sided FFT of the beat signal using amplitude normalization
# even though the FFT of a real signal is symmetric, we only need the positive frequencies for analysis
# The magnitude of the FFT is normalized by dividing by the number of samples to get the correct amplitude scaling.
fft_magnitude = np.abs(fft_beat_signal) / num_ADC_samples
fft_magnitude[1:-1] *= 2 # Multiply by 2 to account for the energy in the negative frequencies (except for DC and Nyquist)

# calculating the estimate target distance from the detected beat frequency
# The beat frequency is the frequency at which the FFT magnitude is maximum
detected_beat_frequency = fft_frequency_bins[np.argmax(fft_magnitude)]
# formula for estimating target distance from detected beat frequency: fb = (2 * R * S) / c => R = (fb / S) * (c / 2)
estimated_target_distance = (detected_beat_frequency / chirp_slope) * (speed_of_light / 2) # in meters
print(f"Expected Beat Frequency: {beat_frequency:.2f} Hz")
print(f"Detected Beat Frequency: {detected_beat_frequency:.2f} Hz")
print(f"Estimated Target Distance: {estimated_target_distance:.2f} m")
print(f"Actual Target Distance: {target_distance:.2f} m")

# Plotting the transmitted and received chirp signals
plt.figure(figsize=(10, 6))
plt.plot(time * 1e6, transmitter_frequency_instantaneous/1e9, color = 'blue')  # Convert time to microseconds and frequency to GHz
plt.plot(time * 1e6, received_frequency_instantaneous/1e9, linestyle = '--', color = 'red')  # Convert time to microseconds and frequency to GHz
plt.xlabel('Time (μs)')
plt.ylabel('Frequency (GHz)')
plt.title('Instantaneous Frequency')
plt.legend(['Transmitted Chirp Signal', 'Received Chirp Signal'])
plt.grid(True)
plt.tight_layout()
plt.savefig('transmitted_received_chirp_signal.png')
plt.show()


# plotting the beat signal
plt.figure(figsize=(10, 4))
# the marker is used to show the individual ADC samples of the beat signal
# number of adc samples = num_ADC_samples = 1000
plt.plot(time * 1e6, beat_signal, color = 'green', marker = 'o', markersize = 3)  # Convert time to microseconds
plt.xlabel('Time (μs)')
plt.ylabel('Amplitude (Volts)')
plt.title('Beat Signal')
plt.grid(True)
plt.tight_layout()
plt.savefig('beat_signal.png', dpi=150)
plt.show()

# plotting the FFT spectrum of the beat signal
plt.figure(figsize=(10, 4))
plt.plot(fft_frequency_bins/1e6, fft_magnitude, color = 'purple')  # Convert frequency to MHz
plt.xlabel('Frequency (MHz)')
plt.ylabel('Magnitude')
plt.title('FFT Spectrum of Beat Signal')
plt.grid(True)
plt.tight_layout()
plt.savefig('fft_spectrum_beat_signal.png', dpi=150)
plt.show()
