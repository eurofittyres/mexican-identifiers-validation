Mexican Identifiers Validation
==============================

Developer documentation for validating the *format* of Mexican RFC and
CURP identifiers in application code. Format checks catch typos and
truncated input early; they do not prove that an identifier was issued,
belongs to a particular person, or matches an official record.

RFC structure
-------------

The Registro Federal de Contribuyentes (RFC) has two common lengths:

- **Persona física: 13 caracteres** — four letters, a six-digit date
  (YYMMDD), and a three-character homoclave.
- **Persona moral: 12 caracteres** — three letters, a six-digit date,
  and a three-character homoclave.

The homoclave distinguishes taxpayers who would otherwise share the same
initial letters and date. La homoclave definitiva la asigna el SAT, so a
locally computed value is only an estimate until the SAT assigns the
definitive one. The official RFC is the one shown on the taxpayer's
Constancia de Situación Fiscal.

Generic RFCs
------------

Two generic values appear in invoicing when a specific RFC is not used:

- ``XAXX010101000`` for operations with the general public in Mexico.
- ``XEXX010101000`` for operations with foreign residents.

Treat these as special cases in validation code instead of rejecting them
for their repeated pattern, and never treat them as a person's own RFC.

CURP structure
--------------

The Clave Única de Registro de Población (CURP) has 18 characters: four
letters, a six-digit birth date (YYMMDD), a sex marker (H or M), a
two-letter state code, three consonants, a homonymy differentiator, and a
verification digit. As with the RFC, a format check is not proof of
registration.

Example validation code
-----------------------

.. code-block:: python

   from mexican_identifiers import is_valid_curp_format, rfc_kind

   rfc_kind("XAXX010101000")        # "generico"
   rfc_kind("ABCD010101AB1")        # "persona_fisica" (13 characters)
   rfc_kind("ABC010101AB1")         # "persona_moral" (12 characters)
   is_valid_curp_format("ABCD010101HDFXYZ09")  # True if the format matches

Normalize input first (trim whitespace, remove internal spaces, uppercase),
then check length and pattern, then handle the generic RFCs explicitly.
Keep official verification separate: confirm a taxpayer's RFC against the
Constancia de Situación Fiscal rather than a computed value.

Related tool
------------

For a browser-based estimate and format check, see
`Calcular RFC con Homoclave 2026: generador y validador gratis <https://calculavalorhoy.com/mexico/rfc/>`_.
Remember that the definitive homoclave is assigned by the SAT.
