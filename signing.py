"""Two independent checks: signature authenticity and subject digest integrity."""
import hashlib
import json
from pathlib import Path


def manifest(artifact, sbom):
    digests = {name: hashlib.sha256(content).hexdigest()
               for name, content in (("artifact", artifact), ("sbom", sbom))}
    return json.dumps(digests, sort_keys=True, separators=(",", ":")).encode()


def verify(public, signature, claim, artifact, sbom):
    from cryptography.exceptions import InvalidSignature
    try:
        public.verify(signature, claim)
    except InvalidSignature:
        return False
    return claim == manifest(artifact, sbom)


def demo():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    private = Ed25519PrivateKey.generate()
    public = private.public_key()
    artifact = b"fictional-release-1"
    bom = json.loads(Path("examples/input.json").read_text())["bom"]
    sbom = json.dumps(bom, sort_keys=True).encode()
    claim = manifest(artifact, sbom)
    signature = private.sign(claim)
    cases = [
        ("original", public, claim, artifact, sbom, True),
        ("changed artifact", public, claim, b"other", sbom, False),
        ("changed SBOM", public, claim, artifact, b"other", False),
        ("changed manifest", public, b"other", artifact, sbom, False),
        ("wrong signer", Ed25519PrivateKey.generate().public_key(), claim, artifact, sbom, False),
    ]
    for label, key, message, subject, inventory, expected in cases:
        result = verify(key, signature, message, subject, inventory)
        if result != expected:
            raise SystemExit("Unexpected verification result")
        print(label, "verified" if result else "rejected")


if __name__ == "__main__":
    demo()
