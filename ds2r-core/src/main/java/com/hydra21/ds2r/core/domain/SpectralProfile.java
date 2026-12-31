package com.hydra21.ds2r.core.domain;

import java.util.List;
import java.util.Objects;
import java.util.OptionalDouble;

/**
 * Immutable domain model for a spectral investigation profile (F1).
 */
public record SpectralProfile(
        String profileId,
        String displayName,
        List<String> transitionIds,
        String targetVelocityFrame,
        String velocityConvention,
        OptionalDouble expectedBandwidthHz
) {
    public SpectralProfile {
        Objects.requireNonNull(profileId, "profileId must not be null");
        Objects.requireNonNull(displayName, "displayName must not be null");
        Objects.requireNonNull(transitionIds, "transitionIds must not be null");
        Objects.requireNonNull(targetVelocityFrame, "targetVelocityFrame must not be null");
        Objects.requireNonNull(velocityConvention, "velocityConvention must not be null");
        Objects.requireNonNull(expectedBandwidthHz, "expectedBandwidthHz must not be null");

        if (profileId.isBlank()) {
            throw new IllegalArgumentException("profileId must not be blank");
        }
        transitionIds = List.copyOf(transitionIds);
        if (expectedBandwidthHz.isPresent()) {
            double bw = expectedBandwidthHz.getAsDouble();
            if (!Double.isFinite(bw) || bw <= 0.0) {
                throw new IllegalArgumentException("expectedBandwidthHz must be finite and strictly positive");
            }
        }
    }
}
