# RBAC Policy Engine

A dependency-free Python 3.10+ authorization lab demonstrating role-based permissions, department scope, identity status and separation of duties.

## Run the tests

```bash
python -m unittest -v
```

Eight unit tests passed in a local development environment.

## Design

```mermaid
flowchart TD
 A[Trusted identity and resource context] --> B{Active and in scope?}
 B -->|No| D[Deny]
 B -->|Yes| C{Known roles and no conflict?}
 C -->|No| D
 C -->|Yes| E{Permission granted?}
 E -->|Yes| F[Allow]
 E -->|No| D
```

| Role | Permissions |
|---|---|
| viewer | read |
| editor | read, write |
| approver | approve |

Editor and approver are mutually exclusive. The policy denies inactive identities, unknown roles, cross-department access and actions without an explicit grant.

## Example

```python
from rbac import Identity, authorize
user = Identity("demo", "Finance", frozenset({"viewer"}))
print(authorize(user, "read", "Finance"))
print(authorize(user, "write", "Finance"))
```

## Test coverage

Eight cases cover read access, approval access, default deny, cross-department access, inactive identities, conflicting roles, unknown roles and an empty role set after revocation.

## Trust boundaries and limitations

The caller must supply authenticated, trusted identity attributes and authoritative resource department metadata. This module does not authenticate users, persist role assignments, integrate with AD or enforce authorization at a network boundary. Revocation is represented by a new identity snapshot; session invalidation is outside scope. Production integration would require trusted attribute resolution, centralized audit logging and policy lifecycle controls.

The extensionless `src` and `Scripts` files are retained legacy examples, not part of the tested engine. The PowerShell example modifies directory descriptions rather than enforcing group membership; do not run it in production.

All test identities are fictional.
