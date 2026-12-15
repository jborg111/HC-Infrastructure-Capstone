# Sprint 4 - Validation Results

## Test Environment

- Google Cloud Platform
- Region: us-central1
- Zone: us-central1-a
- Debian 12
- PostgreSQL 15
- Terraform
- Ansible
- Nginx and Python CGI
- Google Cloud Ops Agent

## Operational Validation

| Test | Result |
|---|---|
| Terraform infrastructure deployment | PASS |
| Three virtual machines running | PASS |
| Ansible connectivity to all instances | PASS |
| PostgreSQL database initialization | PASS |
| Application deployment on both web instances | PASS |
| Local application database connectivity | PASS |
| External load balancer portal access | PASS |
| Ops Agent service verification | PASS |
| Controlled database authentication failure | PASS |
| DB_ERROR entries in Cloud Logging | PASS |
| Log-based counter metric creation | PASS |
| Cloud Monitoring alert incident | PASS |
| Email notification delivery | PASS |
| Ansible configuration recovery | PASS |
| Patient record retrieval after recovery | PASS |

## Failure Simulation

The application subnet authorization was temporarily removed
from PostgreSQL's host-based authentication configuration.

The resulting application connection failure generated DB_ERROR
messages that were collected by Google Cloud Logging.

## Alert Verification

The log-based counter metric triggered the configured Cloud
Monitoring alerting policy.

An alert email was successfully received following a short
metric ingestion and evaluation delay.

## Recovery Verification

The Ansible remediation playbook restored the PostgreSQL
authentication configuration.

A browser refresh confirmed that the HealthConnect portal
returned to normal operation and retrieved patient records.

## Evidence

Two required screenshots were captured:

1. Successful HealthConnect portal operation.
2. Database failure events in Google Cloud Logging.

## Repository Validation

The public repository version separates Sprint 4 playbooks
from previous sprint implementations and externalizes
database credentials.

The sanitized Python application passed syntax validation.

The credential-handling changes are separate from the original
live infrastructure demonstration and require deployment
validation before production use.

## Conclusion

Sprint 4 successfully demonstrated the complete operational
cycle of scaling, traffic distribution, observation,
notification, and configuration recovery.

The results demonstrate the value of infrastructure automation,
centralized monitoring, and repeatable remediation procedures.

## Infrastructure Decommissioning

Date: December 14, 2026

Following successful operational validation, the temporary
cloud infrastructure was decommissioned to minimize ongoing costs.

| Verification | Result |
|---|---|
| Manually configured load balancer removal | PASS |
| Reserved external IP release | PASS |
| Log-based metric removal | PASS |
| Terraform destruction | PASS - 14 resources destroyed |
| Terraform state verification | PASS - Empty state |
| Remaining virtual machines | 0 |
| Remaining persistent disks | 0 |
| Remaining instance groups | 0 |
| Remaining Cloud Routers | 0 |
| Remaining custom VPC networks | 0 |

Independent Google Cloud resource inventories confirmed that
the deployed infrastructure was removed successfully.

The default VPC and GCP project were retained.

The implementation remains available through GitHub for
future review and redeployment.
