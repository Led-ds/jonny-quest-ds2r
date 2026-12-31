package com.hydra21.ds2r.core.domain;

import java.util.Objects;
import java.util.Optional;

/**
 * Immutable scientific evidence record enforcing the four orthogonal axes
 * approved in DEC-DS2R-003 (Alt. B) and ADR-DS2R-004 (ACCEPTED).
 */
public record ScientificEvidence(
        String evidenceId,
        int appendOnlyRevision,
        Optional<String> parentEvidenceSha256,
        ExecutionLifecycle executionLifecycle,
        TechnicalSignalQuality technicalSignalQuality,
        ScientificOutcome scientificOutcome,
        EvidenceLevel evidenceLevel,
        PhysicalOrigin physicalOrigin,
        boolean scientificallyValid
) {
    /** Axis 1 — Operational execution lifecycle. */
    public enum ExecutionLifecycle {
        STAGING, COMPLETED, FAILED, CANCELLED
    }

    /** Axis 2 — Technical signal quality (maps to analysis/1 operational_status). */
    public enum TechnicalSignalQuality {
        OK, DEGRADED, FAILED
    }

    /** Axis 3 — Scientific analysis outcome (maps to analysis/1 scientific_outcome). */
    public enum ScientificOutcome {
        CANDIDATE, NO_CANDIDATE, INCONCLUSIVE
    }

    /** Axis 4 — Progressive scientific evidence level (gates G-SCI-1..5). */
    public enum EvidenceLevel {
        NONE(0),
        SIGNAL_DETECTED(1),
        SPECTRAL_CANDIDATE(2),
        SPECTRAL_LINE_IDENTIFIED(3),
        SCIENTIFIC_INTERPRETATION(4),
        VALIDATED_RESULT(5);

        private final int rank;

        EvidenceLevel(int rank) {
            this.rank = rank;
        }

        public int rank() {
            return rank;
        }
    }

    /** Orthogonal physical origin dimension (DEC-DS2R-002 Alt. B). */
    public enum PhysicalOrigin {
        SYNTHETIC, LABORATORY_BENCH, SKY_OBSERVATION, UNKNOWN
    }

    public ScientificEvidence {
        Objects.requireNonNull(evidenceId, "evidenceId must not be null");
        Objects.requireNonNull(parentEvidenceSha256, "parentEvidenceSha256 must not be null");
        Objects.requireNonNull(executionLifecycle, "executionLifecycle must not be null");
        Objects.requireNonNull(technicalSignalQuality, "technicalSignalQuality must not be null");
        Objects.requireNonNull(scientificOutcome, "scientificOutcome must not be null");
        Objects.requireNonNull(evidenceLevel, "evidenceLevel must not be null");
        Objects.requireNonNull(physicalOrigin, "physicalOrigin must not be null");

        if (evidenceId.isBlank()) {
            throw new IllegalArgumentException("evidenceId must not be blank");
        }
        if (appendOnlyRevision < 1) {
            throw new IllegalArgumentException("appendOnlyRevision must be >= 1");
        }
        if (appendOnlyRevision > 1 && parentEvidenceSha256.isEmpty()) {
            throw new IllegalArgumentException("append-only revisions > 1 must reference parentEvidenceSha256");
        }
    }

    /**
     * Evaluates whether promotion to target level is structurally allowed under F0/F1 rules.
     * Note: G-SCI-4 (SCIENTIFIC_INTERPRETATION) and G-SCI-5 (VALIDATED_RESULT) remain
     * PENDENTE_DE_PROTOCOLO_EXPERIMENTAL and cannot be auto-promoted here.
     */
    public boolean canPromoteTo(EvidenceLevel target) {
        Objects.requireNonNull(target, "target must not be null");
        if (target.rank() != this.evidenceLevel.rank() + 1) {
            return false;
        }
        if (this.executionLifecycle != ExecutionLifecycle.COMPLETED) {
            return false;
        }
        if (this.technicalSignalQuality == TechnicalSignalQuality.FAILED) {
            return false;
        }
        if (!this.scientificallyValid) {
            return false;
        }
        if (this.scientificOutcome != ScientificOutcome.CANDIDATE) {
            return false;
        }
        if (target.rank() >= EvidenceLevel.SPECTRAL_LINE_IDENTIFIED.rank()
                && this.physicalOrigin == PhysicalOrigin.SYNTHETIC) {
            return false;
        }
        // G-SCI-4 and G-SCI-5 remain PENDENTE_DE_PROTOCOLO_EXPERIMENTAL (DEC-DS2R-003 Cond. 4).
        if (target == EvidenceLevel.SCIENTIFIC_INTERPRETATION
                || target == EvidenceLevel.VALIDATED_RESULT) {
            return false;
        }
        return true;
    }
}
