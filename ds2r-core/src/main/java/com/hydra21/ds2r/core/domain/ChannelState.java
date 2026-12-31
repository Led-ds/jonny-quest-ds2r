package com.hydra21.ds2r.core.domain;

/**
 * Six explicit observation channel states mandated by ADR-DS2R-003.
 */
public enum ChannelState {
    CONFIGURED,
    AVAILABLE,
    SELECTED,
    ACQUIRING,
    ACQUIRED,
    SIMULTANEOUS
}
