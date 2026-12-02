import subprocess
import os
import sys
import json
from pathlib import Path
from io import StringIO

import pandas as pd

# Server port of the responses: Ollama's 11434 by default (also on the AWS network
# runs, where the client captures on its NIC). Override with --port.
PORT = sys.argv[sys.argv.index("--port") + 1] if "--port" in sys.argv else "11434"

FIELDS = [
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
    "tcp.payload",
]

def filtered_pcap(pcap_path):

    # Runs tshark on a .pcap file and returns 
    # an array (DataFrame) with a line per packet. 
    cmd = [
        "tshark",
        "-r", pcap_path,
        "-Y", f"http && tcp.srcport == {PORT}",
    ]

    # Keep each token/packet seperate and do not reassemble packets. 
    cmd += ["-o", "tcp.desegment_tcp_streams:FALSE"]
    cmd += ["-o", "http.desegment_body:FALSE"]
    cmd += ["-o", "http.desegment_headers:FALSE"]

    # -n = no translation IP/ports into names, quicker.
    # -T fields = output in cols.
    cmd += ["-n", "-l", "-T", "fields"]

    # Add each field we want in a different column.
    for f in FIELDS: 
        cmd += ["-e", f]

    # The output format. 
    cmd += ["-E", "header=y"]
    cmd += ["-E", "separator=,"]
    cmd += ["-E", "quote=d"]
    cmd += ["-E", "occurrence=f"]
    r = subprocess.run(cmd, capture_output=True, text=True, check=True)

    # Read CSV as pandas array. 
    return pd.read_csv(StringIO(r.stdout))



# Function that takes raw content of package and takes the text
# of token. Aka field "response" from JSON parts that contains.
# A packet can contain >= 1 JSON objects, so we read each JSON 
# with raw_decode and we take the "response" as it is. Empty
# "response" should not add comma. 
def extract_response_token(payload_text):
    # if packet does not have content, return empty. 
    if pd.isna(payload_text) or payload_text == "": 
        return ""
    
    text = str(payload_text)
    dec = json.JSONDecoder()

    out = ""      # variable to gather all parts of the text. 
    i = 0         # variable to spot the location at text. 
    n = len(text) # length of text. 


    while i < n:
        j = text.find('{', i) # begin of JSON object. 
        if j == -1: break # if no more '{', stop. 
        try:
            obj, end = dec.raw_decode(text, j) # return object and position that finished. 

            # If object found, take "response" field 
            if isinstance(obj, dict): 
                out += obj.get("response", "")

            i = end
        except json.JSONDecodeError: 
            i = j + 1
    return out




# Function that takes the array of the packets, adds columns that notebook
# needs (payload_text, ipt, token) and saves the final CSV. 
def create_final_csv(df, out_csv):
    df = df.copy()

    # convert raw payload (hex) to text
    if "tcp.payload" in df.columns:

        def hex_to_text(x):
            if pd.isnull(x):
                return ""
            # payload in hex to bytes. 
            return bytes.fromhex(x).decode("utf-8", errors="replace")

        df["payload_text"] = df["tcp.payload"].apply(hex_to_text)
    else:
        df["payload_text"] = ""

    # sorting according to time.
    df = df.sort_values("frame.time_epoch").reset_index(drop=True)

    # IPT (Inter-Packet Time) = time between consecutively packets.
    df["ipt"] = df["frame.time_epoch"].diff().fillna(0)

    df["token"] = df["payload_text"].apply(extract_response_token)
    df.to_csv(out_csv, index=False)

SRC, DST = "pcaps_interleaved/slms", "csvs_interleaved/models"
n = 0
empty = []      #  captures with no response packets (were dropped before)
skipped = []    #  captures that raised an error (were swallowed silently before)
for model in sorted(os.listdir(SRC)):
    sd = Path(SRC)/model
    if not sd.is_dir(): continue
    dd = Path(DST)/model; dd.mkdir(parents=True, exist_ok=True)
    for pcap in sd.glob("*.pcap"):
        try:
            df = filtered_pcap(str(pcap))
            if len(df) == 0:                        #  if there are no response packets
                empty.append(pcap.name)
                print("!! fixed EMPTY (no response packets):", pcap.name)
            create_final_csv(df, dd/(pcap.stem + ".csv")); n += 1
        except Exception as e:
            skipped.append(pcap.name)                #  record instead of silent drop
            print("!! fixed SKIP", pcap.name, "->", e)
print("wrote", n, "CSVs to", DST)
print(f"!! fixed {len(empty)} empty captures: {empty}")
print(f"!! fixed {len(skipped)} skipped (errors): {skipped}")