# FurbAI

Follow [Agentic Pipelines](agentic-pipelines/AGENTS.md) and its task routing.
Initialize a missing checkout with `git submodule update --init -- agentic-pipelines`.
Use the host [pipeline](pipeline.yaml) and [operator guide](README.md).
Run `bash scripts/pipeline.sh` for preparation and the source gate. Keep every
future build behind that gate. Declare new source roots in source-governance.yaml.
Keep deployment and flashing disabled until target contracts and hardware checks exist.
