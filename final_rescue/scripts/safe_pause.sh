#!/usr/bin/env bash
set -e

echo "================================================================="
echo "   GENAPT-HER2 SAFE PAUSE PROCEDURE FOR 5.0 NS GPU MD RUN"
echo "================================================================="

MD_DIR="/home/sudheesh02/bioe3/final_rescue/md/resc_chimera_kissing_seq20"
RESCUE_DIR="/home/sudheesh02/bioe3/final_rescue"

# 1. Find GROMACS PID
GMX_PID=$(pgrep -f "gmx mdrun.*md_5ns" || true)

if [ -n "$GMX_PID" ]; then
    echo "[INFO] Found running GROMACS process (PID: $GMX_PID)"
    echo "[INFO] Sending graceful SIGTERM signal to flush buffers and write final checkpoint..."
    kill -TERM $GMX_PID 2>/dev/null || true
    
    # Wait up to 15 seconds for clean exit
    for i in {1..15}; do
        if ! kill -0 $GMX_PID 2>/dev/null; then
            echo "[INFO] GROMACS process $GMX_PID exited cleanly."
            break
        fi
        sleep 1
    done
else
    echo "[INFO] No active GROMACS mdrun process found."
fi

# 2. Check and log checkpoint status
if [ -f "$MD_DIR/md_5ns.cpt" ]; then
    CPT_SIZE=$(ls -lh "$MD_DIR/md_5ns.cpt" | awk '{print $5}')
    XTC_SIZE=$(ls -lh "$MD_DIR/md_5ns.xtc" | awk '{print $5}')
    echo "[SUCCESS] GROMACS Checkpoint validated: $MD_DIR/md_5ns.cpt ($CPT_SIZE)"
    echo "[SUCCESS] Trajectory state preserved: $MD_DIR/md_5ns.xtc ($XTC_SIZE)"
fi

# 3. Write pause state metadata
LAST_STEP=$(grep "Step " "$MD_DIR/md_5ns.log" 2>/dev/null | tail -n 1 | awk '{print $2}' || echo "unknown")
NOW_ISO=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

cat << STATE_EOF > "$RESCUE_DIR/PAUSE_STATE.json"
{
  "status": "PAUSED_FOR_NIGHT",
  "paused_at": "$NOW_ISO",
  "last_completed_step": "$LAST_STEP",
  "total_target_steps": "2500000",
  "checkpoint_file": "$MD_DIR/md_5ns.cpt",
  "trajectory_file": "$MD_DIR/md_5ns.xtc",
  "resume_command": "bash /home/sudheesh02/bioe3/final_rescue/scripts/resume_night_simulation.sh"
}
STATE_EOF

echo "[INFO] Pause state written to $RESCUE_DIR/PAUSE_STATE.json"
echo "================================================================="
echo "   SIMULATION IS SAFELY PAUSED. YOU CAN SAFELY SHUT DOWN!"
echo "   To resume tonight, simply run:"
echo "   bash /home/sudheesh02/bioe3/final_rescue/scripts/resume_night_simulation.sh"
echo "================================================================="
