#!/usr/bin/env python3
"""
RecoverMap MVP CLI
Scans recovery inventory (cases/INDEX.md, cases/*/intake.md, docs/runbooks/),
builds a relationship graph.json, drafts support appeal/recovery text for X, GitHub, and Outlook,
and lists filenames only from ~/Pictures/Screenshots.
Strictly NO SECRETS, NO PASSWORD GUESSING.
"""

import os
import sys
import json
import re
from pathlib import Path

def scan_cases(base_dir: Path):
    cases_dir = base_dir / "cases"
    cases = []
    if not cases_dir.exists():
        return cases
    
    for item in cases_dir.iterdir():
        if item.is_dir() and item.name != "_template":
            intake_path = item / "intake.md"
            case_data = {
                "slug": item.name,
                "provider": "unknown",
                "identifier": "unknown",
                "channels": [],
                "status": "unknown"
            }
            if intake_path.exists():
                content = intake_path.read_text(encoding="utf-8", errors="ignore")
                for line in content.splitlines():
                    if line.startswith("- **Provider:**") or line.startswith("Provider:"):
                        case_data["provider"] = line.split(":", 1)[1].strip()
                    elif line.startswith("- **Account identifier:**") or line.startswith("Account identifier:"):
                        case_data["identifier"] = line.split(":", 1)[1].strip()
                    elif line.startswith("- **Status:**") or line.startswith("Status:"):
                        case_data["status"] = line.split(":", 1)[1].strip()
                    elif "- [x]" in line:
                        channel = line.split("- [x]", 1)[1].strip()
                        case_data["channels"].append(channel)
            cases.append(case_data)
    return cases

def list_screenshots():
    screenshots_dir = Path.expanduser(Path("~/Pictures/Screenshots"))
    filenames = []
    if screenshots_dir.exists() and screenshots_dir.is_dir():
        for f in sorted(screenshots_dir.iterdir()):
            if f.is_file():
                filenames.append(f.name)
    return filenames

def generate_graph(cases, screenshots):
    nodes = []
    edges = []
    
    for case in cases:
        node_id = f"case_{case['slug']}"
        nodes.append({
            "id": node_id,
            "type": "case",
            "slug": case["slug"],
            "provider": case["provider"],
            "identifier": case["identifier"],
            "status": case["status"],
            "channels": case["channels"]
        })
        
        # Add provider node/edge
        provider_name = case["provider"].split(" ")[0].lower()
        prov_node_id = f"provider_{provider_name}"
        if not any(n["id"] == prov_node_id for n in nodes):
            nodes.append({
                "id": prov_node_id,
                "type": "provider",
                "name": case["provider"]
            })
        edges.append({
            "source": node_id,
            "target": prov_node_id,
            "relation": "targets_provider"
        })
        
        for ch in case["channels"]:
            ch_id = f"channel_{re.sub(r'[^a-z0-9]', '_', ch.lower())[:30]}"
            if not any(n["id"] == ch_id for n in nodes):
                nodes.append({
                    "id": ch_id,
                    "type": "channel",
                    "description": ch
                })
            edges.append({
                "source": node_id,
                "target": ch_id,
                "relation": "has_channel"
            })
            
    for ss in screenshots:
        ss_id = f"screenshot_{re.sub(r'[^a-z0-9]', '_', ss.lower())[:30]}"
        nodes.append({
            "id": ss_id,
            "type": "screenshot",
            "filename": ss
        })
        # Link screenshots loosely to cases if matching or generally
        for case in cases:
            edges.append({
                "source": ss_id,
                "target": f"case_{case['slug']}",
                "relation": "available_evidence_capture"
            })
            
    return {"nodes": nodes, "edges": edges}

def draft_support_texts():
    return {
        "x": (
            "Subject: Account Access Recovery Assistance - X (Twitter)\n\n"
            "Hello X Support Team,\n\n"
            "I am writing to request assistance in recovering access to my X account associated with my primary email address and handle. "
            "I am currently unable to complete standard sign-in due to verification prompts (such as face verification / identity confirmation), "
            "despite having full access to my recovery email inbox and being the rightful owner of the account.\n\n"
            "Account Identifiers:\n"
            "- Handle / Username: (provided securely in account settings / intake)\n"
            "- Email: registered recovery email address\n\n"
            "Please guide me through the secure ownership verification process so I can regain access. No passwords or codes are attached.\n\n"
            "Thank you,\nAccount Owner"
        ),
        "github": (
            "Subject: Account Recovery Assistance - GitHub\n\n"
            "Hello GitHub Support,\n\n"
            "I am requesting assistance to recover access to my GitHub account. I maintain control of my recovery email address and can receive verification messages, "
            "but require support to reset secondary authentication factors or security prompts following device changes.\n\n"
            "Account Identifiers:\n"
            "- Username: (provided in intake)\n"
            "- Primary/Recovery Email: registered email\n\n"
            "Kindly assist with standard account recovery protocol. Thank you.\n\n"
            "Best regards,\nAccount Owner"
        ),
        "outlook": (
            "Subject: Microsoft Account Recovery Appeal\n\n"
            "Hello Microsoft Support Team,\n\n"
            "I need assistance recovering access to my Microsoft / Outlook account. I have access to my alternate contact email and ownership verification details "
            "such as previous account usage information, but automated recovery steps require additional verification.\n\n"
            "Account Identifiers:\n"
            "- Account Email: (provided in intake)\n\n"
            "Please review this support appeal and provide instructions for secure recovery verification.\n\n"
            "Thank you,\nAccount Owner"
        )
    }

def main():
    base_dir = Path(__file__).resolve().parent.parent
    os.chdir(base_dir)
    
    print("[*] Scanning recovery inventory...")
    cases = scan_cases(base_dir)
    screenshots = list_screenshots()
    
    print(f"    Found {len(cases)} case(s) and {len(screenshots)} screenshot(s).")
    
    graph = generate_graph(cases, screenshots)
    
    artifacts_dir = base_dir / "artifacts"
    artifacts_dir.mkdir(exist_ok=True)
    
    graph_path = artifacts_dir / "graph.json"
    graph_path.write_text(json.dumps(graph, indent=2), encoding="utf-8")
    print(f"[*] Wrote graph relationship data to {graph_path}")
    
    drafts = draft_support_texts()
    drafts_path = artifacts_dir / "support_drafts.json"
    drafts_path.write_text(json.dumps(drafts, indent=2), encoding="utf-8")
    print(f"[*] Wrote support text drafts to {drafts_path}")
    
    print("\n=== Screenshots Inventory (Filenames Only) ===")
    for ss in screenshots:
        print(f" - {ss}")
        
    print("\n=== Support Text Draft Previews ===")
    for provider, text in drafts.items():
        print(f"\n--- {provider.upper()} ---")
        print(text[:200] + "...\n")
        
    print("[+] RecoverMap MVP scan and generation complete.")

if __name__ == "__main__":
    main()
