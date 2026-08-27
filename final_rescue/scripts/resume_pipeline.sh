#!/bin/bash
# ==============================================================================
# GenApt-HER2 Final Rescue: One-Click Resume & Run Script
# Safe to execute after reboot, power cut, or WiFi disconnection.
# ==============================================================================
set -e

DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )/.." && pwd )"
PYTHON_GRNADE="/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2/env/grnade/bin/python"

export PROJECT_PATH="/home/sudheesh02/bioe3/gRNAde/gRNAde"
export DATA_PATH="/home/sudheesh02/bioe3/gRNAde/gRNAde/data"
export X3DNA="/home/sudheesh02/bioe3/gRNAde/gRNAde/tools"
export ETERNAFOLD="/home/sudheesh02/bioe3/gRNAde/gRNAde/tools"
export WANDB_MODE="disabled"
export LD_LIBRARY_PATH="/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2/env/genapt-md/lib:/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2/env/gmxMMPBSA/lib:$LD_LIBRARY_PATH"

echo "=============================================================================="
echo "Starting/Resuming GenApt-HER2 Final Rescue Pipeline..."
echo "Directory: $DIR"
echo "=============================================================================="

$PYTHON_GRNADE "$DIR/scripts/auto_resume.py"

echo "=============================================================================="
echo "Pipeline execution finished."
echo "=============================================================================="
