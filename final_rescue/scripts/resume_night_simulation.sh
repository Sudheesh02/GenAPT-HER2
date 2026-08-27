#!/usr/bin/env bash
set -e

echo "================================================================="
echo "   GENAPT-HER2 RESUME 5.0 NS GPU MD SIMULATION (NIGHT RUN)"
echo "================================================================="

GMX_BIN="/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2/env/genapt-md/bin/gmx"
PY_BIN="/home/sudheesh02/bioe3/genapt_her2_backup/genapt_her2/env/genapt-md/bin/python"
MD_DIR="/home/sudheesh02/bioe3/final_rescue/md/resc_chimera_kissing_seq20"
RESCUE_DIR="/home/sudheesh02/bioe3/final_rescue"

cd "$MD_DIR"

echo "[INFO] Checking checkpoint file..."
if [ ! -f "md_5ns.cpt" ]; then
    echo "[WARNING] md_5ns.cpt not found, starting standard run from tpr..."
    CP_FLAG=""
else
    echo "[INFO] Found checkpoint md_5ns.cpt ($(ls -lh md_5ns.cpt | awk '{print $5}')). Resuming with -cpi -append..."
    CP_FLAG="-cpi md_5ns.cpt -append"
fi

echo "[INFO] Launching GPU MD simulation on RTX 5060..."
$GMX_BIN mdrun \
    -s md_5ns.tpr \
    $CP_FLAG \
    -deffnm md_5ns \
    -gpu_id 0 \
    -nb gpu \
    -pme gpu \
    -bonded cpu \
    -v \
    -pin on \
    -ntmpi 1 \
    -ntomp 4 > md_5ns_resume.log 2>&1

echo "[SUCCESS] 5.0 ns MD simulation finished successfully!"

# Run comprehensive post-5ns analysis and backup
echo "[INFO] Executing 09_analyze_5ns_results.py..."
$PY_BIN /home/sudheesh02/bioe3/final_rescue/scripts/09_analyze_5ns_results.py

echo "================================================================="
echo "   NIGHT SIMULATION AND ALL ANALYSES FULLY COMPLETED!"
echo "================================================================="
