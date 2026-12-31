package com.hydra21.ds2r.core.domain;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.hydra21.ds2r.core.domain.ScientificEvidence.EvidenceLevel;
import com.hydra21.ds2r.core.domain.ScientificEvidence.ExecutionLifecycle;
import com.hydra21.ds2r.core.domain.ScientificEvidence.PhysicalOrigin;
import com.hydra21.ds2r.core.domain.ScientificEvidence.ScientificOutcome;
import com.hydra21.ds2r.core.domain.ScientificEvidence.TechnicalSignalQuality;
import java.util.List;
import java.util.Optional;
import java.util.OptionalDouble;
import org.junit.jupiter.api.Test;

class Ds2rCoreDomainInvariantsTest {

    @Test
    void neutralHydrogen21cmUsesCanonicalHellwigRestFrequency() {
        SpectralTransition hi = SpectralTransition.neutralHydrogen21cm();
        assertEquals("HI-1420", hi.transitionId());
        assertEquals(1_420_405_751.768, hi.restFrequencyHz(), 1e-6);
        assertEquals(0.002, hi.restFrequencyUncertaintyHz().orElseThrow(), 1e-9);
        assertTrue(hi.verifiedPrimarySource());
    }

    @Test
    void spectralTransitionRejectsNonPositiveFrequency() {
        assertThrows(IllegalArgumentException.class, () -> new SpectralTransition(
                "BAD-0", "HI", "F=1->0", 0.0, OptionalDouble.empty(), "NIST", false
        ));
    }

    @Test
    void channelStateDefinesExactlySixStates() {
        assertEquals(6, ChannelState.values().length);
    }

    @Test
    void scientificEvidenceEnforcesFourAxesAndBlocksInvalidPromotions() {
        // Clipping / INCONCLUSIVE (e.g., hydra21-e2e-002): cannot promote
        ScientificEvidence inconclusive = new ScientificEvidence(
                "ev-clip-1", 1, Optional.empty(),
                ExecutionLifecycle.COMPLETED,
                TechnicalSignalQuality.DEGRADED,
                ScientificOutcome.INCONCLUSIVE,
                EvidenceLevel.NONE,
                PhysicalOrigin.SYNTHETIC,
                false
        );
        assertFalse(inconclusive.canPromoteTo(EvidenceLevel.SIGNAL_DETECTED));

        // NO_CANDIDATE is valid execution, not failure, yet cannot promote
        ScientificEvidence noCandidate = new ScientificEvidence(
                "ev-nocand-1", 1, Optional.empty(),
                ExecutionLifecycle.COMPLETED,
                TechnicalSignalQuality.OK,
                ScientificOutcome.NO_CANDIDATE,
                EvidenceLevel.NONE,
                PhysicalOrigin.SKY_OBSERVATION,
                true
        );
        assertFalse(noCandidate.canPromoteTo(EvidenceLevel.SIGNAL_DETECTED));

        // Synthetic candidate can reach SIGNAL_DETECTED/SPECTRAL_CANDIDATE in regression,
        // but is permanently blocked from SPECTRAL_LINE_IDENTIFIED / VALIDATED_RESULT
        ScientificEvidence syntheticCand = new ScientificEvidence(
                "ev-syn-2", 2, Optional.of("a".repeat(64)),
                ExecutionLifecycle.COMPLETED,
                TechnicalSignalQuality.OK,
                ScientificOutcome.CANDIDATE,
                EvidenceLevel.SPECTRAL_CANDIDATE,
                PhysicalOrigin.SYNTHETIC,
                true
        );
        assertFalse(syntheticCand.canPromoteTo(EvidenceLevel.SPECTRAL_LINE_IDENTIFIED));

        // Real sky observation can reach SPECTRAL_LINE_IDENTIFIED (G-SCI-3),
        // while G-SCI-4/G-SCI-5 remain blocked as PENDENTE_DE_PROTOCOLO_EXPERIMENTAL
        ScientificEvidence skyCand = new ScientificEvidence(
                "ev-sky-2", 2, Optional.of("b".repeat(64)),
                ExecutionLifecycle.COMPLETED,
                TechnicalSignalQuality.OK,
                ScientificOutcome.CANDIDATE,
                EvidenceLevel.SPECTRAL_CANDIDATE,
                PhysicalOrigin.SKY_OBSERVATION,
                true
        );
        assertTrue(skyCand.canPromoteTo(EvidenceLevel.SPECTRAL_LINE_IDENTIFIED));

        ScientificEvidence skyIdentified = new ScientificEvidence(
                "ev-sky-3", 3, Optional.of("c".repeat(64)),
                ExecutionLifecycle.COMPLETED,
                TechnicalSignalQuality.OK,
                ScientificOutcome.CANDIDATE,
                EvidenceLevel.SPECTRAL_LINE_IDENTIFIED,
                PhysicalOrigin.SKY_OBSERVATION,
                true
        );
        assertFalse(skyIdentified.canPromoteTo(EvidenceLevel.SCIENTIFIC_INTERPRETATION));
    }

    @Test
    void spectralProfileCreatesImmutableTransitionList() {
        SpectralProfile profile = new SpectralProfile(
                "HI-GALACTIC-DRAFT-V1",
                "Neutral Hydrogen Galactic Draft",
                List.of("HI-1420"),
                "LSRK",
                "RADIO",
                OptionalDouble.of(2_000_000.0)
        );
        assertEquals(List.of("HI-1420"), profile.transitionIds());
    }
}
