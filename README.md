# HealthConnect Infrastructure Capstone

## Project Overview

This project demonstrates the modernization of a fictional healthcare and telemedicine organization's cloud infrastructure.

The solution uses Google Cloud Platform (GCP), Terraform, and Ansible to provision and manage a segmented cloud network, secure administrative access, and automated server configuration.

The project emphasizes infrastructure as code, identity-based access control, network security, configuration management, and cloud audit logging.


## Project Status

- Sprint 1: Secure network foundation completed.
- Sprint 2: Identity management, audit logging, and Ansible orchestration completed.
- Sprint 3: Multi-tier data isolation, PostgreSQL deployment, and RBAC implementation completed.
- Sprint 4: Redundant web infrastructure, load balancing, monitoring, alerting, and Ansible remediation completed.

## Architecture

The infrastructure includes:

- **Custom VPC:** A manually configured Google Cloud virtual private cloud.
- **Network segmentation:** Three subnets separating public, application, and data tiers.
- **Cloud Router and Cloud NAT:** Controlled outbound connectivity for private resources.
- **Firewall rules:** Restricted administrative access through Google's IAP TCP forwarding range.
- **Private application tier:** Two Debian 12 web servers without external IP addresses.
- **Isolated database VM:** Dedicated PostgreSQL server within the data subnet.
- **Inter-tier firewall:** Restricted PostgreSQL access from application-tagged instances.
- **Identity-Aware Proxy (IAP):** Secure administrative SSH access.
- **OS Login:** Centralized identity-based Linux authentication.
- **Global HTTP load balancing:** Common entry point for the redundant web tier.
- **Cloud Monitoring:** Log-based error detection and email notification.

## Configuration Management

The original Sprint 2 and Sprint 3 Ansible playbooks include:

- `ansible/site.yml` — Installs baseline utilities and creates and verifies a configuration proof file.
- `ansible/web_setup.yml` — Installs and configures Nginx and deploys a demonstration HealthConnect homepage.

- `ansible/deploy_app.yml` — Installs PostgreSQL, configures host-based authentication, and verifies internal connectivity.
- `ansible/init_db.yml` — Initializes the database, application role, schema, and restricted permissions.

The Sprint 2 baseline and web deployment playbooks were tested for idempotence. Subsequent executions completed with zero configuration changes.

The Ansible inventory is maintained locally and excluded from Git.

## Sprint 3 - Data Isolation and RBAC

Sprint 3 extends the existing infrastructure with a dedicated
PostgreSQL database tier.

### Database Architecture

| Component | Private IP | Purpose |
|---|---|---|
| hc-test-vm | 10.0.2.2 | Application server |
| hc-db-vm | 10.0.3.2 | PostgreSQL database |

Neither instance has an external IP address.

### Defense in Depth

1. Network layer: Tag-based firewall restrictions on TCP port 5432.
2. Host layer: PostgreSQL host-based authentication using SCRAM-SHA-256.
3. Database layer: Restricted SELECT and INSERT permissions.
4. Credential management: Interactive password entry instead of hardcoded credentials.

### Validation

- Successful PostgreSQL installation and configuration.
- Successful application-to-database connectivity.
- Successful database initialization.
- Successful retrieval of synthetic patient records.
- Read-only effective privilege verification.

See the Sprint 3 implementation and validation documents for details.

## Sprint 4 - High Availability and Observability

Sprint 4 extends the application tier with a second web server,
global HTTP load balancing, centralized application monitoring,
and repeatable configuration recovery.

### Architecture

| Component | Private IP | Purpose |
|---|---|---|
| hc-test-vm | 10.0.2.2 | Web application server |
| hc-web-2 | 10.0.2.3 | Additional web application server |
| hc-db-vm | 10.0.3.2 | PostgreSQL database |

### Operational Lifecycle

1. **Scale:** Deploy redundant application servers.
2. **Distribute:** Configure global HTTP load balancing.
3. **Observe:** Collect application errors through Google Cloud Ops Agent.
4. **Notify:** Generate email alerts using a log-based counter metric.
5. **Recover:** Restore database authentication through Ansible.

### Validation

- Successful application deployment on both web servers.
- Successful external load balancer access.
- Successful controlled database failure simulation.
- Successful centralized DB_ERROR log collection.
- Successful Cloud Monitoring incident and email delivery.
- Successful Ansible remediation and portal recovery.

Sprint 4 playbooks are maintained separately in `ansible/sprint4/`.
The public repository externalizes database credentials using
Ansible Vault and protected application configuration.

The architecture provides same-zone web redundancy rather than
full multi-zone availability. The database remains a single
instance, and remediation is manually initiated.

### Documentation

- [Sprint 4 Implementation](documentation/implementation/sprint-4-ha-self-healing.md)
- [Sprint 4 Validation Results](documentation/testing/sprint-4-validation-results.md)

## Audit Logging

Cloud Audit Logs were examined to validate administrative and identity-related activity.

Testing included:

- Compute Admin Activity events generated through a VM metadata update.
- OS Login Data Access events, including login-profile and policy-check operations.

These tests demonstrate how cloud administrative activity can be examined through centralized logging.

## Technology Stack

- Google Cloud Platform (GCP)
- Terraform
- Ansible
- Debian 12
- Nginx
- PostgreSQL 15
- Google Cloud SDK
- Identity-Aware Proxy (IAP)
- OS Login
- Cloud Audit Logs
- Google Cloud Ops Agent
- Cloud Logging and Cloud Monitoring
- Global HTTP Application Load Balancing
- Python CGI and psycopg2
- Ansible Vault
- Git and GitHub
- WSL Ubuntu / Git Bash

## Repository Structure

```text
HC-Infrastructure-Capstone/
├── ansible/
│   ├── deploy_app.yml
│   ├── init_db.yml
│   ├── site.yml
│   ├── web_setup.yml
│   └── sprint4/
│       ├── deploy_app.yml
│       ├── fetch_data.py
│       ├── init_db.yml
│       ├── inventory.example.ini
│       └── web_setup.yml
├── documentation/
│   ├── implementation/
│   │   ├── sprint-2-identity-audit-orchestration.md
│   │   ├── sprint-3-data-isolation-rbac.md
│   │   └── sprint-4-ha-self-healing.md
│   ├── testing/
│   │   ├── sprint-2-validation-results.md
│   │   ├── sprint-3-validation-results.md
│   │   └── sprint-4-validation-results.md
│   └── screenshots/
├── terraform/
│   ├── network.tf
│   ├── provider.tf
│   ├── variables.tf
│   └── .terraform.lock.hcl
├── .gitignore
└── README.md
```

Local Terraform state, variable files, credentials, SSH keys, and Ansible inventory files are excluded from version control.

## Validation and Testing

The implementation was validated through:

1. Terraform configuration validation and planning.
2. Deployment and verification of Google Cloud network resources.
3. Confirmation that the test VM has no external IP address.
4. Successful SSH access through IAP and OS Login.
5. Successful Ansible connectivity testing.
6. Baseline configuration deployment and idempotence testing.
7. Nginx deployment and local homepage verification.
8. Nginx playbook idempotence testing.
9. Retrieval of Compute Admin Activity and OS Login audit events.

Detailed implementation and test results are available in the `documentation/` directory.

## Security Considerations

The project demonstrates foundational cloud security practices:

- No public IP address on the test VM.
- Administrative SSH restricted to IAP.
- Centralized identity management through OS Login and IAM.
- Segmented network architecture.
- Controlled outbound connectivity through Cloud NAT.
- Automated configuration management.
- Centralized audit logging.
- Exclusion of sensitive local configuration files from Git.

This is an academic demonstration, not a production-ready healthcare environment. It does not process real patient information or establish HIPAA compliance.

## Cost Management

Cloud resources were deployed temporarily for implementation and testing. Following successful Sprint 4 validation, all 14 Terraform-managed resources and manually configured load balancer components were destroyed on December 14, 2026. Terraform state and independent Google Cloud resource inventories confirmed successful infrastructure decommissioning.

## Disclaimer

HealthConnect is a fictional organization created for academic purposes. This project is an educational cloud infrastructure demonstration and is not intended for production healthcare workloads.
