# Release verification

Run the optional exercise in a fresh Python 3.12 virtual environment from the repository root.

```sh
python -m pip install cryptography==50.0.0
python signing.py
```

Expected behavior is one verified original and four rejected changes. The test keeps its signing key only in process memory. The byte representation of the SBOM is part of the signed claim.

The public key comes from the same demonstration process. For an independent verifier, distribute the trusted identity separately, bind the release revision and builder to the claim, validate freshness, and enforce rotation. A successful signature does not certify the components. The sample still fails the component comparison.

[Ed25519 reference](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/ed25519/)
