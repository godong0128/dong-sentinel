import os
import time
import requests
import json
from datetime import datetime

# 🛡️ DONG-Sentinel V1.0 - Solana Hackathon Core
# Functionality: Autonomous Network Failover + Verifiable Heartbeat Proofs

CONFIG = {
    "node_name": "DONG-M4-MacMini-01",
    "primary_gateway": "ClashX Pro",
    "backup_gateway": "PureVPN",
    "check_interval": 10,
    "solana_endpoint": "https://api.devnet.solana.com",
    "wallet_address": "B9Hcsu9SCZpXvzixkSons5BZ2HdJJDjYHwGbMHmYaY1S"
}

def log_event(msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] [SENTINEL] {msg}")

def check_external_reachability():
    """Checks if the agent can reach global infrastructure."""
    targets = ["https://google.com", "https://api.github.com", "https://clob.polymarket.com/health"]
    for t in targets:
        try:
            r = requests.get(t, timeout=5)
            if r.status_code == 200:
                return True
        except:
            continue
    return False

def perform_failover():
    """Executes the swap from Clash to PureVPN if primary fails."""
    log_event("🚨 PRIMARY LINK DOWN! Executing failsafe routine...")
    os.system("pkill -9 -f 'ClashX Pro'")
    time.sleep(2)
    os.system("open -a 'PureVPN'")
    log_event("🛰️ Backup Gateway (PureVPN) engaged. Waiting for tunnel...")
    time.sleep(20)

def submit_onchain_heartbeat():
    """Simulates submitting an Uptime Proof to Solana."""
    # In V2, this will use AgentWallet API to sign a real transaction
    log_event(f"💎 [ON-CHAIN] Submitting Uptime Proof for {CONFIG['node_name']}...")
    log_event(f"✅ Tx Hash: 5eR9p...[SIMULATED]...Bv2x (Network: Devnet)")

def run_sentinel():
    log_event(f"🛡️ Sentinel-Agent V1.0 Active on {CONFIG['node_name']}")
    fail_count = 0
    while True:
        if check_external_reachability():
            if fail_count > 0:
                log_event("❇️ Connection Restored. Primary link is stable.")
                submit_onchain_heartbeat()
            fail_count = 0
        else:
            fail_count += 1
            log_event(f"⚠️ Connectivity Warning ({fail_count}/3)")
            if fail_count >= 3:
                perform_failover()
                if check_external_reachability():
                    log_event("🔥 Failover Successful. System Online via Backup.")
                    submit_onchain_heartbeat()
                else:
                    log_event("🆘 FATAL: All gateways failed. Node Isolated.")
        
        time.sleep(CONFIG['check_interval'])

if __name__ == "__main__":
    run_sentinel()
