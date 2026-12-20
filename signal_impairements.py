# This python file represents signal chain impairements 
# These impairements can be due to multiple reasons like electronics used in the system and they make signal not so perfect
# Noise : Adds random fluctuation to the signal
# DC offset : Shifts the voltage level
# Clipping : Saturates the Amplitude

# Noise : Random unwanted fluctuation to the signal 
# Sensitive equipments detect random small voltage fluctuations caused by electronic component themselves
# In Frequency domain, this noise is spread across all the bins which is called as noise floor
# Our motto is noise floor should be as low as possible
# If our noise floor is higher: A weak reflection from a target can be interpreted as a noise and would be indistinguishable 
# How we quantify noise: Using SNR (Signal-to-Noise-Ratio)
# SNR (in dB) = 10log10(Signal_Power_in_dB/Noise_Power_in_dB) 
# Higher value of SNR means signal power is higher than noise power 
# import necessary libraries
import numpy as np

# we will model AWGN (Additive White Gaussian Noise)
# The specified snr showcase the noise power 
# seed value is an initial value used to start a pseudo random number generator
def add_impairement_noise (beat_signal, snr_dB, seed_value_prng = 42):
    signal_power = np.mean(beat_signal ** 2)
    snr_linear = 10 **(snr_dB/10)
    noise_power = signal_power / snr_linear
    noise_std = np.sqrt(noise_power)
    random_value = np.random.default_rng(seed_value_prng)
    noise = random_value.normal(0,noise_std,len(beat_signal))
    return (beat_signal+noise)

# DC Offset: Shifts the voltage level
# Ideally, the beat signal swings around zero volts
# Due to presence of Amplifiers, mixers, analog components etc, a constant voltage is introduced sometimes
# In Time domain: shifts the entire signal vertically, keeping the frequency constant
# In Frequency domain: creates a constant voltage with frequency = 0 Hz i.e. Additional component at 0th bin
# Mathematically x_measured(t) = A cos(wt+phi) + DC_offset

def add_impairement_dc_offset(beat_signal, dc_offset_voltage):
    return (beat_signal + dc_offset_voltage)

# ADC Clipping: Saturates the Amplitude 
# When the signal voltage level exceeds the ADC min and ADC maximum voltage range, the signal gets clipped off
# We need to make sure the input voltage range of beat signal should be within the ADC voltage range

def add_impairement_adc_clipping(beat_signal,min_adc_voltage = -1.0, max_adc_voltage = 1.0):
    return np.clip(beat_signal,min_adc_voltage,max_adc_voltage)