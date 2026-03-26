import hashlib, json, os, time
from datetime import datetime


def log_event(message):
    """Save alert to the forensic log file."""
    with open("alerts.log", "a") as log:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        log.write(f"[{timestamp}] {message}\n")


def get_hash(path):
    """Calculate SHA-256 hash of a file."""
    try:
        h = hashlib.sha256()
        with open(path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b''):
                h.update(chunk)
        return h.hexdigest()
    except (PermissionError, FileNotFoundError):
        return None


# --- Configuration ---
folder = "./"
baseline_file = 'baseline.json'

# --- Baseline Logic ---
if os.path.exists(baseline_file):
    print(f"📂 [{datetime.now().strftime('%H:%M:%S')}] Loading existing baseline...")
    with open(baseline_file, 'r') as f:
        baseline = json.load(f)
else:
    print("🛡️  No baseline found. Scanning files...")
    baseline = {}
    for r, d, files in os.walk(folder):
        if 'venv' in r or '.git' in r:
            continue
        for f in files:
            fpath = os.path.join(r, f)
            h_val = get_hash(fpath)
            if h_val:
                baseline[fpath] = h_val

    with open(baseline_file, 'w') as f:
        json.dump(baseline, f)
    print(f"✅ Baseline set for {len(baseline)} files.")

print(f"🚀 GraySentinel Monitoring Active...")

# --- Monitoring Loop ---
try:
    while True:
        time.sleep(5)
        for fpath, old_hash in list(baseline.items()):
            if not os.path.exists(fpath):
                msg = f"DELETED: {fpath}"
                print(f"🚨 [{datetime.now().strftime('%H:%M:%S')}] {msg}")
                log_event(msg)
                del baseline[fpath]
            else:
                current_hash = get_hash(fpath)
                if current_hash and current_hash != old_hash:
                    msg = f"MODIFIED: {fpath}"
                    print(f"🚨 [{datetime.now().strftime('%H:%M:%S')}] {msg}")
                    log_event(msg)
                    baseline[fpath] = current_hash

        # Check for new files
        for r, d, files in os.walk(folder):
            if 'venv' in r or '.git' in r:
                continue
            for f in files:
                fpath = os.path.join(r, f)
                if fpath not in baseline and fpath != './baseline.json':
                    new_hash = get_hash(fpath)
                    msg = f"NEW FILE DETECTED: {fpath}"
                    print(f"⚠️  [{datetime.now().strftime('%H:%M:%S')}] {msg}")
                    log_event(msg)
                    baseline[fpath] = new_hash

except KeyboardInterrupt:
    print("\n[!] Sentinel Powering Down.")
