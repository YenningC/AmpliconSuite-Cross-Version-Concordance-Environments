# syntax=docker/dockerfile:1
FROM ghcr.io/yenningc/ampliconsuite-cross-version-concordance-environments@sha256:acc17e34d54b55c590dcc4327c7afd826481606464eea0303d71138c9696311d

ARG TARGETARCH
COPY concordance-source.lock.json /opt/concordance-source.lock.json
COPY scripts/ /opt/environment-scripts/
COPY LICENSE THIRD_PARTY.md /opt/environment-provenance/
RUN test "$TARGETARCH" = amd64 \
    && /usr/local/bin/python /opt/environment-scripts/record_image.py \
    && chmod +x /opt/environment-scripts/entrypoint.sh /opt/environment-scripts/smoke.sh
WORKDIR /work
ENTRYPOINT ["/opt/environment-scripts/entrypoint.sh"]
CMD ["help"]
