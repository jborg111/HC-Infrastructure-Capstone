# Sprint 3 - Multi-Tier Data Isolation and RBAC Hardening

## Objective

Extend the existing HealthConnect infrastructure with a dedicated
PostgreSQL database tier, network segmentation, and least-privilege
database access.

## Infrastructure

- Application VM: hc-test-vm (10.0.2.2)
- Database VM: hc-db-vm (10.0.3.2)
- Application subnet: 10.0.2.0/24
- Isolated data subnet: 10.0.3.0/24
- Operating system: Debian 12
- Database engine: PostgreSQL 15

Neither virtual machine has an external IP address.

## Network Security

Terraform provisions the database VM within the isolated data subnet.
The allow-db-from-app firewall rule permits PostgreSQL traffic on
TCP port 5432 from application-tagged instances to database-tagged
instances.

Administrative SSH access is provided through Google Cloud
Identity-Aware Proxy and OS Login.

## Database Security

PostgreSQL host-based authentication restricts remote application
connections to the application subnet using SCRAM-SHA-256.

The hc_admin application account receives SELECT and INSERT
permissions on the patients table, along with sequence usage
required for automatic patient ID generation.

## Ansible Automation

- deploy_app.yml installs and configures PostgreSQL.
- init_db.yml initializes the database, schema, and application role.
- Database credentials are requested interactively rather than
  stored in the source code.
- Sample record initialization prevents duplicate demo records
  during repeated deployments.

## RFP Alignment

- RFP 4.1: Logical network isolation.
- RFP 4.2: Security and identity control.
- RFP 4.3: Infrastructure-as-code consistency.

## Security Limitations

This implementation demonstrates defense-in-depth principles
within a controlled educational environment. It does not establish
full HIPAA compliance or production readiness.
