# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""
HYPERION PROOF: Notary-Signed Attestation Package (Prototype)
============================================================
Cryptographic data structures, signing, and verification engines for
notary-signed HTTP responses from exchange APIs (Hyperliquid).
"""

from .attestation import (
    SCHEMA_NOTARY_ATTESTATION,
    NotaryAttestation,
    create_hyperliquid_notary_attestation,
    normalize_hyperliquid_fills,
    sign_notary_attestation,
)
from .verifier import (
    NotaryAttestationVerifier,
    NotaryVerificationError,
)

__all__ = [
    "SCHEMA_NOTARY_ATTESTATION",
    "NotaryAttestation",
    "NotaryAttestationVerifier",
    "NotaryVerificationError",
    "create_hyperliquid_notary_attestation",
    "normalize_hyperliquid_fills",
    "sign_notary_attestation",
]
