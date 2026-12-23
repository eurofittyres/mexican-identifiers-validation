"""Format-validation helpers for Mexican RFC and CURP identifiers.

These helpers check structure only. They do not prove that an identifier
was issued, belongs to a particular person, or matches SAT/RENAPO records.
"""

import re

GENERIC_RFCS = {"XAXX010101000", "XEXX010101000"}
_RFC_FISICA = re.compile(r"^[A-ZÑ&]{4}\d{6}[A-Z0-9]{3}$")
_RFC_MORAL = re.compile(r"^[A-ZÑ&]{3}\d{6}[A-Z0-9]{3}$")
_CURP = re.compile(r"^[A-Z]{4}\d{6}[HM][A-Z]{5}[A-Z0-9]\d$")


def normalize(value):
    return "".join(str(value).split()).upper()


def rfc_kind(value):
    """Return 'persona_fisica', 'persona_moral', 'generico', or None."""
    rfc = normalize(value)
    if rfc in GENERIC_RFCS:
        return "generico"
    if len(rfc) == 13 and _RFC_FISICA.match(rfc):
        return "persona_fisica"
    if len(rfc) == 12 and _RFC_MORAL.match(rfc):
        return "persona_moral"
    return None


def is_valid_rfc_format(value):
    return rfc_kind(value) is not None


def is_valid_curp_format(value):
    curp = normalize(value)
    return len(curp) == 18 and bool(_CURP.match(curp))
