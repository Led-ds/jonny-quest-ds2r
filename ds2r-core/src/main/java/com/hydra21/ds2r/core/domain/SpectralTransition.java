package com.hydra21.ds2r.core.domain;

import java.util.Objects;
import java.util.OptionalDouble;

/**
 * Immutable domain model for a nominal spectral transition (F1 / DEC-DS2R-009 Alt. B).
 */
public record SpectralTransition(
        String transitionId,
        String species,
        String quantumTransition,
        double restFrequencyHz,
        OptionalDouble restFrequencyUncertaintyHz,
        String primarySource,
        boolean verifiedPrimarySource
) {
    public SpectralTransition {
        Objects.requireNonNull(transitionId, "transitionId must not be null");
        Objects.requireNonNull(species, "species must not be null");
        Objects.requireNonNull(quantumTransition, "quantumTransition must not be null");
        Objects.requireNonNull(restFrequencyUncertaintyHz, "restFrequencyUncertaintyHz must not be null");
        Objects.requireNonNull(primarySource, "primarySource must not be null");

        if (transitionId.isBlank()) {
            throw new IllegalArgumentException("transitionId must not be blank");
        }
        if (species.isBlank()) {
            throw new IllegalArgumentException("species must not be blank");
        }
        if (!Double.isFinite(restFrequencyHz) || restFrequencyHz <= 0.0) {
            throw new IllegalArgumentException("restFrequencyHz must be finite and strictly positive");
        }
        if (restFrequencyUncertaintyHz.isPresent()) {
            double sigma = restFrequencyUncertaintyHz.getAsDouble();
            if (!Double.isFinite(sigma) || sigma < 0.0) {
                throw new IllegalArgumentException("restFrequencyUncertaintyHz must be finite and >= 0");
            }
        }
    }

    /**
     * Canonical neutral hydrogen 21 cm hyperfine transition (Hellwig et al. 1970; NIST/Splatalogue).
     */
    public static SpectralTransition neutralHydrogen21cm() {
        return new SpectralTransition(
                "HI-1420",
                "HI",
                "1 2S1/2, F=1->0",
                1_420_405_751.768,
                OptionalDouble.of(0.002),
                "Hellwig et al. (1970), IEEE Trans. Instrum. Meas. IM-19(4), 200-209; NIST/Splatalogue",
                true
        );
    }
}
