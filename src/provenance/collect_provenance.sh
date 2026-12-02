set -u

N="${1:-100}"                 # samples per model
OUT="${2:-provenance}"
CSVDIR="${3:-csvs/models}"
PCAPDIR="${4:-pcaps/slms}"
PARAMS="${5:-experiment_params.md}" 
MD="$OUT/PROVENANCE.md"       # main report

# The 6 SLMs
MODELS=("falcon3:1b" "granite3.1-moe:1b" "deepseek-r1:1.5b" "tinyllama" "gemma2:2b" "qwen:1.8b")

mkdir -p "$OUT" "$OUT/ollama_show"

: > "$MD"

# Helper: wrap a file's content in a fenced code block inside the MD.
code_block() {
    printf '```\n' >> "$MD"
    cat >> "$MD"
    printf '```\n\n' >> "$MD"
}


{
  echo "# PROVENANCE - Traffic Classification in AI Agents"
  echo ""
  echo "- Generated: $(date -Iseconds)"
  echo "- Hostname: $(hostname 2>/dev/null || echo N/A)"
  echo "- User: $(whoami 2>/dev/null || echo N/A)"
  echo "- N samples/model: $N"
  echo ""
} >> "$MD"


echo "## 1. Hardware" >> "$MD"
echo "" >> "$MD"

# CPU (model, cores).
lscpu 2>/dev/null | grep -E 'Model name|^CPU\(s\)|Architecture|Thread|Core' > "$OUT/cpu.txt"
echo "CPU:" >> "$MD"
code_block < "$OUT/cpu.txt"

echo "- Logical cores (nproc): $(nproc 2>/dev/null || echo N/A)" >> "$MD"
echo "- RAM: $(grep MemTotal /proc/meminfo 2>/dev/null | awk '{printf "%.1f GB", $2/1024/1024}')" >> "$MD"
echo "- Architecture: $(uname -m 2>/dev/null || echo N/A)" >> "$MD"

# GPU: if an NVIDIA card exists. Otherwise Ollama ran on CPU.
if command -v nvidia-smi >/dev/null 2>&1; then
    echo "- GPU: $(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | paste -sd', ')" >> "$MD"
else
    echo "- GPU: no NVIDIA detected -> Ollama ran on CPU" >> "$MD"
fi
echo "" >> "$MD"


# OS (environment)

echo "## 2. OS / Environment" >> "$MD"
echo "" >> "$MD"

# Distro name (e.g. Ubuntu 22.04)
OSNAME="$( . /etc/os-release 2>/dev/null; echo "${PRETTY_NAME:-N/A}" )"
echo "- OS: $OSNAME" >> "$MD"
echo "- Kernel: $(uname -sr 2>/dev/null || echo N/A)" >> "$MD"

# WSL detection
if grep -qi microsoft /proc/version 2>/dev/null; then
    echo "- Environment: WSL2 (Windows host)" >> "$MD"
fi
echo "" >> "$MD"


# Software and versions

echo "## 3. Software / Versions" >> "$MD"
echo "" >> "$MD"

echo "- Python: $(python3 --version 2>&1)" >> "$MD"
echo "- tshark: $(tshark --version 2>/dev/null | head -1)" >> "$MD"
echo "- capinfos: $(capinfos --version 2>/dev/null | head -1)" >> "$MD"
echo "- ollama (cli): $(ollama --version 2>&1 | head -1)" >> "$MD"
echo "- ollama (server): $(curl -s http://localhost:11434/api/version 2>/dev/null)" >> "$MD"

# Full list of python libraries (from the venv).
python3 -m pip freeze > "$OUT/pip_freeze.txt" 2>/dev/null

echo "- Key libs:" >> "$MD"
grep -Ei '^(numpy|pandas|scikit-learn|scipy|matplotlib|requests|joblib)==' "$OUT/pip_freeze.txt" \
    | sed 's/^/    - /' >> "$MD" 2>/dev/null
echo "- Full pip freeze: $OUT/pip_freeze.txt" >> "$MD"
echo "" >> "$MD"


# Ollama and models
echo "## 4. Ollama & Models (versions/digests)" >> "$MD"
echo "" >> "$MD"

# ollama list = name, ID (digest), size, date.
ollama list > "$OUT/ollama_list.txt" 2>&1
echo "ollama list:" >> "$MD"
code_block < "$OUT/ollama_list.txt"

# For each model, the full details (family, parameters, quantization).
for m in "${MODELS[@]}"; do
    safe="$(echo "$m" | tr ':/' '__')"
    ollama show "$m" > "$OUT/ollama_show/$safe.txt" 2>&1
done
echo "- Per-model details: $OUT/ollama_show/*.txt" >> "$MD"
echo "" >> "$MD"


# EXPERIMENT PARAMETERS 

echo "## 5. Experiment parameters" >> "$MD"
echo "" >> "$MD"
if [ -f "$PARAMS" ]; then
    cat "$PARAMS" >> "$MD"
else
    echo "- (no experiment_params.md found for this dataset)" >> "$MD"
fi
echo "" >> "$MD"


# Prompts used
echo "## 6. Prompts used" >> "$MD"
echo "" >> "$MD"

if [ -f prompts.jsonl ]; then
    echo "- prompts.jsonl sha256: $(sha256sum prompts.jsonl | awk '{print $1}')" >> "$MD"
    echo "- Total lines: $(wc -l < prompts.jsonl)" >> "$MD"

    # Extract the exact first N prompts, same logic as the capture script.
    python3 - "$N" > "$OUT/prompts_used.jsonl" <<'PY'
import sys, json
N = int(sys.argv[1])
out = []
with open("prompts.jsonl", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        if d.get("response") is not None:
            out.append(d["response"])
        if len(out) >= N:
            break
for p in out:
    print(json.dumps({"prompt": p}, ensure_ascii=False))
PY

    echo "- The exact first $N prompts: $OUT/prompts_used.jsonl" >> "$MD"
    echo "  (sha256: $(sha256sum "$OUT/prompts_used.jsonl" | awk '{print $1}'))" >> "$MD"
else
    echo "- WARNING: prompts.jsonl not found in project root." >> "$MD"
fi
echo "" >> "$MD"


echo "## 7. Git (code version)" >> "$MD"
echo "" >> "$MD"

if command -v git >/dev/null 2>&1 && git rev-parse --git-dir >/dev/null 2>&1; then
    echo "- Commit: $(git rev-parse HEAD 2>/dev/null)" >> "$MD"
    echo "- Branch: $(git rev-parse --abbrev-ref HEAD 2>/dev/null)" >> "$MD"
    echo "- Remote: $(git config --get remote.origin.url 2>/dev/null || echo 'N/A')" >> "$MD"
else
    echo "- No git repo found here." >> "$MD"
fi
echo "" >> "$MD"


# checksums. The "identity" of the derived data

echo "## 8. CSV manifests (checksums)" >> "$MD"
echo "" >> "$MD"

# Helper: for a folder, write CSV with relpath,bytes,sha256 for each file.
make_manifest() {
    dir="$1"
    pattern="$2"
    outcsv="$3"

    if [ ! -d "$dir" ]; then
        echo "- $dir: (does not exist, skipped)" >> "$MD"
        return
    fi

    echo "relpath,bytes,sha256" > "$outcsv"

    # For each file: size + sha256.
    find "$dir" -type f -name "$pattern" | sort | while read -r f; do
        sz="$(stat -c%s "$f" 2>/dev/null)"
        h="$(sha256sum "$f" 2>/dev/null | awk '{print $1}')"
        echo "\"$f\",$sz,$h" >> "$outcsv"
    done

    count="$(( $(wc -l < "$outcsv") - 1 ))"
    total="$(find "$dir" -type f -name "$pattern" -printf '%s\n' 2>/dev/null | awk '{s+=$1} END{printf "%.1f MB", s/1024/1024}')"
    echo "- $dir: $count files, $total  ->  $outcsv" >> "$MD"
}

# New data (interleaved-prompt) CSVs.
make_manifest "$CSVDIR" "*.csv" "$OUT/manifest_csvs.csv"
echo "" >> "$MD"


# PCAP metadata via capinfos (hash, packet count, duration, start/end)
echo "## 9. PCAP metadata (capinfos)" >> "$MD"
echo "" >> "$MD"

# Helper: run capinfos on all pcaps in a folder -> one table (CSV).
# Columns: file name, packet count, file size, data size, duration,
#          start time, end time, and file hashes (SHA256).
capinfos_manifest() {
    dir="$1"
    outcsv="$2"

    if [ ! -d "$dir" ]; then
        echo "- $dir: (does not exist, skipped)" >> "$MD"
        return
    fi

    if ! command -v capinfos >/dev/null 2>&1; then
        echo "- capinfos not found -> falling back to sha256 manifest for $dir" >> "$MD"
        make_manifest "$dir" "*.pcap" "$outcsv"
        return
    fi

    # Collect the pcap files into an array (one capinfos call = one header).
    mapfile -t files < <(find "$dir" -type f -name '*.pcap' | sort)

    if [ "${#files[@]}" -eq 0 ]; then
        echo "- $dir: no pcap files" >> "$MD"
        return
    fi

    # -T table, -m comma-separated, plus the columns we want.
    #   -c packet count, -s file size, -d data size, -u duration,
    #   -a start time, -e end time, -H file hashes (SHA256).
    capinfos -T -m -c -s -d -u -a -e -H "${files[@]}" > "$outcsv" 2>/dev/null

    echo "- $dir: ${#files[@]} pcaps  ->  $outcsv" >> "$MD"
}

# New data (interleaved-prompt) pcaps.
capinfos_manifest "$PCAPDIR" "$OUT/capinfos_pcaps.csv"
echo "" >> "$MD"


# Samples per model
echo "## 10. Samples per model" >> "$MD"
echo "" >> "$MD"

if [ -d "$CSVDIR" ]; then
    for d in "$CSVDIR"/*/; do
        [ -d "$d" ] || continue
        echo "- $(basename "$d"): $(find "$d" -name '*.csv' | wc -l) CSV" >> "$MD"
    done
else
    echo "- $CSVDIR not found." >> "$MD"
fi
echo "" >> "$MD"



echo ""
echo "Everything written to folder: $OUT/"
echo "  - Main report:  $OUT/PROVENANCE.md"
echo "  - CSV manifest: $OUT/manifest_csvs_*.csv"
echo "  - PCAP info:    $OUT/capinfos_pcaps_*.csv"
echo "  - Prompts:      $OUT/prompts_used.jsonl"
echo ""
