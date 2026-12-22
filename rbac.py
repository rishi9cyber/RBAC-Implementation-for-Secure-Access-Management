from dataclasses import dataclass

PERMISSIONS = {'viewer': {'read'}, 'editor': {'read', 'write'}, 'approver': {'approve'}}
CONFLICTS = (frozenset({'editor', 'approver'}),)

@dataclass(frozen=True)
class Identity:
    name: str
    department: str
    roles: frozenset[str]
    active: bool = True

def authorize(identity: Identity, action: str, department: str) -> tuple[bool, str]:
    if not identity.active:
        return False, 'inactive identity'
    if identity.department != department:
        return False, 'outside department scope'
    if not identity.roles <= PERMISSIONS.keys():
        return False, 'unknown role'
    if any(conflict <= identity.roles for conflict in CONFLICTS):
        return False, 'separation of duties conflict'
    if any(action in PERMISSIONS[role] for role in identity.roles):
        return True, 'approved permission'
    return False, 'default deny'
