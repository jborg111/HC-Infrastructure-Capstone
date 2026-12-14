# Sprint 3 - Validation Results

## Infrastructure Validation

| Test | Result |
|---|---|
| Terraform configuration validation | PASS |
| Application VM deployment | PASS |
| Database VM deployment | PASS |
| No external VM IP addresses | PASS |
| IAP connectivity | PASS |
| OS Login authentication | PASS |
| Ansible connectivity | PASS |

## PostgreSQL Deployment

The database deployment playbook completed successfully.

| Host | OK | Changed | Unreachable | Failed |
|---|---:|---:|---:|---:|
| hc-db-vm | 5 | 4 | 0 | 0 |
| hc-test-vm | 3 | 0 | 0 | 0 |

The application VM successfully reached the database VM
on TCP port 5432.

## Database Initialization

The initialization playbook completed with:

- OK: 6
- Changed: 4
- Unreachable: 0
- Failed: 0

## SQL Connectivity

The application account successfully retrieved the following
synthetic patient records:

| Name | Status |
|---|---|
| John Doe | Stable |
| Jane Smith | Recovering |

## Role-Based Access Control

Effective table privileges are evaluated using PostgreSQL's
has_table_privilege function.

Expected permissions:

| Permission | Expected |
|---|---|
| SELECT | Allowed |
| INSERT | Allowed |
| UPDATE | Denied |
| DELETE | Denied |
| TRUNCATE | Denied |

The permission verification query is read-only and does not
modify patient records.

## Evidence

- PostgreSQL deployment screenshot
- SQL connectivity screenshot
- Database initialization screenshot
- RBAC permission verification screenshot
