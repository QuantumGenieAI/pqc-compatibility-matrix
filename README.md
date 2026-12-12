# QuantumGenie · PQC Compatibility Matrix

Compare post-quantum support by product, version, mechanism and evidence type.

## Find support evidence

    python3 query.py product=openssl
    python3 query.py evidence=reproduced
    python3 query.py mechanism=ML-KEM product=OpenJDK

Each row describes a particular release or service announcement. A KEM implementation alone does not establish TLS support. A documented default may change with settings or versions. Missing products are unassessed.

**Documented** means a primary vendor source describes the feature. **Reproduced** means the linked lab negotiated that group locally. To repeat cap-8 use OpenSSL 3.6.4, run `python3 lab.py` in the linked lab and inspect the negotiated group and certificate verification. The result covers only this combination.

## Data contract

[capabilities.json](capabilities.json) is a JSON array. Each row has nonempty fields `id`, `product`, `version`, `scope`, `mechanism`, `evidence`, `source`. Filters are case-insensitive exact matches joined with AND. The CLI prints JSON, including an empty array for no matches. An invalid filter returns exit code 2.

## Entries

- [cap-1](https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/) · OpenSSL 3.5 · X25519MLKEM768 · TLS group (documented)
- [cap-2](https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/) · OpenSSL 3.5 · SecP256r1MLKEM768 · TLS group (documented)
- [cap-3](https://docs.openssl.org/3.5/man3/SSL_CONF_cmd/) · OpenSSL 3.5 · SecP384r1MLKEM1024 · TLS group (documented)
- [cap-4](https://go.dev/doc/go1.24) · Go crypto/tls 1.24 · X25519MLKEM768 · TLS default (documented)
- [cap-5](https://openjdk.org/jeps/496) · OpenJDK 24 · ML-KEM · KEM API implementation (documented)
- [cap-6](https://openjdk.org/jeps/497) · OpenJDK 24 · ML-DSA · Signature implementation (documented)
- [cap-7](https://aws.amazon.com/about-aws/whats-new/2025/11/s3-post-quantum-tls-key-exchange-endpoints/) · Amazon S3 2025-11 announcement · ECDH with ML-KEM · Service endpoints with compatible client (documented)
- [cap-8](https://github.com/QuantumGenieAI/cryptographic-test-lab) · OpenSSL 3.6.4 · X25519MLKEM768 · TLS 1.3 loopback with ECDSA (reproduced)

For updates, keep IDs stable, cite a primary source and include the relevant scope in your pull request.

## Contributing

Run `python3 -m unittest -v` from this directory with Python 3.11 or later.
Use synthetic examples and public sources. Never include credentials, customer data or production logs in issues or pull requests.

[QuantumGenie](https://quantumgenie.ai/) · [CipherScan](https://quantumgenie.ai/#cipherscan) · [MIT license](LICENSE)
