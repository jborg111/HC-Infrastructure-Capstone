# HealthConnect Infrastructure Capstone

## Project Overview

This project demonstrates the modernization of a fictional healthcare and telemedicine organization's cloud infrastructure.

The solution uses Google Cloud Platform (GCP), Terraform, and Ansible to provision and manage a segmented cloud network, secure administrative access, and automated server configuration.

The project emphasizes infrastructure as code, identity-based access control, network security, configuration management, and cloud audit logging.


## Project Status

- Sprint 1: Secure network foundation completed.
- Sprint 2: Identity management, audit logging, and Ansible orchestration completed.
- Sprint 3: Multi-tier data isolation, PostgreSQL deployment, and RBAC implementation completed.
- Sprint 4: High availability, monitoring, and automated remediation pending.

## Architecture

The infrastructure includes:

- **Custom VPC:** A manually configured Google Cloud virtual private cloud.
- **Network segmentation:** Three subnets separating public, application, and data tiers.
- **Cloud Router and Cloud NAT:** Controlled outbound connectivity for private resources.
- **Firewall rules:** Restricted administrative access through Google's IAP TCP forwarding range.
- **Private application VM:** Debian 12 application server without an external IP address.
- **Isolated database VM:** Dedicated PostgreSQL server within the data subnet.
- **Inter-tier firewall:** Restricted PostgreSQL access from application-tagged instances.
- **Identity-Aware Proxy (IAP):** Secure administrative SSH access.
- **OS Login:** Centralized identity-based Linux authentication.

## Configuration Management

Ansible automates server configuration through four playbooks:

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
- Git and GitHub
- WSL Ubuntu / Git Bash

## Repository Structure

```text
HC-Infrastructure-Capstone/
├── ansible/
│   ├── deploy_app.yml
│   ├── init_db.yml
│   ├── site.yml
│   └── web_setup.yml
├── documentation/
│   ├── implementation/
│   │   ├── sprint-2-identity-audit-orchestration.md
│   │   └── sprint-3-data-isolation-rbac.md
│   ├── testing/
│   │   ├── sprint-2-validation-results.md
│   │   └── sprint-3-validation-results.md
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

Cloud resources were deployed temporarily for implementation and testing. Final cleanup will be performed after validation to minimize ongoing cloud costs.

## Disclaimer

HealthConnect is a fictional organization created for academic purposes. This project is an educational cloud infrastructure demonstration and is not intended for production healthcare workloads.
