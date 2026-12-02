# AmpliconSuite Cross-Version Concordance Environments

Linux x86-64 容器环境，供 **Concordance 0.6.0.dev0** 在已有 AA 重建上运行 **9 个固定 AC 版本**。每个样本的所有 AC 使用相同的 graph/cycles 文件，默认固定参考 **AC 2.0.1**。结果包含统一分类表、扩增子标签和区段变化、样本图和描述性队列报告。

[主程序和输入说明](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance) · [构建与验证](VALIDATION.md) · [第三方依赖](THIRD_PARTY.md)

## 获取环境

在装有 Docker 的 Linux amd64 机器上使用 Bash。可从 GHCR 拉取对应的开发版镜像：

```bash
IMAGE=ghcr.io/yenningc/ampliconsuite-cross-version-concordance-environments:0.6.0.dev0
docker pull --platform linux/amd64 "$IMAGE"
```

如需从本仓库构建相同的配方，在仓库目录执行 `docker build --platform linux/amd64 -t "$IMAGE" .`。首次准备源码时需要联网。使用独立的 0.6 缓存目录；0.4.3 镜像用于原版本流程。

```bash
mkdir -p cache-0.6 sources-0.6 config results
run_image() {
  docker run --rm --platform linux/amd64 --user "$(id -u):$(id -g)" -e HOME=/tmp "$@"
}
run_image -v "$PWD/cache-0.6:/cache" "$IMAGE" bootstrap
run_image -v "$PWD/cache-0.6:/cache:ro" -v "$PWD/sources-0.6:/sources" "$IMAGE" prepare-ac
```

`bootstrap` 核对主程序提交和源码文件哈希，`prepare-ac` 准备九个官方 AC 版本。后续分析可以断网。容器提供 AC 2.0.0 配套的 BFBArchitect 1.0.1 和 AC 2.0.1 配套的 BFBArchitect 1.0.2，两者使用独立环境。版本列表为 1.1.2、1.2.0、1.2.1、1.3.2、1.4.2、1.5.1、1.5.2、2.0.0 和 2.0.1。

## 运行自己的样本

1. 准备一个包含多个样本 AA 目录的数据文件夹，以及包含 `hg19/`（或实际 build）的本地 `AA_DATA_REPO`。每例保留成对的原生 graph/cycles 和可用的 summary。
2. 在 `config/samples.tsv` 建立 UTF-8 制表符分隔表。下例是人工占位，请替换为实际值。样本表中的 `/data` 对应下方只读挂载点。
3. 将下方本机目录改为实际路径，再运行配置、预检和分类。

```tsv
sample_id	patient_id	cancer_type	aa_dir	reconstruction_scope
EXAMPLE_01	SUBJECT_01	example	/data/EXAMPLE_01/AA_results	whole_sample
```

`whole_sample` 只用于已确认覆盖原分析全部重建的档案。局部或范围未知分别填 `selected_regions` 或 `unknown`。同一患者的多份样本应填写相同患者编号。

```bash
DATA_DIR=/absolute/path/to/archived-AA
REFERENCE_DIR=/absolute/path/to/AA_DATA_REPO
cohort() {
  run_image --network none -v "$PWD/cache-0.6:/cache:ro" -v "$PWD/sources-0.6:/sources:ro" \
    -v "$PWD/config:/config" -v "$DATA_DIR:/data:ro" -v "$REFERENCE_DIR:/references:ro" \
    -v "$PWD/results:/results" "$IMAGE" "$@"
}
cohort configure-ac --samples /config/samples.tsv --build hg19 --out /config/cohort.json
cohort asconcordance check --manifest /config/cohort.json --out /results/cohort
cohort asconcordance run --manifest /config/cohort.json --out /results/cohort
```

默认配置全部九版。仅跑指定 AC 时，在 `configure-ac` 后加 `--versions 1.5.2 2.0.1`。也可仅选 `--versions 2.0.1` 统一队列分类。选定列表需包含参考版，参考可通过 `--reference-ac` 显式指定。配置器为新清单填入容器内真实解释器和源码路径，已有清单会保留。重复使用同一清单和结果目录可续跑。

打开 `results/cohort/cohort_report.html` 查看中文报告。`unified_amplicon_calls.tsv` 保存固定参考版本的逐扩增子分类。`classification_runs.tsv` 列出每例、每版状态和原始结果位置。样本数据及参考资源按只读方式挂载，全程复用 AA 档案。

## English quick start

The commands above prepare a single Linux amd64 environment, fetch verified software before mounting sample data, then classify local archived AA graph/cycles pairs offline. Set `DATA_DIR` and `REFERENCE_DIR` to your existing AA results and matching reference resource directory. Supply the sample TSV, generate the AC manifest, and run `asconcordance check` followed by `asconcordance run`. The default panel runs nine pinned AC releases, with **2.0.1** as the reference. See the [main program](https://github.com/YenningC/AmpliconSuite-Cross-Version-Concordance) for the input fields and outputs.

## 维护与发布

Actions 在 Linux amd64 上构建镜像，在线校验公开软件、离线运行人工重建的九版 AC 冒烟测试并核对输出。维护者可在默认分支手动触发 **Build and test the Linux environment**，选择 `publish=true`。测试通过后发布程序版本标签和含环境提交号的标签，并在运行摘要中记录摘要值。历史版本和验证记录见 [VALIDATION.md](VALIDATION.md)。
