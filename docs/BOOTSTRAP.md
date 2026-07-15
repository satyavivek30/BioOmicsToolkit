# BioOmicsToolkit Bootstrap Guide

**Project:** BioOmicsToolkit

**Version:** v0.1.0

**Purpose:**
This guide describes how to initialize a fresh BioOmicsToolkit project on a new Linux (WSL/Ubuntu) system.

---

# Step 1 - Create Project Directory

```bash
mkdir -p ~/BioOmicsToolkit
cd ~/BioOmicsToolkit
```

---

# Step 2 - Create Project Structure

```bash
mkdir config
mkdir modules
mkdir scripts
mkdir data
mkdir results
mkdir reports
mkdir logs
mkdir docs
mkdir tests
```

Verify

```bash
tree -L 2
```

---

# Step 3 - Create Root Files

```bash
touch README.md
touch .gitignore
touch requirements.txt
touch main.py
```

---

# Step 4 - Initialize Git

```bash
git init
```

Configure Git (only once)

```bash
git config --global user.name "Satya Vivek"
git config --global user.email "your_email@example.com"
```

First Commit

```bash
git add .
git commit -m "Initial project structure"
```

---

# Step 5 - Install Required Packages

```bash
pip install pyyaml
```

Save installed packages

```bash
pip freeze > requirements.txt
```

---

# Step 6 - Create Configuration File

```bash
touch config/biomics.yaml
```

Configuration

```yaml
project:
  name: BioOmicsToolkit
  version: "0.1.0"

author:
  name: "Satya Vivek"

organism:
  species: human

deg:
  padj: 0.05
  log2fc: 1.0

analysis:
  go_bp: true
  go_mf: true
  go_cc: true
  kegg: true
  reactome: true

output:
  directory: results/
```

---

# Step 7 - Create Module Skeleton

```bash
touch modules/config_manager.py
touch modules/input_manager.py
touch modules/deg_processor.py
touch modules/geneid_manager.py
touch modules/enrichment.py
touch modules/go_simplifier.py
touch modules/theme_detector.py
touch modules/driver_gene.py
touch modules/network_analysis.py
touch modules/visualization.py
touch modules/report_generator.py
touch modules/logger.py
touch modules/project_manager.py
touch modules/utils.py
```

---

# Step 8 - Run the Toolkit

```bash
python3 main.py
```

Expected Output

```text
============================================================
🧬 BioOmicsToolkit v0.1.0
Automated Functional Analysis Toolkit
============================================================

Project : BioOmicsToolkit
Version : 0.1.0
Species : human

Toolkit Started Successfully
```

---

# Current Status

| Component | Status |
|------------|--------|
| Project Structure | ✅ |
| Git | ✅ |
| Configuration Manager | ✅ |
| Module Skeleton | ✅ |
| Input Manager | ⏳ |
| DEG Processor | ⏳ |
| Functional Enrichment | ⏳ |

---

Last Updated:
2026-07-15
