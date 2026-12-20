"""Generate the beat signal for a stationary point target."""

import numpy as np

# Approximate propagation speed of the radar wave in free space.
speed_of_light = 3e8


def generate_beat_signal(
    target_distance,
    chirp_slope,
    time,
    beat_amplitude=0.5,
    beat_phase=0,
):
    """Create a sinusoid whose frequency represents the target range.

    For range R, the round-trip propagation delay is tau = 2R/c.
    The resulting FMCW beat frequency is f_b = S*tau, where S is the chirp slope.
    """
    propagation_delay = (2 * target_distance) / speed_of_light
    beat_frequency = chirp_slope * propagation_delay
    phase_radians = np.deg2rad(beat_phase)
    beat_signal = beat_amplitude * np.cos(
        2 * np.pi * beat_frequency * time + phase_radians
    )

    # No reflected signal exists before the round-trip delay has elapsed.
    beat_signal[time < propagation_delay] = 0
    return beat_signal, beat_frequency, propagation_delay, beat_amplitude
