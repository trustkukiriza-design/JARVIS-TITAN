# Optional OpenJarvis engine

TITAN's own terminal, notes, tasks, calculator, app shortcuts and local dashboard work without OpenJarvis. To delegate AI prompts to the upstream OpenJarvis CLI, install and configure OpenJarvis separately, then use:

```text
ai Explain how Python decorators work
```

The adapter invokes the installed `jarvis ask <prompt>` command and does not download or install anything by itself.

Upstream project: https://github.com/open-jarvis/OpenJarvis

**Important hardware note:** OpenJarvis's current full runtime documents supported Python 3.11–3.13, a native Rust extension for some installation paths, and an inference backend such as Ollama. Those requirements may not work on a 32-bit Python 3.14 installation with 2 GB RAM. Do not replace the working TITAN core or force-install incompatible components. The optional adapter activates only when the `jarvis` command is already available.

See the upstream installation and compatibility documentation before attempting setup:
https://open-jarvis.github.io/OpenJarvis/
