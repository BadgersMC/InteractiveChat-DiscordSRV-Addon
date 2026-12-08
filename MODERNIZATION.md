# Enthusia modern Discord addon

Draft based on FainNeito/InteractiveChat-DiscordSRV-Addon
10cbd178899f6a672872da252be0c723716d2709. Preserves item captions, formatted
weapons/Nexo glyphs and staff visibility proof logic. The historical adapters
remain as source history but only abstraction, V26_2, V26_3 and common are built.

Java 25, shared server APIs target 26.2; the two actual modern NMS adapters
retain their exact server targets. Addon version 2026.1.2.0.1 targets the
source-built core version 2026.1.3.0.1, pinned at
BadgersMC/InteractiveChat commit 651c9c402d7d005ba284413f94b8689e1c178855.
Both CI jobs build this provider instead of relying on the old Loohp jar.
The independent presentation proof still checks DiscordSRV's pinned checksum,
and requires a real provider jar and its SHA-256 from the exact source build.
All pre-existing proof classes and assertions are retained.

Four modern model checks and the existing duplicate-coordinate check across
all 46 retained Maven files passed. Full Maven verification is blocked by the
provider's unresolved XSeries 13.7.1-Fork-26.3 dependency (Loohp HTTP 521);
addon compilation and presentation proofs have not yet been certified.
BlockModelRenderer 1.1.4.0 and 1.1.5.0, ImageFrame 2026.1.5.0 and other
third-party source inputs require full dependency verification. No production
deployment, source pin change in the network, or test waiver is authorized
by this draft.
