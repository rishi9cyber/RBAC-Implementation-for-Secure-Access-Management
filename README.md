# Role-Based Access Control | Identity Security Lab

A portfolio lab exploring least-privilege authorization and directory-based role assignment using Java and PowerShell.

## Architecture

```mermaid
flowchart LR
 U[Identity] --> R[Role assignment]
 R --> P[Permission mapping]
 P --> A[Authorization decision]
 R --> D[Active Directory group]
```

## Repository guide

| File | Purpose |
|---|---|
| `src` | Java authorization example |
| `Scripts` | PowerShell directory assignment example |

## Getting started

Clone this repository and inspect the examples:

```bash
git clone https://github.com/rishi9cyber/RBAC-Implementation-for-Secure-Access-Management.git
cd RBAC-Implementation-for-Secure-Access-Management
```

The examples are stored in extensionless files. Review and adapt them into appropriately named Java and PowerShell source files before execution. Directory operations require a disposable AD lab, the ActiveDirectory module and delegated permissions.

## Governance design

- Separate business roles from technical entitlements.
- Require independent approval for privileged assignments.
- Apply least privilege and separation of duties.
- Review memberships periodically and remove obsolete access.

## Validation roadmap

Test allowed and denied access, unknown roles, role removal, conflicting permissions and audit evidence. These are proposed tests, not verified results.

## Scope

Educational examples, not a production-ready IAM platform. No employer data or internal configurations are required.
