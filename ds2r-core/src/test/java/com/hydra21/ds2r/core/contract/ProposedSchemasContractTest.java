package com.hydra21.ds2r.core.contract;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.HexFormat;
import java.util.Iterator;
import java.util.List;
import java.util.Set;
import java.util.regex.Pattern;
import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;

/**
 * Offline contract test suite validating the three proposed F1 JSON Schemas
 * in ../schemas/proposed/ (valid cases, invalid cases, additionalProperties: false,
 * required fields, explicit null semantics, and DAG acyclic / no-self-hash invariant).
 */
class ProposedSchemasContractTest {

    private static final ObjectMapper MAPPER = new ObjectMapper();
    private static final Path SCHEMAS_DIR = Path.of("..", "schemas", "proposed").normalize();

    private static JsonNode transitionSchema;
    private static JsonNode profileSchema;
    private static JsonNode sidecarSchema;

    @BeforeAll
    static void loadSchemas() throws IOException {
        transitionSchema = MAPPER.readTree(Files.readString(SCHEMAS_DIR.resolve("spectral-transition.v1.schema.json")));
        profileSchema = MAPPER.readTree(Files.readString(SCHEMAS_DIR.resolve("spectral-profile.v1.schema.json")));
        sidecarSchema = MAPPER.readTree(Files.readString(SCHEMAS_DIR.resolve("ds2r-sidecar-envelope.v1.schema.json")));
    }

    @Test
    void allProposedSchemasDeclareDraft202012AndAdditionalPropertiesFalse() {
        for (JsonNode schema : List.of(transitionSchema, profileSchema, sidecarSchema)) {
            assertEquals("https://json-schema.org/draft/2020-12/schema", schema.path("$schema").asText());
            assertTrue(schema.has("additionalProperties") && !schema.get("additionalProperties").asBoolean());
        }
    }

    // ------------------------------------------------------------------
    // 1. spectral-transition.v1.schema.json
    // ------------------------------------------------------------------

    @Test
    void spectralTransitionAcceptsValidCanonicalAndExplicitNullUncertainty() throws IOException {
        JsonNode validHi = MAPPER.readTree("""
                {
                  "schema_version": "ds2r.spectral-transition/v1-proposed",
                  "transition_id": "HI-1420",
                  "species": "HI",
                  "quantum_transition": "1 2S1/2, F=1->0",
                  "rest_frequency_hz": 1420405751.768,
                  "rest_frequency_uncertainty_hz": 0.002,
                  "primary_source": {
                    "catalog_name": "NIST/Splatalogue",
                    "reference": "Hellwig et al. (1970), IEEE Trans. Instrum. Meas. IM-19(4), 200-209",
                    "accessed_utc": "2026-12-31T14:15:00Z"
                  },
                  "verification_status": "VERIFIED_PRIMARY_SOURCE"
                }
                """);
        assertEquals(List.of(), validateAgainstSchema(validHi, transitionSchema, "$"));

        // Explicit null uncertainty & accessed_utc are valid when pending verification
        ObjectNode validNullUncertainty = (ObjectNode) validHi.deepCopy();
        validNullUncertainty.putNull("rest_frequency_uncertainty_hz");
        validNullUncertainty.put("verification_status", "PENDING_PRIMARY_VERIFICATION");
        ((ObjectNode) validNullUncertainty.get("primary_source")).putNull("accessed_utc");
        assertEquals(List.of(), validateAgainstSchema(validNullUncertainty, transitionSchema, "$"));
    }

    @Test
    void spectralTransitionRejectsMissingRequiredExtraPropsAndNonPositiveFrequency() throws IOException {
        ObjectNode base = (ObjectNode) MAPPER.readTree("""
                {
                  "schema_version": "ds2r.spectral-transition/v1-proposed",
                  "transition_id": "OH-1665",
                  "species": "OH",
                  "quantum_transition": "2Pi3/2, J=3/2, F=1->1",
                  "rest_frequency_hz": 1665401800.0,
                  "rest_frequency_uncertainty_hz": 200.0,
                  "primary_source": {
                    "catalog_name": "NIST Lovas",
                    "reference": "Splatalogue/NRAO-CASA",
                    "accessed_utc": null
                  },
                  "verification_status": "VERIFIED_PRIMARY_SOURCE"
                }
                """);

        // additionalProperties: false
        ObjectNode withExtra = base.deepCopy();
        withExtra.put("unexpected_field", true);
        assertFalse(validateAgainstSchema(withExtra, transitionSchema, "$").isEmpty());

        // Missing required field
        ObjectNode missingSpecies = base.deepCopy();
        missingSpecies.remove("species");
        assertFalse(validateAgainstSchema(missingSpecies, transitionSchema, "$").isEmpty());

        // exclusiveMinimum: 0 on rest_frequency_hz
        ObjectNode zeroFreq = base.deepCopy();
        zeroFreq.put("rest_frequency_hz", 0.0);
        assertFalse(validateAgainstSchema(zeroFreq, transitionSchema, "$").isEmpty());

        // Negative uncertainty
        ObjectNode negSigma = base.deepCopy();
        negSigma.put("rest_frequency_uncertainty_hz", -0.1);
        assertFalse(validateAgainstSchema(negSigma, transitionSchema, "$").isEmpty());
    }

    // ------------------------------------------------------------------
    // 2. spectral-profile.v1.schema.json
    // ------------------------------------------------------------------

    @Test
    void spectralProfileAcceptsValidProfilesAndExplicitNullBandwidth() throws IOException {
        JsonNode validHiProfile = MAPPER.readTree("""
                {
                  "schema_version": "ds2r.spectral-profile/v1-proposed",
                  "profile_id": "HI-GALACTIC-DRAFT-V1",
                  "display_name": "Neutral Hydrogen Galactic Draft",
                  "profile_scope": "SCIENTIFIC_DESIGN_STUDY",
                  "transition_ids": ["HI-1420"],
                  "target_velocity_frame": "LSRK",
                  "velocity_convention": "RADIO",
                  "expected_bandwidth_hz": 2000000.0,
                  "experimental_status": "REQUIRES_PROTOCOL_VALIDATION"
                }
                """);
        assertEquals(List.of(), validateAgainstSchema(validHiProfile, profileSchema, "$"));

        ObjectNode validNullBw = (ObjectNode) validHiProfile.deepCopy();
        validNullBw.putNull("expected_bandwidth_hz");
        validNullBw.put("profile_scope", "SYNTHETIC_REGRESSION");
        validNullBw.putArray("transition_ids");
        assertEquals(List.of(), validateAgainstSchema(validNullBw, profileSchema, "$"));
    }

    @Test
    void spectralProfileRejectsInvalidEnumDuplicateTransitionsAndExtraProps() throws IOException {
        ObjectNode base = (ObjectNode) MAPPER.readTree("""
                {
                  "schema_version": "ds2r.spectral-profile/v1-proposed",
                  "profile_id": "OH-LBAND-STUDY-V1",
                  "display_name": "OH Quartet Study",
                  "profile_scope": "SCIENTIFIC_DESIGN_STUDY",
                  "transition_ids": ["OH-1612", "OH-1665"],
                  "target_velocity_frame": "LSRK",
                  "velocity_convention": "RADIO",
                  "expected_bandwidth_hz": null,
                  "experimental_status": "DRAFT_PROPOSAL"
                }
                """);

        ObjectNode extraProp = base.deepCopy();
        extraProp.put("extra", 123);
        assertFalse(validateAgainstSchema(extraProp, profileSchema, "$").isEmpty());

        ObjectNode badEnum = base.deepCopy();
        badEnum.put("velocity_convention", "INVALID_CONV");
        assertFalse(validateAgainstSchema(badEnum, profileSchema, "$").isEmpty());

        ObjectNode dupTransitions = base.deepCopy();
        dupTransitions.putArray("transition_ids").add("OH-1665").add("OH-1665");
        assertFalse(validateAgainstSchema(dupTransitions, profileSchema, "$").isEmpty());

        ObjectNode zeroBw = base.deepCopy();
        zeroBw.put("expected_bandwidth_hz", 0.0);
        assertFalse(validateAgainstSchema(zeroBw, profileSchema, "$").isEmpty());
    }

    // ------------------------------------------------------------------
    // 3. ds2r-sidecar-envelope.v1.schema.json + DAG acyclic / no-self-hash
    // ------------------------------------------------------------------

    @Test
    void sidecarEnvelopeAcceptsValidDagPayloadAndExplicitNullFrequencies() throws IOException {
        String validJson = """
                {
                  "schema_version": "ds2r.sidecar-envelope/v1-proposed",
                  "sidecar_id": "sidecar-e2e-002-rev1",
                  "sidecar_kind": "evidence_review",
                  "append_only_revision": 1,
                  "created_utc": "2026-12-31T14:25:00Z",
                  "dag_links": {
                    "analysis_id": "hydra21-e2e-002",
                    "analysis_manifest_sha256": "81c10a854d515702417a426d14da50960fc6a845233cf0aa9a75877849b5372e",
                    "parent_sidecar_sha256": []
                  },
                  "provenance": {
                    "ingestion_modality": "file_iq",
                    "physical_origin": "synthetic",
                    "ancestry_sha256": [
                      "81c10a854d515702417a426d14da50960fc6a845233cf0aa9a75877849b5372e"
                    ]
                  },
                  "frequency_semantics": {
                    "rf_center_frequency_hz": null,
                    "baseband_center_frequency_hz": 0.0,
                    "lo_frequency_hz": null,
                    "null_reasons": {
                      "rf_center_frequency_hz": "not_applicable",
                      "lo_frequency_hz": "not_applicable"
                    }
                  },
                  "payload": {
                    "note": "Synthetic baseband regression sidecar"
                  }
                }
                """;
        JsonNode node = MAPPER.readTree(validJson);
        assertEquals(List.of(), validateAgainstSchema(node, sidecarSchema, "$"));
        assertTrue(isAcyclicNoSelfHash(node, sha256Hex(validJson)));
    }

    @Test
    void sidecarEnvelopeRejectsInvalidFieldsExtraPropsAndSelfHashCycle() throws IOException {
        ObjectNode base = (ObjectNode) MAPPER.readTree("""
                {
                  "schema_version": "ds2r.sidecar-envelope/v1-proposed",
                  "sidecar_id": "sidecar-rev2",
                  "sidecar_kind": "astrophysical_correction",
                  "append_only_revision": 2,
                  "created_utc": "2026-12-31T14:26:00Z",
                  "dag_links": {
                    "analysis_id": "obs-001",
                    "analysis_manifest_sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
                    "parent_sidecar_sha256": [
                      "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
                    ]
                  },
                  "provenance": {
                    "ingestion_modality": "rtlsdr",
                    "physical_origin": "sky_observation",
                    "ancestry_sha256": [
                      "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"
                    ]
                  },
                  "frequency_semantics": {
                    "rf_center_frequency_hz": 1420405751.768,
                    "baseband_center_frequency_hz": 0.0,
                    "lo_frequency_hz": null,
                    "null_reasons": {
                      "lo_frequency_hz": "not_provided"
                    }
                  },
                  "payload": {}
                }
                """);

        // additionalProperties: false at root and nested objects
        ObjectNode extraRoot = base.deepCopy();
        extraRoot.put("forbidden", 1);
        assertFalse(validateAgainstSchema(extraRoot, sidecarSchema, "$").isEmpty());

        ObjectNode extraProv = base.deepCopy();
        ((ObjectNode) extraProv.get("provenance")).put("source_kind_legacy", "rtlsdr");
        assertFalse(validateAgainstSchema(extraProv, sidecarSchema, "$").isEmpty());

        // rf_center_frequency_hz = 0.0 must be rejected (exclusiveMinimum: 0)
        ObjectNode zeroRf = base.deepCopy();
        ((ObjectNode) zeroRf.get("frequency_semantics")).put("rf_center_frequency_hz", 0.0);
        assertFalse(validateAgainstSchema(zeroRf, sidecarSchema, "$").isEmpty());

        // Invalid SHA-256 pattern
        ObjectNode badHash = base.deepCopy();
        ((ObjectNode) badHash.get("dag_links")).put("analysis_manifest_sha256", "not-a-sha256");
        assertFalse(validateAgainstSchema(badHash, sidecarSchema, "$").isEmpty());

        // Empty ancestry_sha256 (minItems: 1)
        ObjectNode emptyAncestry = base.deepCopy();
        ((ObjectNode) emptyAncestry.get("provenance")).putArray("ancestry_sha256");
        assertFalse(validateAgainstSchema(emptyAncestry, sidecarSchema, "$").isEmpty());

        // DAG no-self-hash invariant: if own hash appears in parent_sidecar_sha256 -> cycle rejected
        String selfHash = "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb";
        assertFalse(isAcyclicNoSelfHash(base, selfHash));

        // DAG invariant: parent_sidecar_sha256 cannot equal analysis_manifest_sha256
        ObjectNode manifestInParents = base.deepCopy();
        ((ObjectNode) manifestInParents.get("dag_links"))
                .putArray("parent_sidecar_sha256")
                .add("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa");
        assertFalse(isAcyclicNoSelfHash(manifestInParents, "dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd"));
    }

    // ------------------------------------------------------------------
    // Minimal Draft 2020-12 structural validator + DAG cycle check
    // ------------------------------------------------------------------

    private static boolean isAcyclicNoSelfHash(JsonNode envelope, String envelopeSha256) {
        JsonNode links = envelope.path("dag_links");
        String manifestHash = links.path("analysis_manifest_sha256").asText();
        if (manifestHash.equals(envelopeSha256)) {
            return false;
        }
        Set<String> seenParents = new HashSet<>();
        for (JsonNode parent : links.path("parent_sidecar_sha256")) {
            String p = parent.asText();
            if (p.equals(envelopeSha256) || p.equals(manifestHash) || !seenParents.add(p)) {
                return false;
            }
        }
        return true;
    }

    private static String sha256Hex(String text) {
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            return HexFormat.of().formatHex(md.digest(text.getBytes(StandardCharsets.UTF_8)));
        } catch (NoSuchAlgorithmException e) {
            throw new IllegalStateException(e);
        }
    }

    private static List<String> validateAgainstSchema(JsonNode instance, JsonNode schema, String path) {
        List<String> errors = new ArrayList<>();

        if (schema.has("const") && !instance.equals(schema.get("const"))) {
            errors.add(path + ": expected const " + schema.get("const") + " got " + instance);
        }
        if (schema.has("enum")) {
            boolean matched = false;
            for (JsonNode allowed : schema.get("enum")) {
                if (instance.equals(allowed)) {
                    matched = true;
                    break;
                }
            }
            if (!matched) {
                errors.add(path + ": value " + instance + " not in enum " + schema.get("enum"));
            }
        }
        if (schema.has("type") && !matchesType(instance, schema.get("type"))) {
            errors.add(path + ": type mismatch, expected " + schema.get("type") + " got " + instance.getNodeType());
            return errors;
        }
        if (instance.isTextual()) {
            String s = instance.asText();
            if (schema.has("minLength") && s.length() < schema.get("minLength").asInt()) {
                errors.add(path + ": string shorter than minLength");
            }
            if (schema.has("pattern") && !Pattern.compile(schema.get("pattern").asText()).matcher(s).matches()) {
                errors.add(path + ": string does not match pattern " + schema.get("pattern").asText());
            }
        }
        if (instance.isNumber()) {
            double v = instance.asDouble();
            if (schema.has("minimum") && v < schema.get("minimum").asDouble()) {
                errors.add(path + ": number < minimum");
            }
            if (schema.has("exclusiveMinimum") && v <= schema.get("exclusiveMinimum").asDouble()) {
                errors.add(path + ": number <= exclusiveMinimum");
            }
        }
        if (instance.isArray()) {
            if (schema.has("minItems") && instance.size() < schema.get("minItems").asInt()) {
                errors.add(path + ": array smaller than minItems");
            }
            if (schema.path("uniqueItems").asBoolean(false)) {
                Set<JsonNode> seen = new HashSet<>();
                for (JsonNode item : instance) {
                    if (!seen.add(item)) {
                        errors.add(path + ": duplicate array item " + item);
                    }
                }
            }
            if (schema.has("items")) {
                for (int i = 0; i < instance.size(); i++) {
                    errors.addAll(validateAgainstSchema(instance.get(i), schema.get("items"), path + "[" + i + "]"));
                }
            }
        }
        if (instance.isObject()) {
            JsonNode props = schema.path("properties");
            if (schema.has("required")) {
                for (JsonNode req : schema.get("required")) {
                    if (!instance.has(req.asText())) {
                        errors.add(path + ": missing required property '" + req.asText() + "'");
                    }
                }
            }
            boolean allowAdditional = schema.path("additionalProperties").asBoolean(true);
            Iterator<String> fieldNames = instance.fieldNames();
            while (fieldNames.hasNext()) {
                String name = fieldNames.next();
                if (props.has(name)) {
                    errors.addAll(validateAgainstSchema(instance.get(name), props.get(name), path + "." + name));
                } else if (!allowAdditional) {
                    errors.add(path + ": additional property not allowed '" + name + "'");
                }
            }
        }
        return errors;
    }

    private static boolean matchesType(JsonNode instance, JsonNode typeNode) {
        if (typeNode.isArray()) {
            for (JsonNode t : typeNode) {
                if (matchesSingleType(instance, t.asText())) {
                    return true;
                }
            }
            return false;
        }
        return matchesSingleType(instance, typeNode.asText());
    }

    private static boolean matchesSingleType(JsonNode instance, String expected) {
        return switch (expected) {
            case "object" -> instance.isObject();
            case "array" -> instance.isArray();
            case "string" -> instance.isTextual();
            case "number" -> instance.isNumber();
            case "integer" -> instance.isIntegralNumber();
            case "boolean" -> instance.isBoolean();
            case "null" -> instance.isNull();
            default -> false;
        };
    }
}
