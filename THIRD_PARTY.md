# Software sources and permissions

The environment scripts and documentation use the MIT license. The bootstrap command downloads a pinned, MIT-licensed Concordance checkout. All third-party software retains its original notices. [Environment license](LICENSE) · [Concordance license](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance/blob/main/LICENSE)

| Software | Use in the AC environment |
|---|---|
| AmpliconClassifier | The user-facing source preparation command fetches the selected official release snapshots and verifies each against the main program’s lock. License files remain with the corresponding source. [Upstream license](https://github.com/AmpliconSuite/AmpliconClassifier/blob/v2.0.1/LICENSE) |
| BFBArchitect | The base image provides isolated 1.0.1 and 1.0.2 installations. Prepare-ac fetches verified source where specified in the lock. The image tests the CBC solver. [Upstream license](https://github.com/AmpliconSuite/BFBArchitect/blob/v1.0.2/LICENSE) |
| Existing dependency image | The Dockerfile pins the public 0.4.3 Linux amd64 image by digest. Its Python distribution notices, freeze files and Debian package inventory remain available at `/opt/environment-provenance`. [Historical component sources and licenses](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/blob/5aa2288/THIRD_PARTY.md) · [Debian Sources](https://sources.debian.org/) |

Concordance 0.6 reads archived AA results and runs AC. Each user supplies the matching local reference and mounts sample inputs read-only.
