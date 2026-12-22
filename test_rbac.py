import unittest
from rbac import Identity, authorize

class AuthorizationTests(unittest.TestCase):
    def check(self, roles, action, expected, department='Finance', active=True):
        identity = Identity('demo', 'Finance', frozenset(roles), active)
        self.assertEqual(authorize(identity, action, department), expected)

    def test_viewer(self):
        self.check(['viewer'], 'read', (True, 'approved permission'))
    def test_default_deny(self):
        self.check(['viewer'], 'write', (False, 'default deny'))
    def test_cross_department(self):
        self.check(['editor'], 'write', (False, 'outside department scope'), 'IT')
    def test_inactive(self):
        self.check(['editor'], 'write', (False, 'inactive identity'), active=False)
    def test_conflict(self):
        self.check(['editor', 'approver'], 'approve', (False, 'separation of duties conflict'))
    def test_unknown_role(self):
        self.check(['viewer', 'unknown'], 'read', (False, 'unknown role'))
    def test_revocation(self):
        self.check([], 'read', (False, 'default deny'))
    def test_approver(self):
        self.check(['approver'], 'approve', (True, 'approved permission'))

if __name__ == '__main__':
    unittest.main()
