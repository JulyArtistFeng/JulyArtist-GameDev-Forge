# Game art and audio manifests

Two engine-neutral formats are defined: game-art-manifest/1 and game-audio-manifest/1. Schemas are under schemas/ and candidate examples under examples/. Examples intentionally remain unapproved.

Run:
- python scripts/validate_media_manifest.py examples/game-art-manifest.json
- python scripts/validate_media_manifest.py examples/game-audio-manifest.json
- python scripts/validate_media_manifest.py path/to/manifest.json --check-files

Normal mode checks format, IDs, paths, hashes when supplied, provenance, rights, reviews and approval rules. --check-files requires each referenced file and SHA-256 to match.

Art cannot be approved while placeholder, unhashed, visually unreviewed, rights-uncleared or disclosure-pending. Audio additionally requires playback and mix review. A manifest records status; it cannot turn unreviewed media into production assets.

Record generation/authorship method, tool/source, license basis, attribution and disclosure. Unknown rights remain review_required. This is not legal advice; the owner remains responsible for rights and store disclosures.
