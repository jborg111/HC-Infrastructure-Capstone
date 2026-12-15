# Sprint 4 - High Availability, Observability, and Recovery

## Objective

Extend the HealthConnect infrastructure with a redundant application
tier, global HTTP load balancing, centralized application monitoring,
automated incident notification, and repeatable configuration recovery.

## Architecture

| Component | Private IP | Purpose |
|---|---|---|
| hc-test-vm | 10.0.2.2 | Primary web application server |
| hc-web-2 | 10.0.2.3 | Additional web application server |
| hc-db-vm | 10.0.3.2 | PostgreSQL database server |

All three instances use private IP addresses and are administered
through Identity-Aware Proxy and OS Login.

## Infrastructure Provisioning

Terraform provisions the segmented VPC, subnets, Cloud Router,
Cloud NAT, firewall rules, virtual machines, and unmanaged
instance group.

The Sprint 4 deployment successfully provisioned 14 resources.

The web instances belong to the hc-web-group instance group,
which exposes the named HTTP port on TCP port 80.

## Load Balancing

A global external HTTP Application Load Balancer was configured
through the Google Cloud Console.

Components include:

- Reserved global IPv4 address: hc-portal-ip
- Backend service: hc-backend-service
- Instance group: hc-web-group
- HTTP health check: hc-http-health-check
- HTTP frontend on TCP port 80

The load balancer provides a common application entry point
for the redundant web servers.

## Application Deployment

Ansible configures the PostgreSQL database, Nginx, fcgiwrap,
Python database connectivity, and Google Cloud Ops Agent.

The Python CGI application retrieves synthetic patient records
from PostgreSQL and displays the responding backend hostname.

## Monitoring and Alerting

Application database connection failures generate DB_ERROR
messages through syslog.

Google Cloud Ops Agent forwards application logs to Cloud Logging.

A log-based counter metric named hc_db_error_count identifies
database connection failures using the following filter:

    resource.type="gce_instance"
    "DB_ERROR"

Cloud Monitoring evaluates the metric over a one-minute window
and sends an email notification when the error threshold is exceeded.

## Controlled Failure and Recovery

A controlled failure was introduced by removing the application
subnet authorization from PostgreSQL's pg_hba.conf configuration.

The application reported a database connection failure, generated
centralized error logs, and triggered an email notification.

The deploy_app.yml Ansible playbook restored the required
database authentication configuration.

Refreshing the portal confirmed that application connectivity
and patient record retrieval were restored.

## Credential Management

The public repository uses an external Ansible Vault secrets
file instead of embedded database credentials.

The application credential is deployed to a protected JSON
configuration file readable by the web service.

Local inventories, secrets, Terraform state, and execution
plans are excluded from version control.

The repository credential-handling changes were introduced
after the original operational demonstration.

## Reproduction

From the ansible/sprint4 directory:

    cp inventory.example.ini inventory.ini
    ansible-vault create db_secrets.yml

Configure the inventory for the appropriate GCP project and
OS Login identity.

The encrypted secrets file must define db_password using a
unique database password.

Run the deployment playbooks:

    ansible-playbook -i inventory.ini init_db.yml --ask-vault-pass
    ansible-playbook -i inventory.ini web_setup.yml --ask-vault-pass
    ansible-playbook -i inventory.ini deploy_app.yml

The external load balancer and monitoring policy require
additional Google Cloud Console configuration.

## Limitations

- Both web instances reside in the same availability zone.
- PostgreSQL remains a single point of failure.
- Recovery is initiated manually through Ansible.
- The demonstration uses HTTP rather than production HTTPS.
- Application monitoring detects database failures independently
  of load balancer health checks.
- The environment uses synthetic patient records only.
- The original database seed operation is not fully idempotent.

This implementation demonstrates foundational resilience and
observability rather than production-grade healthcare availability.

## Acknowledgments

The implementation was adapted from instructor-provided
academic lab materials.
