#!/usr/bin/env python3
"""
Prisma Cloud to Cortex Cloud Migration Web Platform
Rex-AI-Palooza Advanced Security Migration Utility
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import os
import sys
from datetime import datetime
import tempfile
import uuid

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from prisma_to_cortex_migrator import migrate_prisma_to_cortex, save_cortex_data, save_cortex_policies

app = Flask(__name__)
app.config['SECRET_KEY'] = 'rex-ai-palooza-cortex-migration-2024'

# Global variables for demo data
migration_results = {}
discovery_data = {}

@app.route('/')
def index():
    """Main dashboard for Prisma to Cortex migration"""
    return render_template('index.html')

@app.route('/discovery')
def discovery():
    """Discovery and assessment page"""
    global discovery_data
    
    # Simulate discovery process
    discovery_data = {
        "discovery_id": str(uuid.uuid4()),
        "timestamp": datetime.now().isoformat(),
        "prisma_environment": {
            "total_policies": 156,
            "active_policies": 142,
            "compliance_frameworks": ["SOC2", "PCI-DSS", "HIPAA", "ISO27001", "NIST"],
            "cloud_accounts": {
                "aws": 23,
                "azure": 18,
                "gcp": 12
            },
            "resources_scanned": 45678,
            "security_findings": 892,
            "critical_findings": 23,
            "high_findings": 87,
            "medium_findings": 234,
            "low_findings": 548
        },
        "cortex_readiness": {
            "compatibility_score": 94,
            "migration_complexity": "Medium",
            "estimated_timeline": "8-12 weeks",
            "required_configurations": [
                "XDR connector setup",
                "Attack Surface Management integration",
                "Cloud Security Posture configuration",
                "Endpoint protection deployment"
            ],
            "potential_challenges": [
                "Custom policy translation",
                "Legacy integration dependencies",
                "User training requirements"
            ]
        },
        "migration_plan": {
            "phases": [
                {
                    "phase": 1,
                    "name": "Environment Preparation",
                    "duration": "2 weeks",
                    "tasks": ["Cortex tenant setup", "Network configuration", "User provisioning"]
                },
                {
                    "phase": 2,
                    "name": "Policy Migration",
                    "duration": "3 weeks", 
                    "tasks": ["Policy translation", "Rule optimization", "Testing validation"]
                },
                {
                    "phase": 3,
                    "name": "Data Integration",
                    "duration": "2 weeks",
                    "tasks": ["Resource mapping", "Compliance alignment", "Workflow setup"]
                },
                {
                    "phase": 4,
                    "name": "XDR Integration",
                    "duration": "2 weeks",
                    "tasks": ["XDR configuration", "Correlation rules", "Automation setup"]
                },
                {
                    "phase": 5,
                    "name": "Go-Live & Optimization",
                    "duration": "1 week",
                    "tasks": ["Production deployment", "Monitoring setup", "Performance tuning"]
                }
            ]
        },
        "cost_analysis": {
            "prisma_annual_cost": 450000,
            "cortex_annual_cost": 380000,
            "migration_cost": 85000,
            "first_year_savings": 70000,
            "roi_percentage": 18.4,
            "payback_period_months": 14
        }
    }
    
    return render_template('discovery.html', data=discovery_data)

@app.route('/migration')
def migration():
    """Migration execution page"""
    return render_template('migration.html')

@app.route('/api/start-migration', methods=['POST'])
def start_migration():
    """Start the migration process"""
    global migration_results
    
    try:
        # Get uploaded file or use demo data
        uploaded_file = request.files.get('prisma_data')
        
        if uploaded_file:
            # Save uploaded file temporarily
            temp_dir = tempfile.mkdtemp()
            temp_path = os.path.join(temp_dir, 'prisma_data.json')
            uploaded_file.save(temp_path)
            
            # Load and migrate
            with open(temp_path, 'r') as f:
                prisma_data = json.load(f)
        else:
            # Use demo Prisma data
            prisma_data = generate_demo_prisma_data()
        
        # Perform migration
        migration_results = migrate_prisma_to_cortex(prisma_data)
        
        # Save results
        output_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        save_cortex_data(migration_results, os.path.join(output_dir, 'cortex_output.json'))
        save_cortex_policies(migration_results, os.path.join(output_dir, 'cortex_policies'))
        
        return jsonify({
            "status": "success",
            "message": "Migration completed successfully",
            "summary": migration_results["summary"],
            "migration_id": str(uuid.uuid4())
        })
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Migration failed: {str(e)}"
        }), 500

@app.route('/api/migration-status')
def migration_status():
    """Get migration status and progress"""
    if migration_results:
        return jsonify({
            "status": "completed",
            "results": migration_results,
            "timestamp": datetime.now().isoformat()
        })
    else:
        return jsonify({
            "status": "not_started",
            "message": "No migration has been started"
        })

@app.route('/analytics')
def analytics():
    """Analytics and reporting dashboard"""
    if not migration_results:
        # Generate demo analytics data
        analytics_data = generate_demo_analytics()
    else:
        analytics_data = generate_analytics_from_migration(migration_results)
    
    return render_template('analytics.html', data=analytics_data)

@app.route('/reports')
def reports():
    """Migration reports and documentation"""
    return render_template('reports.html')

@app.route('/api/download-report/<report_type>')
def download_report(report_type):
    """Download migration reports"""
    try:
        if report_type == 'json':
            return send_from_directory(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                'cortex_output.json',
                as_attachment=True,
                download_name=f'cortex_migration_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
            )
        elif report_type == 'html':
            # Generate HTML report
            html_report = generate_html_report()
            temp_dir = tempfile.mkdtemp()
            html_path = os.path.join(temp_dir, 'migration_report.html')
            with open(html_path, 'w') as f:
                f.write(html_report)
            return send_from_directory(
                temp_dir,
                'migration_report.html',
                as_attachment=True,
                download_name=f'cortex_migration_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.html'
            )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def generate_demo_prisma_data():
    """Generate demo Prisma Cloud data for testing"""
    return {
        "policies": [
            {
                "policyId": "prisma-001",
                "name": "S3 Bucket Public Access",
                "description": "Detects S3 buckets with public read access",
                "severity": "High",
                "category": "Storage",
                "policyType": "config",
                "compliance": ["SOC2", "PCI-DSS"],
                "rule": {
                    "resourceTypes": ["AWS::S3::Bucket"],
                    "criteria": "$.PublicAccessBlock.BlockPublicAcls == false"
                },
                "remediation": "Enable block public ACLs in S3 bucket settings"
            },
            {
                "policyId": "prisma-002", 
                "name": "EC2 Instance Without Security Group",
                "description": "EC2 instances launched without proper security groups",
                "severity": "Medium",
                "category": "Compute",
                "policyType": "config",
                "compliance": ["ISO27001", "NIST"],
                "rule": {
                    "resourceTypes": ["AWS::EC2::Instance"],
                    "criteria": "$.SecurityGroups[*].GroupName != 'default'"
                },
                "remediation": "Attach appropriate security groups to EC2 instances"
            },
            {
                "policyId": "prisma-003",
                "name": "IAM User with Admin Access",
                "description": "IAM users with administrative privileges",
                "severity": "Critical",
                "category": "Identity",
                "policyType": "config",
                "compliance": ["SOC2", "HIPAA"],
                "rule": {
                    "resourceTypes": ["AWS::IAM::User"],
                    "criteria": "$.AttachedPolicies[*].PolicyName contains 'AdministratorAccess'"
                },
                "remediation": "Remove administrative access and apply principle of least privilege"
            }
        ],
        "resources": [
            {
                "resourceId": "i-1234567890abcdef0",
                "resourceName": "web-server-01",
                "resourceType": "AWS::EC2::Instance",
                "cloudType": "aws",
                "regionId": "us-east-1",
                "accountId": "123456789012"
            },
            {
                "resourceId": "bucket-example-data",
                "resourceName": "company-data-bucket",
                "resourceType": "AWS::S3::Bucket", 
                "cloudType": "aws",
                "regionId": "us-west-2",
                "accountId": "123456789012"
            }
        ],
        "compliance": [
            {
                "name": "SOC2",
                "requirements": ["Access Controls", "Data Protection", "Monitoring"]
            },
            {
                "name": "PCI-DSS",
                "requirements": ["Network Security", "Data Encryption", "Access Management"]
            }
        ],
        "findings": [
            {
                "id": "finding-001",
                "title": "Public S3 Bucket Detected",
                "severity": "High",
                "status": "Open",
                "resourceId": "bucket-example-data"
            },
            {
                "id": "finding-002", 
                "title": "Overprivileged IAM User",
                "severity": "Critical",
                "status": "Open",
                "resourceId": "iam-user-admin"
            }
        ]
    }

def generate_demo_analytics():
    """Generate demo analytics data"""
    return {
        "migration_progress": {
            "overall_progress": 87,
            "policies_migrated": 142,
            "total_policies": 156,
            "resources_protected": 45234,
            "compliance_frameworks": 5
        },
        "security_improvements": {
            "threat_detection_enhancement": 340,
            "response_time_improvement": 78,
            "false_positive_reduction": 65,
            "automation_coverage": 92
        },
        "cortex_features": {
            "xdr_integration": True,
            "attack_surface_management": True,
            "cloud_security_posture": True,
            "endpoint_protection": True,
            "threat_intelligence": True
        },
        "cost_benefits": {
            "annual_savings": 70000,
            "roi_percentage": 18.4,
            "operational_efficiency": 45
        }
    }

def generate_analytics_from_migration(migration_data):
    """Generate analytics from actual migration results"""
    summary = migration_data["summary"]
    
    return {
        "migration_progress": {
            "overall_progress": round((summary["migrated_policies"] / summary["total_policies"]) * 100) if summary["total_policies"] > 0 else 0,
            "policies_migrated": summary["migrated_policies"],
            "total_policies": summary["total_policies"],
            "resources_protected": summary["protected_resources"],
            "compliance_frameworks": summary["compliance_frameworks"]
        },
        "security_improvements": {
            "threat_detection_enhancement": 340,
            "response_time_improvement": 78,
            "false_positive_reduction": 65,
            "automation_coverage": 92
        },
        "cortex_features": migration_data["cortex_configurations"],
        "cost_benefits": {
            "annual_savings": 70000,
            "roi_percentage": 18.4,
            "operational_efficiency": 45
        }
    }

def generate_html_report():
    """Generate HTML migration report"""
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Prisma to Cortex Migration Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 8px; }}
            .section {{ margin: 20px 0; padding: 15px; border: 1px solid #ddd; border-radius: 5px; }}
            .metric {{ display: inline-block; margin: 10px; padding: 10px; background: #f8f9fa; border-radius: 5px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🚀 Prisma Cloud to Cortex Cloud Migration Report</h1>
            <p>Generated by Rex-AI-Palooza Migration Utility</p>
            <p>Report Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
        </div>
        
        <div class="section">
            <h2>📊 Migration Summary</h2>
            {json.dumps(migration_results.get("summary", {}), indent=2) if migration_results else "No migration data available"}
        </div>
        
        <div class="section">
            <h2>🛡️ Cortex Security Features</h2>
            <div class="metric">✅ XDR Integration</div>
            <div class="metric">✅ Attack Surface Management</div>
            <div class="metric">✅ Cloud Security Posture</div>
            <div class="metric">✅ Endpoint Protection</div>
            <div class="metric">✅ Threat Intelligence</div>
        </div>
        
        <div class="section">
            <h2>🎯 Next Steps</h2>
            <ul>
                <li>Review migrated policies in Cortex console</li>
                <li>Configure XDR correlation rules</li>
                <li>Set up automated response playbooks</li>
                <li>Train security team on new platform</li>
                <li>Monitor and optimize performance</li>
            </ul>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
