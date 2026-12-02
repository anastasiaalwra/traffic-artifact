import subprocess
import os
import pandas as  pd
import re
import json
from pathlib import Path
import models
import shutil

def filtered_pcap(pcap_path, csv_output):
    if not os.path.exists(pcap_path):
        raise FileNotFoundError(pcap_path)

    display_filter = 'http && tcp.srcport == 11434'

    # Add tcp.payload (raw payload in hex) as a column
    fields = [
        "frame.number",
        "frame.time_epoch",
        "ip.src",
        "ip.dst",
        "tcp.srcport",
        "tcp.dstport",
        "http.request.method",
        "http.request.uri",
        "http.response.code",
        "tcp.len",
        "tcp.payload"  # raw payload in hex
    ]

    cmd = [
        "tshark",
        "-r", pcap_path,
        "-Y", display_filter,
        "-o", "tcp.desegment_tcp_streams:FALSE",
        "-o", "http.desegment_body:FALSE",
        "-o", "http.desegment_headers:FALSE",
        "-n", "-l",
        "-T", "fields"
    ]

    for f in fields:
        cmd.extend(["-e", f])

    cmd.extend([
        "-E", "header=y",
        "-E", "separator=,",
        "-E", "quote=d",
        "-E", "occurrence=f"
    ])

     # Run tshark and capture output
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)

    # Load into DataFrame
    from io import StringIO
    df = pd.read_csv(StringIO(result.stdout))

    return df

def extract_response_token(payload_text):
    if pd.isna(payload_text) or payload_text == "":
        return ""

    # Step 1: fix doubled quotes -> normal JSON
    cleaned = payload_text.replace('""', '"')

    # Step 2: try JSON parsing (best case)
    try:
        data = json.loads(cleaned)
        if isinstance(data, dict) and "response" in data:
            return data["response"]
    except:
        pass

    # Step 3: fallback regex (handles partial/streamed JSON packets)
    match = re.search(r'"response"\s*:\s*"(.*?)"', cleaned)
    if match:
        return match.group(1)

    return ""

def create_final_csv(df, output_csv):
    """
    Process DataFrame to:
    1. Decode TCP payload from hex to text
    2. Compute inter-packet time (ipt)
    3. Save final CSV
    """
    df = df.copy()  # avoid modifying original

    # Decode payload hex to UTF-8 text
    if "tcp.payload" in df.columns:
        df["payload_text"] = df["tcp.payload"].apply(
            lambda x: bytes.fromhex(x).decode("utf-8", errors="replace") if pd.notnull(x) else ""
        )
    else:
        df["payload_text"] = ""

    #  Ensure packet timestamp exists
    if "frame.time_epoch" not in df.columns:
        raise ValueError("DataFrame must have 'frame.time_epoch' column")

    # Sort by timestamp to compute inter-packet time correctly
    df = df.sort_values("frame.time_epoch").reset_index(drop=True)

    #  Compute inter-packet time (seconds)
    df["ipt"] = df["frame.time_epoch"].diff().fillna(0)  # first packet IPT = 0
    df["token"] = df["payload_text"].apply(extract_response_token)    #  Save to CSV
    df.to_csv(output_csv, index=False)
    print(f"Saved final CSV to: {output_csv}")

def pcaps_to_csvs(pcap_folder, csv_folder):
    for folder_name in os.listdir(pcap_folder):
        folder_path = os.path.join(pcap_folder, folder_name)

        # Skip non-folders
        if not os.path.isdir(folder_path):
            continue

        csv_current = os.path.join(csv_folder, folder_name)
        os.makedirs(csv_current, exist_ok=True)

        # iterate files inside the subfolder
        for file in os.listdir(folder_path):
            file_path = os.path.join(folder_path, file)
            if file.endswith(".pcap"):
                output_file = os.path.join(csv_current, f"{os.path.splitext(file)[0]}.csv")
                df = filtered_pcap(file_path, output_file)
                create_final_csv(df, output_file)

def csvs_to_categories(csv_models, csv_categories):

    base_folder = Path(csv_categories)

    for category, subcategories in models.categories.items():
        category_path = base_folder / category
        category_path.mkdir(parents=True, exist_ok=True)

        for subcategory in subcategories:
            sub_path = category_path / subcategory
            sub_path.mkdir(exist_ok=True)

    csv_source = Path(csv_models)  # folder where your CSV files are stored

    for category, subcategories in models.categories.items():
        for subcategory, _models in subcategories.items():

            destination = base_folder / category / subcategory
            destination.mkdir(parents=True, exist_ok=True)

            for model in _models:
                safe_name = model.replace(":", "_")

                model_folder = csv_source / safe_name

                if model_folder.exists():

                    for csv_file in model_folder.glob("*.csv"):
                        shutil.copy(csv_file, destination)
                        print(f"Copied {csv_file} → {destination}")

                else:
                    print(f"Folder not found: {model_folder}")
    

if __name__ == "__main__":
    pcap_path = "pcaps/slms"

    csv_models = "csvs/models"
    os.makedirs(csv_models, exist_ok=True) 

    csv_categories="csvs/categories"
    os.makedirs(csv_categories, exist_ok=True)

    # pcaps_to_csvs(pcap_path, csv_models)
    csvs_to_categories(csv_models, csv_categories)

    
    
