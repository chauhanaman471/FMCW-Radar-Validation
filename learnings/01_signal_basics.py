#This program is designed to demonstrate the basics of signal processing in Python.

#importing the necessary libraries
import numpy as np 
import matplotlib.pyplot as plt

#defining signal parameters
sine_amplitude = 2.0 #in Volts
sine_frequency = 100 #in Hertz
#time period of sine wave = 1/frequency = 1/100 = 0.01 seconds
sine_phase = 0 #in degrees

#defining time and sampling parameters
sampling_frequency = 10_000 #in samples per second 
#in one second, we will have 10,000 samples 
total_time = 0.03 #in seconds
#since we are having a total time of 0.03 seconds, i.e. 3 cycles of the sine waves
#so in one second we have 10000 samples, in 0.03 seconds we will have 300 samples

#we will create arrays for time and the sine wave (both will have 300 elements)
#creating time array
time = np.arange(0, total_time, 1/sampling_frequency)

#converting phase from degrees to radians
phase_radians = np.deg2rad(sine_phase)

#generating the sine wave signal
#sine = A * sin(2πft + φ)
sine_wave = sine_amplitude * np.sin(2 * np.pi * sine_frequency * time + phase_radians) 

#Calculating the values 
voltage_peak_to_peak = np.max(sine_wave) - np.min(sine_wave)
voltage_rms = np.sqrt(np.mean(sine_wave**2))

#Printing the calculated values
print(f"Peak-to-Peak Voltage: {voltage_peak_to_peak:.2f} V")
print(f"RMS Voltage: {voltage_rms:.2f} V")
print(f"Frequency: {sine_frequency} Hz")
print(f"Phase: {sine_phase} degrees")

#Plotting the sine wave signal
plt.figure(figsize=(10, 4))
plt.plot(time, sine_wave, label='Sine Wave', color='blue')
plt.title('Sine Wave Signal')
plt.xlabel('Time (seconds)')
plt.ylabel('Amplitude (Volts)')
plt.grid(True)
plt.legend()
#Displaying the plot
plt.show()
#Saving the plot as an image file 
plt.savefig('sine_wave_signal.png')
