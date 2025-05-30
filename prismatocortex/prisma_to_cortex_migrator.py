#!/usr/bin/env python3
"""
Prisma Cloud to Cortex Cloud Migration Utility
Advanced security policy and configuration migration platform
"""

import json
import sys
import os
from typing import Dict, Any, List
from datetime import datetime

def load_prisma_data(filepath: str) -> Dict[str, Any]:
    """Load Prisma Cloud data from JSON file"""
    with open(filepath, 'r') as f:
        return json.load(f)

def generate_cortex_policy(prisma_policy: Dict[str, Any]) -> str:
    """Generate Cortex Cloud policy from Prisma Cloud policy"""
    policy_id = prisma_policy.get("policyId", "unknown")
    policy_name = prisma_policy.get("name", "Unknown Policy").replace(" ", "_").lower()
    severity = prisma_policy.get("severity", "Medium").lower()
    category = prisma_policy.get("category", "General").lower()
    
    # Generate Cortex policy based on policy type and rule
    cortex_template = f'''# Cortex Cloud Security Policy: {prisma_policy.get("name", "Unknown Policy")}
# Migrated from Prisma Cloud Policy ID: {policy_id}
# Severity: {severity.title()}
# Category: {category.title()}
# Migration Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

{{
    "policy": {{
        "id": "{policy_id}",
        "name": "{prisma_policy.get("name", "Unknown Policy")}",
        "description": "{prisma_policy.get("description", "Migrated from Prisma Cloud")}",
        "severity": "{severity}",
        "category": "{category}",
        "compliance_frameworks": {json.dumps(prisma_policy.get("compliance", []))},
        "cortex_integration": {{
            "xdr_correlation": true,
            "attack_surface_management": true,
            "cloud_security_posture": true,
            "endpoint_protection": true
        }},
        "detection_rule": {{
            "type": "behavioral_analysis",
            "conditions": {generate_cortex_conditions(prisma_policy)},
            "actions": ["alert", "block", "quarantine"],
            "automation": {{
                "auto_remediation": {str(severity in ["high", "critical"]).lower()},
                "threat_hunting": true,
                "incident_creation": true
            }}
        }},
        "migration_metadata": {{
            "source": "prisma_cloud",
            "migration_tool": "rex_ai_palooza_cortex_migrator",
            "migration_date": "{datetime.now().isoformat()}",
            "original_policy_id": "{policy_id}",
            "validation_status": "pending"
        }}
    }}
}}

# Remediation Steps:
# {prisma_policy.get("remediation", "No remediation provided")}

# XDR Integration:
# - Endpoint detection and response correlation
# - Network traffic analysis
# - Cloud workload protection
# - Identity and access monitoring
'''
    return cortex_template

def generate_cortex_conditions(prisma_policy: Dict[str, Any]) -> str:
    """Generate Cortex conditions based on Prisma policy type"""
    policy_type = prisma_policy.get("policyType", "run_once").lower()
    rule = prisma_policy.get("rule", {})
    
    # Map Prisma rule to Cortex detection logic
    conditions = {
        "policy_type": policy_type,
        "resource_types": rule.get("resourceTypes", []),
        "cloud_providers": ["aws", "azure", "gcp"],
        "detection_methods": ["static_analysis", "runtime_monitoring", "behavioral_analysis"],
        "threat_indicators": {
            "severity_threshold": prisma_policy.get("severity", "Medium").lower(),
            "risk_score": map_severity_to_risk_score(prisma_policy.get("severity", "Medium")),
            "attack_stages": ["reconnaissance", "lateral_movement", "exfiltration"],
            "mitre_tactics": extract_mitre_tactics(prisma_policy)
        }
    }
    
    if policy_type == "config":
        conditions.update({
            "configuration_drift": True,
            "compliance_violations": True,
            "misconfigurations": rule.get("criteria", "")
        })
    elif policy_type == "network":
        conditions.update({
            "network_anomalies": True,
            "traffic_analysis": True,
            "connection_monitoring": True
        })
    elif policy_type == "audit_event":
        conditions.update({
            "event_correlation": True,
            "user_behavior_analysis": True,
            "privilege_escalation": True
        })
    
    return json.dumps(conditions, indent=2)

def map_severity_to_risk_score(severity: str) -> int:
    """Map Prisma severity to Cortex risk score (1-10)"""
    severity_map = {
        "informational": 2,
        "low": 3,
        "medium": 5,
        "high": 8,
        "critical": 10
    }
    return severity_map.get(severity.lower(), 5)

def extract_mitre_tactics(prisma_policy: Dict[str, Any]) -> List[str]:
    """Extract MITRE ATT&CK tactics from Prisma policy"""
    # Basic mapping of common security issues to MITRE tactics
    policy_name = prisma_policy.get("name", "").lower()
    description = prisma_policy.get("description", "").lower()
    
    tactics = []
    if any(keyword in policy_name or keyword in description for keyword in ["access", "permission", "iam"]):
        tactics.extend(["initial-access", "privilege-escalation"])
    if any(keyword in policy_name or keyword in description for keyword in ["network", "security group", "firewall"]):
        tactics.extend(["lateral-movement", "command-and-control"])
    if any(keyword in policy_name or keyword in description for keyword in ["data", "storage", "bucket"]):
        tactics.extend(["collection", "exfiltration"])
    if any(keyword in policy_name or keyword in description for keyword in ["logging", "audit", "monitoring"]):
        tactics.extend(["defense-evasion"])
    
    return list(set(tactics)) if tactics else ["defense-evasion"]

def map_policy(prisma_policy: Dict[str, Any]) -> Dict[str, Any]:
    """Enhanced policy mapping with Cortex-specific features"""
    return {
        "policy_id": prisma_policy.get("policyId", ""),
        "name": prisma_policy.get("name", ""),
        "description": prisma_policy.get("description", ""),
        "severity": prisma_policy.get("severity", "Medium"),
        "category": prisma_policy.get("category", "General"),
        "policy_type": prisma_policy.get("policyType", "run_once"),
        "compliance_frameworks": prisma_policy.get("compliance", []),
        "labels": prisma_policy.get("labels", []),
        "cortex_framework": map_to_cortex_framework(prisma_policy),
        "migration_status": "✅ Migrated",
        "risk_level": prisma_policy.get("severity", "Medium"),
        "modifications": determine_modifications(prisma_policy),
        "cortex_features": {
            "xdr_integration": True,
            "attack_surface_management": True,
            "cloud_security_posture": True,
            "endpoint_detection": True,
            "threat_intelligence": True,
            "automated_response": True
        }
    }

def map_to_cortex_framework(prisma_policy: Dict[str, Any]) -> str:
    """Map Prisma policy to Cortex framework"""
    policy_type = prisma_policy.get("policyType", "").lower()
    category = prisma_policy.get("category", "").lower()
    
    if "iam" in category or "identity" in category:
        return "Cortex Identity Protection"
    elif "network" in category or "vpc" in category:
        return "Cortex Network Security"
    elif "storage" in category or "data" in category:
        return "Cortex Data Protection"
    elif "compute" in category or "workload" in category:
        return "Cortex Workload Protection"
    elif "kubernetes" in category or "container" in category:
        return "Cortex Container Security"
    elif "audit" in category or "logging" in category:
        return "Cortex Audit & Compliance"
    else:
        return "Cortex Cloud Security"

def determine_modifications(prisma_policy: Dict[str, Any]) -> str:
    """Determine what modifications were needed during migration"""
    severity = prisma_policy.get("severity", "Medium").lower()
    policy_type = prisma_policy.get("policyType", "").lower()
    
    if severity in ["critical", "high"]:
        return "Enhanced with XDR correlation"
    elif policy_type == "config":
        return "Updated for cloud-native detection"
    else:
        return "Standard migration"

def map_resource(prisma_resource: Dict[str, Any]) -> Dict[str, Any]:
    """Enhanced resource mapping with Cortex integration"""
    return {
        "resource_id": prisma_resource.get("resourceId", ""),
        "resource_name": prisma_resource.get("resourceName", ""),
        "resource_type": prisma_resource.get("resourceType", ""),
        "cloud_provider": prisma_resource.get("cloudType", ""),
        "region": prisma_resource.get("regionId", ""),
        "account_id": prisma_resource.get("accountId", ""),
        "cortex_asset_type": map_to_cortex_asset_type(prisma_resource),
        "protection_status": "Protected by Cortex",
        "monitoring_enabled": True,
        "xdr_coverage": True
    }

def map_to_cortex_asset_type(prisma_resource: Dict[str, Any]) -> str:
    """Map Prisma resource type to Cortex asset type"""
    resource_type = prisma_resource.get("resourceType", "").lower()
    
    if "ec2" in resource_type or "vm" in resource_type:
        return "Virtual Machine"
    elif "s3" in resource_type or "storage" in resource_type:
        return "Storage Account"
    elif "rds" in resource_type or "database" in resource_type:
        return "Database"
    elif "lambda" in resource_type or "function" in resource_type:
        return "Serverless Function"
    elif "iam" in resource_type or "user" in resource_type:
        return "Identity"
    else:
        return "Cloud Resource"

def map_compliance_framework(framework: Dict[str, Any]) -> Dict[str, Any]:
    """Map compliance framework data to Cortex format"""
    return {
        "framework_name": framework.get("name", ""),
        "requirements": framework.get("requirements", []),
        "cortex_compliance_mapping": True,
        "automated_assessment": True,
        "continuous_monitoring": True
    }

def map_security_finding(finding: Dict[str, Any]) -> Dict[str, Any]:
    """Map security findings to Cortex format with XDR correlation"""
    return {
        "finding_id": finding.get("id", ""),
        "title": finding.get("title", ""),
        "severity": finding.get("severity", "Medium"),
        "status": finding.get("status", "Open"),
        "resource_id": finding.get("resourceId", ""),
        "cortex_incident_id": f"CORTEX-{finding.get('id', 'unknown')}",
        "xdr_correlation": True,
        "threat_score": map_severity_to_risk_score(finding.get("severity", "Medium")),
        "automated_response": finding.get("severity", "Medium").lower() in ["high", "critical"],
        "investigation_priority": calculate_investigation_priority(finding)
    }

def calculate_investigation_priority(finding: Dict[str, Any]) -> str:
    """Calculate investigation priority for Cortex incident"""
    severity = finding.get("severity", "Medium").lower()
    if severity == "critical":
        return "P1 - Critical"
    elif severity == "high":
        return "P2 - High"
    elif severity == "medium":
        return "P3 - Medium"
    else:
        return "P4 - Low"

def migrate_prisma_to_cortex(prisma_data: Dict[str, Any]) -> Dict[str, Any]:
    """Comprehensive migration from Prisma Cloud to Cortex format"""
    migration_report = {
        "migration_metadata": {
            "source_platform": "Prisma Cloud",
            "target_platform": "Cortex Cloud",
            "migration_tool": "Rex-AI-Palooza Cortex Migrator",
            "migration_date": datetime.now().isoformat(),
            "migration_version": "1.0.0"
        },
        "summary": {
            "total_policies": 0,
            "migrated_policies": 0,
            "failed_policies": 0,
            "total_resources": 0,
            "protected_resources": 0,
            "compliance_frameworks": 0
        },
        "policies": [],
        "resources": [],
        "compliance_mappings": [],
        "security_findings": [],
        "cortex_configurations": {
            "xdr_integration": True,
            "attack_surface_management": True,
            "cloud_security_posture": True,
            "endpoint_protection": True,
            "threat_intelligence": True,
            "automated_incident_response": True
        }
    }
    
    # Process policies
    if "policies" in prisma_data:
        policies = prisma_data["policies"] if isinstance(prisma_data["policies"], list) else [prisma_data["policies"]]
        migration_report["summary"]["total_policies"] = len(policies)
        
        for policy in policies:
            try:
                mapped_policy = map_policy(policy)
                migration_report["policies"].append(mapped_policy)
                migration_report["summary"]["migrated_policies"] += 1
            except Exception as e:
                migration_report["summary"]["failed_policies"] += 1
                print(f"Failed to migrate policy {policy.get('name', 'unknown')}: {e}")
    
    # Process resources
    if "resources" in prisma_data:
        resources = prisma_data["resources"] if isinstance(prisma_data["resources"], list) else [prisma_data["resources"]]
        migration_report["summary"]["total_resources"] = len(resources)
        
        for resource in resources:
            try:
                mapped_resource = map_resource(resource)
                migration_report["resources"].append(mapped_resource)
                migration_report["summary"]["protected_resources"] += 1
            except Exception as e:
                print(f"Failed to migrate resource {resource.get('resourceId', 'unknown')}: {e}")
    
    # Process compliance frameworks
    if "compliance" in prisma_data:
        frameworks = prisma_data["compliance"] if isinstance(prisma_data["compliance"], list) else [prisma_data["compliance"]]
        migration_report["summary"]["compliance_frameworks"] = len(frameworks)
        
        for framework in frameworks:
            try:
                mapped_framework = map_compliance_framework(framework)
                migration_report["compliance_mappings"].append(mapped_framework)
            except Exception as e:
                print(f"Failed to migrate compliance framework: {e}")
    
    # Process security findings
    if "findings" in prisma_data:
        findings = prisma_data["findings"] if isinstance(prisma_data["findings"], list) else [prisma_data["findings"]]
        
        for finding in findings:
            try:
                mapped_finding = map_security_finding(finding)
                migration_report["security_findings"].append(mapped_finding)
            except Exception as e:
                print(f"Failed to migrate finding {finding.get('id', 'unknown')}: {e}")
    
    return migration_report

def save_cortex_data(cortex_data: Dict[str, Any], filepath: str = "cortex_output.json"):
    """Save migrated data to Cortex format"""
    with open(filepath, 'w') as f:
        json.dump(cortex_data, f, indent=2)

def save_cortex_policies(cortex_data: Dict[str, Any], output_dir: str = "cortex_policies"):
    """Save individual Cortex policy files"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    policies = cortex_data.get("policies", [])
    
    for policy in policies:
        policy_name = policy.get("name", "unknown_policy").replace(" ", "_").lower()
        filename = f"{output_dir}/{policy_name}.json"
        
        # Create Cortex policy structure
        cortex_policy = {
            "cortex_policy": policy,
            "xdr_rules": generate_xdr_rules(policy),
            "automation_playbooks": generate_automation_playbooks(policy)
        }
        
        with open(filename, 'w') as f:
            json.dump(cortex_policy, f, indent=2)

def generate_xdr_rules(policy: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate XDR correlation rules for the policy"""
    return [
        {
            "rule_name": f"XDR_Correlation_{policy.get('name', 'Unknown').replace(' ', '_')}",
            "description": f"XDR correlation rule for {policy.get('name', 'Unknown')} policy",
            "correlation_logic": "Multi-vector threat detection and response",
            "data_sources": ["endpoint", "network", "cloud", "identity"],
            "trigger_conditions": policy.get("cortex_features", {}),
            "response_actions": ["alert", "investigate", "contain", "remediate"]
        }
    ]

def generate_automation_playbooks(policy: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate automation playbooks for the policy"""
    return [
        {
            "playbook_name": f"Auto_Response_{policy.get('name', 'Unknown').replace(' ', '_')}",
            "description": f"Automated response playbook for {policy.get('name', 'Unknown')} violations",
            "trigger_conditions": [f"Policy violation: {policy.get('name', 'Unknown')}"],
            "automation_steps": [
                "Create incident",
                "Gather evidence",
                "Analyze threat scope",
                "Execute containment",
                "Notify security team",
                "Generate report"
            ],
            "escalation_criteria": {
                "high_severity": True,
                "multiple_violations": True,
                "executive_notification": policy.get("risk_level", "Medium").lower() in ["high", "critical"]
            }
        }
    ]

def main():
    """Main migration execution"""
    if len(sys.argv) < 2:
        print("Usage: python prisma_to_cortex_migrator.py <prisma_data.json>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else "cortex_output.json"
    
    print(f"🚀 Starting Prisma Cloud to Cortex Cloud Migration...")
    print(f"📂 Input file: {input_file}")
    print(f"📂 Output file: {output_file}")
    
    try:
        # Load Prisma data
        prisma_data = load_prisma_data(input_file)
        print(f"✅ Loaded Prisma Cloud data successfully")
        
        # Migrate to Cortex format
        cortex_data = migrate_prisma_to_cortex(prisma_data)
        print(f"✅ Migration completed successfully")
        
        # Save results
        save_cortex_data(cortex_data, output_file)
        save_cortex_policies(cortex_data)
        
        # Print summary
        summary = cortex_data["summary"]
        print(f"\n📊 Migration Summary:")
        print(f"   • Total Policies: {summary['total_policies']}")
        print(f"   • Migrated Policies: {summary['migrated_policies']}")
        print(f"   • Failed Policies: {summary['failed_policies']}")
        print(f"   • Protected Resources: {summary['protected_resources']}")
        print(f"   • Compliance Frameworks: {summary['compliance_frameworks']}")
        print(f"\n🎯 Cortex Cloud migration completed successfully!")
        
    except Exception as e:
        print(f"❌ Migration failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
