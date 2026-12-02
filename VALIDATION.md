# Validation status

## Concordance 0.6.0.dev0

The [Linux amd64 publication run](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/actions/runs/46800070940) classified the same artificial archived AA reconstruction with all nine official AC releases in an offline container and checked report replay. The published tags `0.6.0.dev0` and `0.6.0.dev0-03592fbad062` both resolve to the following image, verified through the public registry.

```text
ghcr.io/yenningc/ampliconsuite-cross-version-concordance-environments@sha256:bb777991991590d259baee03b95812226a2ce000d47bf44e515a9bc955e8a592
```

The recipe uses the published Linux amd64 dependency image with digest `sha256:acc17e34d54b55c590dcc4327c7afd826481606464eea0303d71138c9696311d` and a new, complete SHA-256 inventory for [main-program commit 0062acb](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance/commit/0062acbdc607ffeece673fe55b269b1093d16a92). The AC runtime selector keeps BFBArchitect 1.0.1 and 1.0.2 isolated. The Concordance version and dependency freezes are available in the image inventory.

The container workflow verifies the official GitHub source archives, then uses the offline container to classify an artificial AA reconstruction with all nine pinned AC releases. It checks source identity, all nine classification statuses, the fixed-reference output and report replay. The fixture uses mock reference resources. Hosted build and publication status are available in [GitHub Actions](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/actions/workflows/environment.yml).


## AmpliconSuite Cross-Version Concordance 0.4.3

The Dockerfile pins program revision `daf6144065ae649054fe9176ca6a685e765e0893`. All 127 files in the published GitHub archive were verified against the source lock. The Linux amd64 build uses the established upstream component environments. Its smoke suite includes component cache and stage timing tests. The Linux amd64 build, synthetic component tests and image publication passed. Both public tags `0.4.3` and `0.4.3-b52aa1b27a83` were retrieved anonymously and verified against manifest digest `sha256:acc17e34d54b55c590dcc4327c7afd826481606464eea0303d71138c9696311d`. [Linux build and publication](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/actions/runs/44583227338)

The main program passed its Python 3.10 and 3.12 workflows (354 passed and one optional native CNVkit case skipped per interpreter). All 355 tests passed locally with that native case enabled. [Python regressions](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance/actions/runs/44582790036) · [Native AA/AC controls](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance/blob/daf6144065ae649054fe9176ca6a685e765e0893/docs/validation_status.md)

## AmpliconSuite Cross-Version Concordance 0.4.2

The Dockerfile pins main-program commit `664c8d9b869ceb365ed8a6457123404f8ee89278`. The environment source lock records all 118 public files from the 0.4.2 release allowlist. The recipe adds an isolated CNVkit 0.9.14 runtime for explicit source/comparison registration, retaining the native Suite 0.9.10/0.9.13 assignments. The with-BAM configurator registers all three bundled runtimes by default, preserves existing user entries with a warning, and supports a restricted registration list.

Local checks verified all 118 files from the published source archive, Python/shell syntax, workflow parsing and all ten README shell examples. All 65 selected batch, cohort, progress, CNVkit comparator, upstream similarity and downstream reporting regressions passed on synthetic inputs. Nine targeted configurator checks also passed, covering exact virtualenv paths, all eleven native recipe mappings, custom registry preservation, unavailable runtimes and results-only behavior.

The Linux build, component smoke tests and GHCR publication passed in [environment Actions](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/actions/runs/44443650367). The main-program workflow passed on Python 3.10 and 3.12, with 310 tests passed and one optional native CNVkit test skipped per interpreter. [Python Actions](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance/actions/runs/44442241584) The smoke tests cover all three CNVkit CBS versions on synthetic BAMs, the configurator’s registry preservation and native mapping, and the source-version CNVkit comparison, upstream similarity and AA/AC reporting regressions. These checks use public software and synthetic data. Patient compatibility requires the appropriate patient-level analysis.

Published tags `0.4.2` and `0.4.2-dfa1652b9602` resolve to `sha256:a4a7c29d85d9bb8f28ef7cb49d497ca2e1b06a2c0c43d2d10f85c70466bcc070`. Anonymous GHCR access and the manifest hash were verified for both tags. The image was built from environment commit `dfa1652b96026ea4269845d85e9cb2d07a720fae`. CNVkit 0.9.14 uses its own [dependency list](requirements/cnvkit-0.9.14.txt) and passed its version and dependency checks before the BAM tests.

## AmpliconSuite Cross-Version Concordance 0.4.0

The 0.4.0 Linux image build, synthetic component tests, all 24 batch/cohort/progress regressions and GHCR publication passed in [run 44125577173](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/actions/runs/44125577173). The main-program Python 3.10 and 3.12 regressions also passed in [run 44124974765](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance/actions/runs/44124974765).

GitHub Actions builds the Linux image and tests AC launches across the locked Suite panel, both BFBArchitect releases with CBC, the reference AA launch, Clarabel, both CNVkit CBS versions, the artificial reporting demo, and the batch-import, cohort-plot and sample-progress regressions. It runs the smoke tests before manual GHCR publication. Licensed historical AA runs require the user's solver client and authorization. Patient compatibility requires separate data.

Published tags `0.4.0` and `0.4.0-e4511660f40f` both resolve to `sha256:5861607cf0f08620b59e8ce6d106918d8aac3e7ec943696b7c24844998232266`. Anonymous GHCR manifest access was independently checked. The image was built from environment commit `e4511660f40f732a0d1422892fa9b56d8f11f6e2`; this documentation update does not change its runtime or source pin.

## Local checks for 0.4.0

The README batch commands were checked against the public CLI, batch input schema, runtime configurator and output names. All 10 Bash examples passed syntax checks. In the existing local Python environment, all 24 batch-import, cohort-plot and sample-progress tests passed on synthetic inputs. Runtime recipes, Python dependency pins, the base image and algorithm parameters are retained from the preceding environment release.

The Dockerfile pins published main-program commit [ea46c70cf9aa337d2a6189455532c8aba31ab2ef](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance/commit/ea46c70cf9aa337d2a6189455532c8aba31ab2ef). All 98 files in its public GitHub source archive matched the audited main-program Git index and the complete environment source lock. The archive SHA-256 was `7963055c784dfcd4037ca75e9a3c4117aaa3cf56a33e848107a163bdd1fb05d4`. The hosted container checks validate the stated synthetic execution scope; patient compatibility still requires separate patient data and analysis.

## Historical releases

The 0.3.0 image was published with digest `sha256:2273905bd8417cfd2d63af8f25e29c36383b70d2298954ebd834e7ca91959710`. [0.3.0 environment tests](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/actions/runs/44041555708) · [0.3.0 publication](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/actions/runs/44042036496)

The 0.2.0 image passed the Linux build and synthetic component tests in [GitHub Actions](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance-Environments/actions/runs/44028252316). Its ten Suite recipes passed the previous source preparation and configuration checks. The image pins the historical 0.2.0 source.
